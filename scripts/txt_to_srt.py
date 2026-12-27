#!/usr/bin/env python3
"""Convert plain spoken script text into timed SRT or WebVTT subtitles offline (zero API keys)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CJK_RE = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")


def format_timestamp(seconds: float, vtt: bool = False) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hours = ms_total // 3_600_000
    minutes = (ms_total % 3_600_000) // 60_000
    secs = (ms_total % 60_000) // 1000
    ms = ms_total % 1000
    sep = "." if vtt else ","
    return f"{hours:02d}:{minutes:02d}:{secs:02d}{sep}{ms:03d}"


def split_into_cues(text: str, max_chars: int = 38) -> list[str]:
    cleaned = re.sub(r"\r\n?", "\n", text).strip()
    if not cleaned:
        return []
    # Split first by explicit newlines, then by sentence punctuation.
    raw_segments: list[str] = []
    for para in cleaned.split("\n"):
        para = para.strip()
        if not para:
            continue
        parts = re.split(r"(?<=[.!?。！？;；])\s*", para)
        for part in parts:
            part = part.strip()
            if part:
                raw_segments.append(part)

    cues: list[str] = []
    for seg in raw_segments:
        if len(seg) <= max_chars:
            cues.append(seg)
            continue
        if CJK_RE.search(seg) and " " not in seg:
            for i in range(0, len(seg), max_chars):
                chunk = seg[i : i + max_chars].strip()
                if chunk:
                    cues.append(chunk)
        else:
            words = seg.split()
            buf: list[str] = []
            for w in words:
                candidate = " ".join(buf + [w])
                if buf and len(candidate) > max_chars:
                    cues.append(" ".join(buf))
                    buf = [w]
                else:
                    buf.append(w)
            if buf:
                cues.append(" ".join(buf))
    return cues


def estimate_duration(cue: str, wpm: float = 155.0, min_sec: float = 1.1, max_sec: float = 4.5) -> float:
    cjk_chars = len(CJK_RE.findall(cue))
    latin_words = len(re.findall(r"[A-Za-z0-9']+", cue))
    # ~4.2 CJK chars/sec ~ 155 WPM equivalent
    sec = (latin_words / max(60.0, wpm)) * 60.0 + (cjk_chars / 4.2)
    return max(min_sec, min(max_sec, round(sec, 2)))


def text_to_subtitles(
    text: str,
    fmt: str = "srt",
    wpm: float = 155.0,
    max_chars: int = 38,
    gap_sec: float = 0.08,
) -> str:
    cues = split_into_cues(text, max_chars=max_chars)
    is_vtt = fmt.lower() == "vtt"
    out: list[str] = ["WEBVTT", ""] if is_vtt else []
    cursor = 0.0
    for idx, cue in enumerate(cues, start=1):
        dur = estimate_duration(cue, wpm=wpm)
        start = cursor
        end = cursor + dur
        cursor = end + gap_sec
        if not is_vtt:
            out.append(str(idx))
        out.append(f"{format_timestamp(start, vtt=is_vtt)} --> {format_timestamp(end, vtt=is_vtt)}")
        out.append(cue)
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert plain spoken script text into timed SRT/VTT subtitles offline.")
    parser.add_argument("input", nargs="?", help="Path to UTF-8 text file (reads stdin if omitted).")
    parser.add_argument("-o", "--output", help="Output file path (writes stdout if omitted).")
    parser.add_argument("-f", "--format", choices=["srt", "vtt"], default="srt", help="Subtitle output format (default: srt).")
    parser.add_argument("--wpm", type=float, default=155.0, help="Spoken words per minute for English timing (default: 155).")
    parser.add_argument("--max-chars", type=int, default=38, help="Max characters per caption line (default: 38 for 9:16 mobile).")
    args = parser.parse_args(argv)

    raw = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
    result = text_to_subtitles(raw, fmt=args.format, wpm=args.wpm, max_chars=args.max_chars)
    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
    else:
        sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
