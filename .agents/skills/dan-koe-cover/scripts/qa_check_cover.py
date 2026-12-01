#!/usr/bin/env python3
"""
Dan Koe Visual DNA Pixel QA & Utility Script
--------------------------------------------
Audits a generated cover image against the empirical visual invariants of
Dan Koe's 5:2 monochrome X Article covers:
  1. Aspect ratio (exact 5:2 / 2.50:1 target, pass 2.35-2.65)
  2. Color purity (0% colored pixels, zero sepia/blue/warm tint)
  3. Pure black #000000 (L<=18) void coverage (overall 35-82%, upper-half >=30%)
  4. Stark white #FFFFFF (L>=238) focal highlight ration (2-26%)
  5. Contrast crispness / anti-fog check (rejects muddy washed-out gray photos)

Optional utilities:
  --crop-5-2 [OUT_PATH]       Crop image cleanly to exact 5:2 (2.50:1)
  --crop-anchor ANCHOR        Vertical crop anchor: top | center | bottom | 0.0..1.0 (default: center)
  --make-thumbnail [OUT_PATH] Save a 300px-wide mobile squint-test thumbnail
  --json-only                 Output structured JSON only
"""

import argparse
import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageChops
except ImportError:
    err = {
        "verdict": "ERROR",
        "error": "Pillow (PIL) is required to run pixel QA. Install with: pip install Pillow",
    }
    print(json.dumps(err, indent=2))
    sys.exit(2)


TARGET_RATIO = 2.5
BLACK_LUMA_MAX = 18
WHITE_LUMA_MIN = 238
CHROMA_PIXEL_THRESHOLD = 15


def to_rgb_no_alpha(img: Image.Image) -> Image.Image:
    """Convert any image mode cleanly to RGB (compositing alpha over pure black)."""
    if img.mode == "RGB":
        return img
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        bg = Image.new("RGBA", rgba.size, (0, 0, 0, 255))
        return Image.alpha_composite(bg, rgba).convert("RGB")
    return img.convert("RGB")


def crop_to_5_2(img: Image.Image, anchor: str = "center") -> Image.Image:
    """Crop an image cleanly to exact 5:2 (2.5:1) aspect ratio with configurable vertical anchor."""
    w, h = img.size
    current_ratio = w / h
    if abs(current_ratio - TARGET_RATIO) < 0.002:
        return img.copy()
    if current_ratio < TARGET_RATIO:
        # Too tall (e.g., 21:9, 16:9, 4:3) -> crop vertically using anchor
        new_h = max(1, int(round(w / TARGET_RATIO)))
        max_top = max(0, h - new_h)
        anchor_map = {"top": 0.0, "center": 0.5, "bottom": 1.0}
        if anchor in anchor_map:
            ratio = anchor_map[anchor]
        else:
            try:
                ratio = min(1.0, max(0.0, float(anchor)))
            except ValueError:
                ratio = 0.5
        top = int(round(max_top * ratio))
        return img.crop((0, top, w, top + new_h))
    else:
        # Too wide -> crop horizontally (centered)
        new_w = max(1, int(round(h * TARGET_RATIO)))
        left = (w - new_w) // 2
        return img.crop((left, 0, left + new_w, h))


