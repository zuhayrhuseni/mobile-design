#!/usr/bin/env python3
"""Compares screenshots pixel by pixel: two files, or two folders of the same names.

  compare.py <before> <after> [--allow 0.1] [--diff folder] [--pairs folder]
  compare.py <baseline folder> <new folder> --accept    a person approved the new look

Fails when more than --allow percent of the pixels differ, a size differs, or a shot has no
twin. --diff writes the new shot faded with what changed in magenta; --pairs writes before and
after side by side, for a pull request. macOS only (reads images with `sips`).
"""
import argparse
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

NEAR = 8  # how far a colour channel may drift before a pixel counts as changed
SRGB = "/System/Library/ColorSync/Profiles/sRGB Profile.icc"


def sips(*words):
    subprocess.run(["sips"] + [str(w) for w in words], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read(path):
    """(width, height, rows from the top, each 3 bytes a pixel in blue, green, red)."""
    with tempfile.TemporaryDirectory() as folder:
        bmp = Path(folder) / "x.bmp"
        sips("-s", "format", "bmp", path, "--out", bmp)
        data = bmp.read_bytes()
    start, = struct.unpack_from("<I", data, 10)
    width, height, _, bits = struct.unpack_from("<iihh", data, 18)
    step, stride = bits // 8, (width * bits + 31) // 32 * 4
    if step not in (3, 4):
        raise SystemExit("{}: {} bits a pixel is not supported".format(path, bits))
    rows = []
    for y in range(abs(height)):
        row = data[start + y * stride:start + y * stride + width * step]
        if step == 4:
            plain = bytearray(width * 3)
            for channel in range(3):
                plain[channel::3] = row[channel::4]
            row = bytes(plain)
        rows.append(row)
    return width, abs(height), rows if height < 0 else rows[::-1]


def write(path, width, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    pad = b"\0" * (-width * 3 % 4)
    body = b"".join(bytes(row) + pad for row in reversed(rows))
    head = b"BM" + struct.pack("<IHHI", 54 + len(body), 0, 0, 54) + struct.pack("<IiiHHIIiiII", 40, width, len(rows), 1, 24, 0, len(body), 0, 0, 0, 0)
    with tempfile.TemporaryDirectory() as folder:
        bmp = Path(folder) / "x.bmp"
        bmp.write_bytes(head + body)
        sips("-s", "format", "png", bmp, "--out", path)
    if Path(SRGB).exists():  # without a profile, some viewers shift the colours
        sips("--embedProfile", SRGB, path)


def compare(before, after, diff=None, pair=None):
    """What to say about two shots, and the percent of pixels that changed (None: not comparable)."""
    wide, high, old = read(before)
    wide2, high2, new = read(after)
    if pair:
        gap, tall = b"\xff" * 72, max(high, high2)
        blank = [b"\xff" * (wide * 3)] * (tall - high), [b"\xff" * (wide2 * 3)] * (tall - high2)
        write(pair, wide + 24 + wide2, [a + gap + b for a, b in zip(old + blank[0], new + blank[1])])
    if (wide, high) != (wide2, high2):
        return "different sizes, {}x{} and {}x{}".format(wide, high, wide2, high2), None
    changed, left, right, top, bottom, drawn = 0, wide, -1, None, None, []
    for y, (a, b) in enumerate(zip(old, new)):
        spots = [] if a == b else [x for x in range(wide) if a[x * 3:x * 3 + 3] != b[x * 3:x * 3 + 3]
                                   and max(abs(a[x * 3 + c] - b[x * 3 + c]) for c in range(3)) > NEAR]
        if spots:
            changed += len(spots)
            left, right, bottom = min(left, spots[0]), max(right, spots[-1]), y
            top = y if top is None else top
        if diff:
            row = bytearray(b.translate(FADE))
            for x in spots:
                row[x * 3:x * 3 + 3] = b"\xff\x00\xff"
            drawn.append(row)
    if diff and changed:
        write(diff, wide, drawn)
    part = 100.0 * changed / (wide * high)
    where = "" if not changed else ", between ({}, {}) and ({}, {})".format(left, top, right, bottom)
    return "{:.3f}% changed{}".format(part, where), part


FADE = bytes(170 + v // 3 for v in range(256))


def main():
    ask = argparse.ArgumentParser(description="Compare screenshots.")
    ask.add_argument("before", type=Path)
    ask.add_argument("after", type=Path)
    ask.add_argument("--allow", type=float, default=0.1, help="percent of pixels that may differ")
    ask.add_argument("--diff", type=Path)
    ask.add_argument("--pairs", type=Path)
    ask.add_argument("--accept", action="store_true", help="make the new shots the baseline")
    said = ask.parse_args()
    if said.after.is_dir():
        names = sorted({p.name for d in (said.before, said.after) if d.is_dir() for p in d.glob("*.png")})
        twins = [(n, said.before / n, said.after / n) for n in names]
    else:
        twins = [(said.after.name, said.before, said.after)]
    if not twins:
        raise SystemExit("No screenshots to compare.")
    if said.accept:
        for name, before, after in twins:
            if after.exists():
                before.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(str(after), str(before))
                print("baseline: {}".format(before))
        return 0
    failed = 0
    for name, before, after in twins:
        if not before.exists() or not after.exists():
            words, good = "no baseline yet" if after.exists() else "missing from the new shots", False
        else:
            words, part = compare(before, after, said.diff and said.diff / name, said.pairs and said.pairs / name)
            good = part is not None and part <= said.allow
        failed += not good
        print("{} {}: {}".format("same   " if good else "CHANGED", name, words))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
