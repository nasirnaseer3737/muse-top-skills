#!/usr/bin/env python3
"""Check WCAG contrast ratio between two colours.

Usage:
    python3 check-contrast.py <foreground> <background>
    python3 check-contrast.py "#17171" "#FAFAF8"

Colours may be #rgb or #rrggbb, with or without the leading '#'.
Prints the ratio and whether it passes AA (4.5:1 normal text, 3:1 large
text). Exit code 0 when AA normal-text passes, 1 otherwise.
"""

from __future__ import annotations

import sys


def _channel(value: int) -> float:
    c = value / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"bad colour {hex_colour!r}: expected #rgb or #rrggbb")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast(fg: str, bg: str) -> float:
    light = max(luminance(fg), luminance(bg))
    dark = min(luminance(fg), luminance(bg))
    return (light + 0.05) / (dark + 0.05)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: check-contrast.py <foreground> <background>", file=sys.stderr)
        return 2
    try:
        ratio = contrast(argv[1], argv[2])
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    aa_normal = ratio >= 4.5
    aa_large = ratio >= 3.0
    print(f"contrast {argv[1]} on {argv[2]}: {ratio:.2f}:1")
    print(f"  AA normal text (4.5:1): {'PASS' if aa_normal else 'FAIL'}")
    print(f"  AA large text  (3.0:1): {'PASS' if aa_large else 'FAIL'}")
    return 0 if aa_normal else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