def save_image(img: Image.Image, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ext = out_path.suffix.lower()
    if ext in (".jpg", ".jpeg"):
        to_rgb_no_alpha(img).save(out_path, format="JPEG", quality=95, subsampling=0)
    elif ext == ".webp":
        to_rgb_no_alpha(img).save(out_path, format="WEBP", quality=95)
    else:
        img.save(out_path)


def analyze_cover(img: Image.Image, source_path: str) -> dict:
    w, h = img.size
    ratio = w / h
    rgb = to_rgb_no_alpha(img)
    total_px = w * h

    # 1. Native-resolution C-speed Color / Chroma statistics (preserves 1-bit stipple!)
    r_ch, g_ch, b_ch = rgb.split()
    max_rg = ImageChops.lighter(r_ch, g_ch)
    max_rgb = ImageChops.lighter(max_rg, b_ch)
    min_rg = ImageChops.darker(r_ch, g_ch)
    min_rgb = ImageChops.darker(min_rg, b_ch)
    chroma_img = ImageChops.subtract(max_rgb, min_rgb)
    chroma_hist = chroma_img.histogram()

    colored_px = sum(chroma_hist[CHROMA_PIXEL_THRESHOLD + 1 :])
    colored_pct = (colored_px / total_px) * 100.0
    mean_chroma = sum(val * count for val, count in enumerate(chroma_hist)) / total_px

    mean_r = sum(val * count for val, count in enumerate(r_ch.histogram())) / total_px
    mean_g = sum(val * count for val, count in enumerate(g_ch.histogram())) / total_px
    mean_b = sum(val * count for val, count in enumerate(b_ch.histogram())) / total_px
    cast_bias = max(abs(mean_r - mean_g), abs(mean_g - mean_b), abs(mean_r - mean_b))

    # 2. Native-resolution Luminance & Spatial Distribution statistics
    gray = rgb.convert("L")
    hist = gray.histogram()  # 256 bins
    pure_black_px = sum(hist[: BLACK_LUMA_MAX + 1])
    stark_white_px = sum(hist[WHITE_LUMA_MIN:])
    binary_extreme_px = sum(hist[:26]) + sum(hist[230:])
    midtone_fog_px = sum(hist[40:201])

    pure_black_pct = (pure_black_px / total_px) * 100.0
    stark_white_pct = (stark_white_px / total_px) * 100.0
    binary_extreme_pct = (binary_extreme_px / total_px) * 100.0
    midtone_fog_pct = (midtone_fog_px / total_px) * 100.0

    # Mean and StdDev of luminance from histogram
    mean_luma = sum(val * count for val, count in enumerate(hist)) / total_px
    var_luma = sum(((val - mean_luma) ** 2) * count for val, count in enumerate(hist)) / total_px
    luma_std = math.sqrt(var_luma)

    # Upper-half pure black & Horizontal Thirds balance at native resolution
    half_h = max(1, h // 2)
    upper_hist = gray.crop((0, 0, w, half_h)).histogram()
    upper_total = max(1, w * half_h)
    upper_black_pct = (sum(upper_hist[: BLACK_LUMA_MAX + 1]) / upper_total) * 100.0

    t1 = w // 3
    t2 = (2 * w) // 3
    thirds = {}
    for name, x0, x1 in (("left", 0, t1), ("center", t1, t2), ("right", t2, w)):
        th = gray.crop((x0, 0, x1, h)).histogram()
        ttot = max(1, (x1 - x0) * h)
        thirds[name] = {
            "pure_black_pct": round((sum(th[: BLACK_LUMA_MAX + 1]) / ttot) * 100.0, 1),
            "stark_white_pct": round((sum(th[WHITE_LUMA_MIN:]) / ttot) * 100.0, 1),
        }

    # Edge crispness metric on 480px-wide NEAREST-sampled slice (preserves crisp edges/stipple)
    edge_w = min(480, w)
    edge_h = max(2, int(round(h * (edge_w / w))))
    edge_img = gray.resize((edge_w, edge_h), Image.Resampling.NEAREST)
    eb = edge_img.tobytes()
    edge_sum = 0
    edge_count = 0
    for y in range(edge_h - 1):
        row = y * edge_w
        next_row = (y + 1) * edge_w
        for x in range(edge_w - 1):
            p = eb[row + x]
            edge_sum += abs(p - eb[row + x + 1]) + abs(p - eb[next_row + x])
            edge_count += 2
    mean_edge_gradient = edge_sum / max(1, edge_count)

    # --- Gate Evaluations ---
    checks = {}

    # Gate 1: Aspect Ratio (5:2 = 2.50:1)
    if 2.35 <= ratio <= 2.65:
        ar_status = "PASS"
        ar_note = f"Exact panoramic 5:2 zone ({ratio:.3f}:1, target 2.50:1)."
    elif 2.00 <= ratio < 2.35 or 2.65 < ratio <= 2.90:
        ar_status = "WARN"
        ar_note = (
            f"Slightly off 5:2 ({ratio:.3f}:1). Run with --crop-5-2 to center-crop cleanly to 2.50:1."
        )
    else:
        ar_status = "FAIL"
        ar_note = (
            f"Not 5:2 panoramic ({ratio:.3f}:1, {w}x{h}). Regenerate in 5:2 or apply --crop-5-2 if framing allows."
        )
    checks["aspect_ratio"] = {
        "status": ar_status,
        "measured": round(ratio, 3),
        "dimensions": f"{w}x{h}",
        "target": "2.35-2.65 (ideal 2.50)",
        "note": ar_note,
    }

    # Gate 2: Color Saturation / Chroma Purity
    if colored_pct <= 0.5 and mean_chroma <= 3.0 and cast_bias <= 2.5:
        col_status = "PASS"
        col_note = f"Pure achromatic monochrome ({colored_pct:.2f}% colored px, mean chroma {mean_chroma:.2f})."
    elif colored_pct <= 2.0 and mean_chroma <= 6.0 and cast_bias <= 5.0:
        col_status = "WARN"
        col_note = (
            f"Faint color/tint trace ({colored_pct:.2f}% colored px, cast bias {cast_bias:.2f}). Desaturate or tighten prompt."
        )
    else:
        col_status = "FAIL"
        col_note = (
            f"Color leak detected ({colored_pct:.2f}% colored px, mean chroma {mean_chroma:.2f}, cast bias {cast_bias:.2f}). "
            "Dan Koe DNA requires 0% color."
        )
    checks["color_purity"] = {
        "status": col_status,
        "colored_pixel_pct": round(colored_pct, 2),
        "mean_chroma": round(mean_chroma, 2),
        "cast_bias": round(cast_bias, 2),
        "target": "<=0.5% colored px, chroma <=3.0",
        "note": col_note,
    }

    # Gate 3: Pure Black Void (#000000, L<=18)
    if 35.0 <= pure_black_pct <= 82.0 and upper_black_pct >= 30.0:
        blk_status = "PASS"
        blk_note = (
            f"Strong #000000 void anchor ({pure_black_pct:.1f}% overall, {upper_black_pct:.1f}% upper half)."
        )
    elif (25.0 <= pure_black_pct <= 90.0) and upper_black_pct >= 20.0:
        blk_status = "WARN"
        blk_note = (
            f"Borderline void balance ({pure_black_pct:.1f}% overall, {upper_black_pct:.1f}% upper half; ideal 35-82% / >=30%)."
        )
    else:
        blk_status = "FAIL"
        blk_note = (
            f"Void balance out of spec ({pure_black_pct:.1f}% overall, {upper_black_pct:.1f}% upper half). "
            "Enforce Sky-Replacement Rule with solid #000000 abyss."
        )
    checks["black_void"] = {
        "status": blk_status,
        "pure_black_pct": round(pure_black_pct, 1),
        "upper_half_black_pct": round(upper_black_pct, 1),
        "target": "35-82% overall, >=30% upper half",
        "note": blk_note,
    }

    # Gate 4: Stark White Focal Magnet (#FFFFFF, L>=238)
    if 2.0 <= stark_white_pct <= 26.0:
        wht_status = "PASS"
        wht_note = f"Disciplined stark #FFFFFF focal ration ({stark_white_pct:.1f}%)."
    elif 1.0 <= stark_white_pct < 2.0 or 26.0 < stark_white_pct <= 35.0:
        wht_status = "WARN"
        wht_note = f"Slightly under/over-lit white ratio ({stark_white_pct:.1f}%; ideal 2-26%)."
    else:
        wht_status = "FAIL"
        wht_note = (
            f"White highlight ration broken ({stark_white_pct:.1f}%). "
            "Too dark (<1%) or overexposed/bright sky (>35%)."
        )
    checks["white_magnet"] = {
        "status": wht_status,
        "stark_white_pct": round(stark_white_pct, 1),
        "target": "2.0-26.0% (typical 5-15%)",
        "note": wht_note,
    }

    # Gate 5: Contrast Crispness & Anti-Fog Check
    if binary_extreme_pct >= 45.0 and luma_std >= 52.0 and midtone_fog_pct <= 48.0:
        ctr_status = "PASS"
        ctr_note = (
            f"Crisp high-contrast graphic ink/stipple (extremes {binary_extreme_pct:.1f}%, std {luma_std:.1f}, mid-gray {midtone_fog_pct:.1f}%)."
        )
    elif binary_extreme_pct >= 35.0 and luma_std >= 42.0 and midtone_fog_pct <= 58.0:
        ctr_status = "WARN"
        ctr_note = (
            f"Moderate midtone softness (extremes {binary_extreme_pct:.1f}%, std {luma_std:.1f}, mid-gray {midtone_fog_pct:.1f}%). Inspect for airbrush fog."
        )
    else:
        ctr_status = "FAIL"
        ctr_note = (
            f"Washed-out foggy midtones detected (extremes {binary_extreme_pct:.1f}%, std {luma_std:.1f}, mid-gray {midtone_fog_pct:.1f}%). "
            "Reject muddy gray gradients; enforce crisp ink or 1-bit stipple."
        )
    checks["contrast_crispness"] = {
        "status": ctr_status,
        "binary_extreme_pct": round(binary_extreme_pct, 1),
        "midtone_fog_pct": round(midtone_fog_pct, 1),
        "luma_std": round(luma_std, 1),
        "mean_edge_gradient": round(mean_edge_gradient, 1),
        "target": "extremes >=45%, std >=52, mid-gray <=48%",
        "note": ctr_note,
    }

    statuses = [c["status"] for c in checks.values()]
    fail_count = statuses.count("FAIL")
    warn_count = statuses.count("WARN")
    if fail_count > 0:
        verdict = "FAIL"
    elif warn_count > 0:
        verdict = "PASS_WITH_WARNINGS"
    else:
        verdict = "PASS"

    return {
        "image_path": source_path,
        "verdict": verdict,
        "summary": {
            "passed": statuses.count("PASS"),
            "warned": warn_count,
            "failed": fail_count,
            "total_gates": len(checks),
        },
        "checks": checks,
        "spatial_thirds": thirds,
        "manual_gates_reminder": [
            "Zero readable text, titles, logos, or watermarks",
            "Authentic graphic medium (ink+cel-gray / stipple / distressed stone; zero photo/3D CGI)",
            "Solitude & anonymity (0-1 human; back-view / 90° profile / silhouette / macro; no smiling frontal face)",
            "2-second 300px mobile thumbnail squint test",
        ],
    }


def print_human_report(report: dict) -> None:
    icons = {"PASS": "[PASS]", "WARN": "[WARN]", "FAIL": "[FAIL]"}
    print("=" * 72)
    print(f"DAN KOE VISUAL DNA QA SCORECARD  |  VERDICT: {report['verdict']}")
    print(f"Image: {report['image_path']}")
    if report.get("cropped_5_2_path"):
        print(f"Cropped 5:2 saved: {report['cropped_5_2_path']}")
    if report.get("thumbnail_300px_path"):
        print(f"300px mobile thumbnail saved: {report['thumbnail_300px_path']}")
    print("-" * 72)
    for key, c in report["checks"].items():
        tag = icons.get(c["status"], c["status"])
        print(f"  {tag:6s}  {key:20s} -> {c['note']}")
    t = report["spatial_thirds"]
    print("-" * 72)
    print(
        f"  5:2 Thirds (Black% / White%): "
        f"Left {t['left']['pure_black_pct']}%/{t['left']['stark_white_pct']}% | "
        f"Center {t['center']['pure_black_pct']}%/{t['center']['stark_white_pct']}% | "
        f"Right {t['right']['pure_black_pct']}%/{t['right']['stark_white_pct']}%"
    )
    print("=" * 72)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit a cover image against Dan Koe's 5:2 Visual DNA invariants."
    )
    parser.add_argument("image_path", help="Path to the cover image to audit.")
    parser.add_argument(
        "--crop-5-2",
        nargs="?",
        const="",
        default=None,
        metavar="OUT_PATH",
        help="Crop to exact 5:2 (2.50:1) before running QA. Optional output path.",
    )
    parser.add_argument(
        "--crop-anchor",
        default="center",
        help="Vertical anchor for --crop-5-2: top | center | bottom | float 0.0..1.0 (default: center).",
    )
    parser.add_argument(
        "--make-thumbnail",
        nargs="?",
        const="",
        default=None,
        metavar="OUT_PATH",
        help="Generate a 300px-wide mobile squint-test thumbnail. Optional output path.",
    )
    parser.add_argument(
        "--json-only",
        action="store_true",
        help="Print structured JSON only (omit human-readable scorecard).",
    )
    args = parser.parse_args()

    src = Path(args.image_path).expanduser().resolve()
    if not src.exists():
        print(json.dumps({"verdict": "ERROR", "error": f"File not found: {src}"}, indent=2))
        return 2

    img = Image.open(src)
    eval_path = src
    cropped_path_str = None
    thumb_path_str = None

    if args.crop_5_2 is not None:
        cropped = crop_to_5_2(img, anchor=args.crop_anchor)
        if args.crop_5_2 == "":
            out_crop = src.with_name(f"{src.stem}_5x2{src.suffix or '.png'}")
        else:
            out_crop = Path(args.crop_5_2).expanduser().resolve()
        save_image(cropped, out_crop)
        img = cropped
        eval_path = out_crop
        cropped_path_str = str(out_crop)

    if args.make_thumbnail is not None:
        w, h = img.size
        thumb_w = 300
        thumb_h = max(1, int(round(h * (thumb_w / w))))
        thumb = img.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        if args.make_thumbnail == "":
            out_thumb = eval_path.with_name(f"{eval_path.stem}_thumb300.png")
        else:
            out_thumb = Path(args.make_thumbnail).expanduser().resolve()
        save_image(thumb, out_thumb)
        thumb_path_str = str(out_thumb)

    report = analyze_cover(img, str(eval_path))
    if cropped_path_str:
        report["cropped_5_2_path"] = cropped_path_str
    if thumb_path_str:
        report["thumbnail_300px_path"] = thumb_path_str

    if args.json_only:
        print(json.dumps(report, indent=2))
    else:
        print_human_report(report)
        print(json.dumps(report, indent=2))

    return 1 if report["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
