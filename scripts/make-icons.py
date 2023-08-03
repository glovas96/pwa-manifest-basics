#!/usr/bin/env python3
"""Минимальные PNG без зависимостей (однотонные, для manifest)."""
import struct
import zlib
from pathlib import Path


def png_chunk(tag: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(tag + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)


def solid_png(size: int, rgb: tuple[int, int, int]) -> bytes:
    r, g, b = rgb
    raw = b""
    row = bytes([0] + [r, g, b] * size)
    for _ in range(size):
        raw += row
    compressed = zlib.compress(raw, 9)
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", ihdr)
        + png_chunk(b"IDAT", compressed)
        + png_chunk(b"IEND", b"")
    )


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "public" / "icons"
    out.mkdir(parents=True, exist_ok=True)
    (out / "icon-192.png").write_bytes(solid_png(192, (37, 99, 235)))
    (out / "icon-512.png").write_bytes(solid_png(512, (37, 99, 235)))
    safe = 460
    (out / "icon-maskable.png").write_bytes(solid_png(safe, (15, 23, 42)))
    print("wrote icons to", out)


if __name__ == "__main__":
    main()