#!/usr/bin/env python3
"""Check 9:16 (1080x1920) caption/overlay boxes against 2026 TikTok, Reels, and Shorts UI safe zones offline."""

from __future__ import annotations

import argparse
import json
import sys

# Standard 1080x1920 vertical video safe-zone margins (pixels obstructed by native app chrome)
SAFE_ZONES = {
    "tiktok": {"top": 150, "bottom": 420, "left": 60, "right": 150},
    "reels": {"top": 220, "bottom": 420, "left": 60, "right": 150},
    "shorts": {"top": 180, "bottom": 380, "left": 60, "right": 150},
    "universal": {"top": 250, "bottom": 450, "left": 65, "right": 150},
}

CANVAS_W = 1080
CANVAS_H = 1920


def check_box(x: int, y: int, width: int, height: int, platform: str = "universal") -> dict:
    margins = SAFE_ZONES[platform]
    safe_left = margins["left"]
    safe_right = CANVAS_W - margins["right"]
    safe_top = margins["top"]
    safe_bottom = CANVAS_H - margins["bottom"]

    x2 = x + width
    y2 = y + height
    collisions: list[str] = []

    if x < safe_left:
        collisions.append(f"Left edge ({x}px) crosses left margin ({safe_left}px).")
    if x2 > safe_right:
        collisions.append(f"Right edge ({x2}px) overlaps right action buttons (safe max {safe_right}px).")
    if y < safe_top:
        collisions.append(f"Top edge ({y}px) overlaps top app chrome (safe min {safe_top}px).")
    if y2 > safe_bottom:
        collisions.append(f"Bottom edge ({y2}px) overlaps captions/CTA bar (safe max {safe_bottom}px).")

    rec_x = max(safe_left, min(x, safe_right - width))
    rec_y = max(safe_top, min(y, safe_bottom - height))

    return {
        "platform": platform,
        "canvas": {"width": CANVAS_W, "height": CANVAS_H},
        "safe_box": {
            "x": safe_left,
            "y": safe_top,
            "width": safe_right - safe_left,
            "height": safe_bottom - safe_top,
        },
        "input_box": {"x": x, "y": y, "width": width, "height": height},
        "safe": len(collisions) == 0,
        "collisions": collisions,
        "recommended_origin": {"x": rec_x, "y": rec_y},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate 9:16 (1080x1920) overlay/caption coordinates against social safe zones offline.")
    parser.add_argument("--platform", choices=list(SAFE_ZONES.keys()), default="universal", help="Target platform (default: universal).")
    parser.add_argument("--x", type=int, required=True, help="Overlay left X pixel (0-1080).")
    parser.add_argument("--y", type=int, required=True, help="Overlay top Y pixel (0-1920).")
    parser.add_argument("--width", type=int, required=True, help="Overlay width in pixels.")
    parser.add_argument("--height", type=int, required=True, help="Overlay height in pixels.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    res = check_box(args.x, args.y, args.width, args.height, platform=args.platform)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        status = "SAFE" if res["safe"] else "OBSTRUCTED"
        sb = res["safe_box"]
        print(f"[{status}] {args.platform} 1080x1920 (safe region: x={sb['x']}..{sb['x']+sb['width']}, y={sb['y']}..{sb['y']+sb['height']})")
        if res["collisions"]:
            for c in res["collisions"]:
                print(f"  - {c}")
            rec = res["recommended_origin"]
            print(f"  Suggested move: --x {rec['x']} --y {rec['y']}")
    return 0 if res["safe"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
