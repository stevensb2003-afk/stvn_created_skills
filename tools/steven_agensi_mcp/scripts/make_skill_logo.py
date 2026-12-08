#!/usr/bin/env python3
"""
Zero-dependency 256x256 PNG skill icon generator for Agensi.io listings.
Renders crisp pixel-aligned monogram badges and optionally prints base64 data URL.
"""

from __future__ import annotations

import argparse
import base64
from pathlib import Path
import struct
import sys
import zlib

SIZE = 256

FONT_5X7: dict[str, list[str]] = {
    'A': ['01110', '10001', '10001', '11111', '10001', '10001', '10001'],
    'B': ['11110', '10001', '10001', '11110', '10001', '10001', '11110'],
    'C': ['01111', '10000', '10000', '10000', '10000', '10000', '01111'],
    'D': ['11110', '10001', '10001', '10001', '10001', '10001', '11110'],
    'E': ['11111', '10000', '10000', '11110', '10000', '10000', '11111'],
    'F': ['11111', '10000', '10000', '11110', '10000', '10000', '10000'],
    'G': ['01111', '10000', '10000', '10111', '10001', '10001', '01110'],
    'H': ['10001', '10001', '10001', '11111', '10001', '10001', '10001'],
    'I': ['11111', '00100', '00100', '00100', '00100', '00100', '11111'],
    'J': ['00111', '00010', '00010', '00010', '10010', '10010', '01100'],
    'K': ['10001', '10010', '10100', '11000', '10100', '10010', '10001'],
    'L': ['10000', '10000', '10000', '10000', '10000', '10000', '11111'],
    'M': ['10001', '11011', '10101', '10101', '10001', '10001', '10001'],
    'N': ['10001', '11001', '10101', '10011', '10001', '10001', '10001'],
    'O': ['01110', '10001', '10001', '10001', '10001', '10001', '01110'],
    'P': ['11110', '10001', '10001', '11110', '10000', '10000', '10000'],
    'Q': ['01110', '10001', '10001', '10001', '10101', '10010', '01101'],
    'R': ['11110', '10001', '10001', '11110', '10100', '10010', '10001'],
    'S': ['01111', '10000', '10000', '01110', '00001', '00001', '11110'],
    'T': ['11111', '00100', '00100', '00100', '00100', '00100', '00100'],
    'U': ['10001', '10001', '10001', '10001', '10001', '10001', '01110'],
    'V': ['10001', '10001', '10001', '10001', '10001', '01010', '00100'],
    'W': ['10001', '10001', '10001', '10101', '10101', '11011', '10001'],
    'X': ['10001', '10001', '01010', '00100', '01010', '10001', '10001'],
    'Y': ['10001', '10001', '01010', '00100', '00100', '00100', '00100'],
    'Z': ['11111', '00001', '00010', '00100', '01000', '10000', '11111'],
    '0': ['01110', '10011', '10101', '10101', '11001', '10001', '01110'],
    '1': ['00100', '01100', '00100', '00100', '00100', '00100', '01110'],
    '2': ['01110', '10001', '00001', '00110', '01000', '10000', '11111'],
    '3': ['11110', '00001', '00001', '01110', '00001', '00001', '11110'],
    '4': ['00010', '00110', '01010', '10010', '11111', '00010', '00010'],
    '5': ['11111', '10000', '11110', '00001', '00001', '10001', '01110'],
    '6': ['01110', '10000', '10000', '11110', '10001', '10001', '01110'],
    '7': ['11111', '00001', '00010', '00100', '01000', '01000', '01000'],
    '8': ['01110', '10001', '10001', '01110', '10001', '10001', '01110'],
    '9': ['01110', '10001', '10001', '01111', '00001', '00001', '01110'],
    '+': ['00000', '00100', '00100', '11111', '00100', '00100', '00000'],
    '-': ['00000', '00000', '00000', '11111', '00000', '00000', '00000'],
    '/': ['00001', '00010', '00010', '00100', '01000', '01000', '10000'],
    '.': ['00000', '00000', '00000', '00000', '00000', '01100', '01100'],
}


def parse_hex_color(value: str) -> tuple[int, int, int]:
    """Parse #RRGGBB hex string into an (R, G, B) tuple."""
    clean = value.strip().lstrip('#')
    if len(clean) != 6:
        raise ValueError(f'Invalid hex color {value!r}; expected #RRGGBB')
    return (int(clean[0:2], 16), int(clean[2:4], 16), int(clean[4:6], 16))


