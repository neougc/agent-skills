#!/usr/bin/env python3
"""Audit UGC ad script pacing, 3-second hook budget, and 6-second scene beats offline."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

CJK_RE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")


def count_units(text: str) -> tuple[int, int]:
    latin_words = len(re.findall(r"[A-Za-z0-9']+", text))
    cjk_chars = len(CJK_RE.findall(text))
    return latin_words, cjk_chars


def estimate_seconds(text: str, wpm: float = 155.0) -> float:
    latin_words, cjk_chars = count_units(text)
    return round((latin_words / max(60.0, wpm)) * 60.0 + (cjk_chars / 4.2), 2)


def analyze_script(text: str, wpm: float = 155.0, scene_seconds: int = 6) -> dict:
    cleaned = re.sub(r"\r\n?", "\n", text).strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?。！？])\s+|\n+", cleaned) if s.strip()]
    latin_words, cjk_chars = count_units(cleaned)
    total_sec = estimate_seconds(cleaned, wpm=wpm)
    scene_count = max(1, math.ceil(total_sec / max(1, scene_seconds)))

    hook_text = sentences[0] if sentences else ""
    hook_sec = estimate_seconds(hook_text, wpm=wpm)
    hook_latin, hook_cjk = count_units(hook_text)

    warnings: list[str] = []
    if hook_sec > 3.5:
        warnings.append(f"Opening hook runs ~{hook_sec:.1f}s (target <= 3.0s for strong thumb-stop).")
    if total_sec > 35.0:
        warnings.append(f"Total script runs ~{total_sec:.1f}s; consider trimming to 15-24s for cold paid-social tests.")
    if not cleaned:
        warnings.append("Empty script input.")

    # Pack sentences greedily into scene beats
    beats: list[dict] = []
    cur_lines: list[str] = []
    cur_sec = 0.0
    for s in sentences:
        s_sec = estimate_seconds(s, wpm=wpm)
        if cur_lines and (cur_sec + s_sec > scene_seconds * 1.15):
            beats.append({"scene": len(beats) + 1, "est_seconds": round(cur_sec, 2), "text": " ".join(cur_lines)})
            cur_lines = [s]
            cur_sec = s_sec
        else:
            cur_lines.append(s)
            cur_sec += s_sec
    if cur_lines:
        beats.append({"scene": len(beats) + 1, "est_seconds": round(cur_sec, 2), "text": " ".join(cur_lines)})

    return {
        "latin_words": latin_words,
        "cjk_chars": cjk_chars,
        "wpm": wpm,
        "estimated_seconds": total_sec,
        "recommended_scenes": scene_count,
        "scene_length_seconds": scene_seconds,
        "hook": {
            "text": hook_text,
            "latin_words": hook_latin,
            "cjk_chars": hook_cjk,
            "estimated_seconds": hook_sec,
            "pass_3s_gate": hook_sec <= 3.5,
        },
        "beats": beats,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyze UGC video ad script duration, 3s hook budget, and scene beats offline.")
    parser.add_argument("input", nargs="?", help="Path to UTF-8 script file (reads stdin if omitted).")
    parser.add_argument("--wpm", type=float, default=155.0, help="Speaking rate in WPM (default: 155).")
    parser.add_argument("--scene-seconds", type=int, default=6, help="Target clip length per scene in seconds (default: 6).")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    raw = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
    report = analyze_script(raw, wpm=args.wpm, scene_seconds=args.scene_seconds)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Estimated duration: {report['estimated_seconds']}s ({report['latin_words']} words, {report['cjk_chars']} CJK chars @ {report['wpm']:.0f} WPM)")
        print(f"Recommended scenes ({report['scene_length_seconds']}s each): {report['recommended_scenes']}")
        h = report["hook"]
        status = "PASS" if h["pass_3s_gate"] else "TRIM"
        print(f"Opening hook [{status}]: {h['estimated_seconds']}s — \"{h['text']}\"")
        print("\nScene beats:")
        for b in report["beats"]:
            print(f"  Scene {b['scene']} (~{b['est_seconds']}s): {b['text']}")
        if report["warnings"]:
            print("\nWarnings:")
            for w in report["warnings"]:
                print(f"  - {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
