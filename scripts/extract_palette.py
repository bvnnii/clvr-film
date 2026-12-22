#!/usr/bin/env python3
"""Read rendered SDR stills; report approximate sRGB palette and selected regions.
Requires Pillow and numpy. Does not modify source files or infer semantic roles.
"""
import argparse
import io
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageCms, ImageOps


def rect(text):
    try:
        x0, y0, x1, y1 = map(int, text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("rectangle must be x0,y0,x1,y1 (integer pixels)")
    if min(x0, y0) < 0 or x0 >= x1 or y0 >= y1:
        raise argparse.ArgumentTypeError("rectangle must be positive-area with nonnegative origin")
    return x0, y0, x1, y1


def region(text):
    name, sep, coordinates = text.partition(":")
    if not sep or not name.strip():
        raise argparse.ArgumentTypeError("region must be NAME:x0,y0,x1,y1")
    return name.strip(), rect(coordinates)


def srgb_luminance(pixels):
    rgb = pixels.astype(np.float64) / 255.0
    linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    return linear @ np.array([0.2126, 0.7152, 0.0722])


def palette(pixels, k):
    if not len(pixels):
        return []
    # Quantize sampled RGB values without dithering; centroids are approximations.
    q = Image.fromarray(pixels.reshape(-1, 1, 3)).quantize(
        colors=min(k, len(pixels)), method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )
    colors = q.getpalette()
    result = []
    for count, index in q.getcolors(maxcolors=k):
        rgb = colors[3 * index:3 * index + 3]
        result.append({"hex": "#%02X%02X%02X" % tuple(rgb), "rgb": rgb,
                       "sample_share_pct": round(100 * count / len(pixels), 3)})
    return sorted(result, key=lambda item: (-item["sample_share_pct"], item["hex"]))


def sample(im, alpha, bounds, side):
    x0, y0, x1, y1 = bounds
    # Evenly spaced original-pixel centers; no interpolation or synthetic pixels.
    xs = x0 + np.floor((np.arange(min(side, x1 - x0)) + 0.5) * (x1 - x0) /
                       min(side, x1 - x0)).astype(int)
    ys = y0 + np.floor((np.arange(min(side, y1 - y0)) + 0.5) * (y1 - y0) /
                       min(side, y1 - y0)).astype(int)
    rgb = im[np.ix_(ys, xs)].reshape(-1, 3)
    valid = alpha[np.ix_(ys, xs)].reshape(-1) == 255
    if not valid.any():
        raise ValueError(f"no fully opaque sampled pixels in rectangle {bounds}")
    return rgb[valid], int((~valid).sum())


def analyze(im, alpha, bounds, side, k):
    pixels, ignored = sample(im, alpha, bounds, side)
    y = srgb_luminance(pixels)
    p10, p20, p50, p80, p90 = np.percentile(y, [10, 20, 50, 80, 90])
    # These are image-relative rank groups, not scene-referred exposure or stops.
    # Assign ties once to avoid duplicate pixels; uniform tonal groups can be empty.
    bands = {"lower_relative_y": y < p20, "middle_relative_y": (y >= p20) & (y <= p80),
             "upper_relative_y": y > p80}
    return {
        "rectangle_xyxy": list(bounds),
        "opaque_samples": len(pixels),
        "ignored_nonopaque_samples": ignored,
        "dominant_palette": palette(pixels, k),
        "relative_linear_srgb_Y_percentiles": {
            name: round(float(v), 6) for name, v in
            zip(("p10", "p20", "p50", "p80", "p90"), (p10, p20, p50, p80, p90))
        },
        "code_value_extremes_sample_pct": {
            "all_channels_0": round(float(np.all(pixels == 0, axis=1).mean() * 100), 3),
            "all_channels_255": round(float(np.all(pixels == 255, axis=1).mean() * 100), 3),
            "any_channel_255": round(float(np.any(pixels == 255, axis=1).mean() * 100), 3)
        },
        "relative_tonal_groups": {
            name: {"samples": int(mask.sum()), "palette": palette(pixels[mask], min(3, k))}
            for name, mask in bands.items()
        }
    }


def load(path):
    with Image.open(path) as source:
        if getattr(source, "n_frames", 1) != 1:
            raise ValueError("provide an explicitly selected rendered SDR video frame/still")
        im = ImageOps.exif_transpose(source)
        mode = im.mode
        if mode not in {"RGB", "RGBA", "L", "LA", "P", "CMYK", "1"}:
            raise ValueError(f"unsupported mode {mode}; export an 8-bit SDR still with known color space")
        icc = im.info.get("icc_profile")
        alpha = np.asarray(im.convert("RGBA").getchannel("A"))
        if icc:
            working = im if mode == "CMYK" else im.convert("L" if mode in {"L", "LA", "1"} else "RGB")
            rgb = ImageCms.profileToProfile(working, ImageCms.ImageCmsProfile(io.BytesIO(icc)),
                                            ImageCms.createProfile("sRGB"),
                                            renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                            outputMode="RGB")
            profile = "embedded ICC converted to sRGB, relative colorimetric"
        else:
            if mode == "CMYK":
                raise ValueError("untagged CMYK; export a color-managed SDR sRGB still")
            rgb = im.convert("RGB")
            profile = ("untagged: assumed sRGB; only valid for confirmed rendered SDR sRGB-like "
                       "pixels; verify transfer/gamut if uncertain")
        return np.asarray(rgb), alpha, profile, mode


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image", type=Path, help="rendered SDR still, e.g. PNG/JPEG/WebP")
    p.add_argument("--colors", type=int, default=6, choices=range(2, 13), metavar="2-12")
    p.add_argument("--sample-side", type=int, default=384, choices=range(32, 1025), metavar="32-1024")
    p.add_argument("--crop", type=rect, help="content rectangle after EXIF orientation x0,y0,x1,y1")
    p.add_argument("--region", type=region, action="append", default=[], help="NAME:x0,y0,x1,y1; repeatable")
    args = p.parse_args()
    try:
        rgb, alpha, profile, mode = load(args.image)
        h, w, _ = rgb.shape
        crop = args.crop or (0, 0, w, h)

        def check(bounds, container=(0, 0, w, h)):
            x0, y0, x1, y1 = bounds
            a, b, c, d = container
            if not (a <= x0 < x1 <= c and b <= y0 < y1 <= d):
                raise ValueError(f"rectangle {bounds} outside {container}")

        check(crop)
        names = set()
        regions = {}
        for name, bounds in args.region:
            check(bounds, crop)
            if name in names:
                raise ValueError(f"duplicate region name {name}")
            names.add(name)
            regions[name] = analyze(rgb, alpha, bounds, args.sample_side, args.colors)
        result = {
            "source": args.image.name,
            "mode_after_exif": mode,
            "width_height_after_exif": [w, h],
            "working_color_space": profile,
            "method": "regular original-pixel grid, median-cut in encoded sRGB, no dither",
            "limitations": "SDR display-referred approximations only; not a LUT, exposure reading, "
                           "semantic segmentation, source illuminant, or HDR/log conversion. "
                           "Tonal groups are per-rectangle relative 20th/80th percentile groups "
                           "with ties assigned to middle. Pixel code extremes do not prove clipping.",
            "content": analyze(rgb, alpha, crop, args.sample_side, args.colors),
            "user_selected_regions": regions
        }
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, ImageCms.PyCMSError) as e:
        p.exit(2, f"Cannot analyze image: {e}\n")


if __name__ == "__main__":
    main()