def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    """Build a valid PNG chunk with CRC32 checksum."""
    return struct.pack('>I', len(data)) + chunk_type + data + struct.pack('>I', zlib.crc32(chunk_type + data) & 0xFFFFFFFF)


def encode_png_rgb(rows: list[bytearray]) -> bytes:
    """Encode 256x256 RGB pixel rows into PNG bytes without external libraries."""
    raw = b''.join(b'\x00' + bytes(row) for row in rows)
    ihdr = struct.pack('>IIBBBBB', SIZE, SIZE, 8, 2, 0, 0, 0)
    return (
        b'\x89PNG\r\n\x1a\n'
        + png_chunk(b'IHDR', ihdr)
        + png_chunk(b'IDAT', zlib.compress(raw, level=9))
        + png_chunk(b'IEND', b'')
    )


def set_px(rows: list[bytearray], x: int, y: int, rgb: tuple[int, int, int]) -> None:
    """Paint a pixel cleanly within bounds."""
    if 0 <= x < SIZE and 0 <= y < SIZE:
        i = x * 3
        rows[y][i : i + 3] = bytes(rgb)


def render_badge(label: str, bg: tuple[int, int, int], accent: tuple[int, int, int], fg: tuple[int, int, int]) -> bytes:
    """Render a framed 256x256 icon badge centered around a 1-4 character monogram."""
    rows = [bytearray(bg * SIZE) for _ in range(SIZE)]

    # Accent frame and bottom accent bar
    pad = 16
    border = 6
    for y in range(SIZE):
        for x in range(SIZE):
            in_outer = pad <= x < SIZE - pad and pad <= y < SIZE - pad
            in_inner = pad + border <= x < SIZE - pad - border and pad + border <= y < SIZE - pad - border
            if in_outer and not in_inner:
                set_px(rows, x, y, accent)
            elif 204 <= y < 214 and 48 <= x < SIZE - 48:
                set_px(rows, x, y, accent)

    chars = list(label.upper()[:4]) or ['A', 'G']
    scale = 14 if len(chars) <= 2 else 11 if len(chars) == 3 else 8
    char_w = 5 * scale
    char_h = 7 * scale
    gap = scale
    total_w = len(chars) * char_w + (len(chars) - 1) * gap
    start_x = (SIZE - total_w) // 2
    start_y = 58 + ((132 - char_h) // 2)

    for idx, ch in enumerate(chars):
        glyph = FONT_5X7.get(ch, FONT_5X7['-'])
        cx = start_x + idx * (char_w + gap)
        for gy, row_bits in enumerate(glyph):
            for gx, bit in enumerate(row_bits):
                if bit == '1':
                    px0 = cx + gx * scale
                    py0 = start_y + gy * scale
                    for py in range(py0, py0 + scale):
                        for px in range(px0, px0 + scale):
                            set_px(rows, px, py, fg)

    return encode_png_rgb(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description='Generate a crisp 256x256 PNG monogram icon for Agensi listings.')
    parser.add_argument('--text', required=True, help='1-4 character monogram (e.g. AF, RAW, FB, UI)')
    parser.add_argument('--bg', default='#0F172A', help='Background hex color (#RRGGBB)')
    parser.add_argument('--accent', default='#38BDF8', help='Accent border/bar hex color (#RRGGBB)')
    parser.add_argument('--fg', default='#F8FAFC', help='Glyph hex color (#RRGGBB)')
    parser.add_argument('--out', required=True, help='Output .png path')
    parser.add_argument('--print-data-url', action='store_true', help='Print data:image/png;base64,... string')
    args = parser.parse_args()

    try:
        bg = parse_hex_color(args.bg)
        accent = parse_hex_color(args.accent)
        fg = parse_hex_color(args.fg)
    except ValueError as err:
        print(f'ERROR: {err}', file=sys.stderr)
        return 1

    png_bytes = render_badge(args.text, bg, accent, fg)
    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(png_bytes)

    print(f'LOGO_SAVED: {out_path} ({len(png_bytes)} bytes)')
    if args.print_data_url:
        b64 = base64.b64encode(png_bytes).decode('ascii')
        print(f'DATA_URL: data:image/png;base64,{b64}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
