#!/usr/bin/env python3
"""Patch extracted OrbisWeb v1.10 for real root-filesystem navigation.

This is not a label-only change. In eboot.bin the existing "Data (/data)" place
is wired to the real root string "/" by rewriting its RIP-relative path pointer.
"""
from pathlib import Path
import struct
import sys

# Same-length string replacements applied to every extracted binary.
REPLACEMENTS = [
    # Default download folder -> "/" (C string stops at the NUL).
    (b"/data/Wisp/Downloads", b"/\0ata/Wisp/Downloads"),
    # Ignore a saved download_folder from a previous install.
    (b"download_folder", b"download_fold3r"),
    # Neutralize download-chooser policy blocks (std::string from const char* stops at NUL).
    (b"Downloads can go to a folder in /data or on a USB drive",
     b"\0ownloads can go to a folder in /data or on a USB drive"),
    (b"OrbisWeb keeps its own files there: choose another folder",
     b"\0rbisWeb keeps its own files there: choose another folder"),
    # Files "Go to" prompt.
    (b"Go to (/data, /mnt/usb0, ...)", b"Go to (/, /mnt/usb0, /user..)"),
]

# Targeted eboot.bin edits (file offsets in the extracted official v1.10 eboot.bin).
# 1) The label string: "Data (/data)\0" -> "Root (/)\0   " (12 bytes).
LABEL_OFF = 0x5D04075
LABEL_OLD = b"Data (/data)\0"
LABEL_NEW = b"Root (/)\0    "

# 2) The RIP-relative LEA that loads the path for that place.
#    At file 0x1D3B3D: 48 8D 15 26 3F A1 05  lea rdx, [rip+0x5A13F26]
#    It points at "/data". Repoint it at the standalone "/" literal at VA 0x5B9259B.
LEA_OFF = 0x1D3B3D
DISP_OFF = 0x1D3B40
DISP_OLD = b"\x26\x3f\xa1\x05"
DISP_NEW = struct.pack("<i", 0x59C2B77)

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit(f"not a directory: {root}")

for old, new in REPLACEMENTS:
    if len(old) != len(new):
        raise SystemExit(f"length mismatch: {old!r} ({len(old)}) != {new!r} ({len(new)})")
if len(LABEL_OLD) != len(LABEL_NEW):
    raise SystemExit("label length mismatch")

total = 0
for path in root.rglob("*"):
    if not path.is_file():
        continue
    data = path.read_bytes()
    orig = data
    for old, new in REPLACEMENTS:
        count = data.count(old)
        if count:
            data = data.replace(old, new)
            total += count
            print(f"patched {count}x {old[:55]!r} in {path.relative_to(root)}")
    if data != orig:
        path.write_bytes(data)

eboot = root / "eboot.bin"
if not eboot.is_file():
    raise SystemExit("error: eboot.bin missing; refusing to build")
data = bytearray(eboot.read_bytes())
if data[LABEL_OFF:LABEL_OFF + len(LABEL_OLD)] != LABEL_OLD:
    raise SystemExit(f"label bytes at {LABEL_OFF:#x} are not the expected original")
if data[DISP_OFF:DISP_OFF + 4] != DISP_OLD:
    raise SystemExit(f"LEA displacement at {DISP_OFF:#x} is not the expected original")
data[LABEL_OFF:LABEL_OFF + len(LABEL_NEW)] = LABEL_NEW
data[DISP_OFF:DISP_OFF + 4] = DISP_NEW
eboot.write_bytes(data)
total += 2
print(f"patched real-root label and path pointer in eboot.bin ({LEA_OFF:#x} -> root '/')")

if total == 0:
    raise SystemExit("error: no expected strings found; refusing to build")
print(f"total replacements: {total}")
