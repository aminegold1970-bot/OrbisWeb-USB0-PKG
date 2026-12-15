#!/usr/bin/env python3
"""Patch extracted OrbisWeb pkg for root filesystem download access."""
from pathlib import Path
import sys

REPLACEMENTS = [
    # Default download location -> "/" (C string terminates at NUL).
    (b"/data/Wisp/Downloads", b"/\0ata/Wisp/Downloads"),
    # Ignore saved download_folder setting so default applies.
    (b"download_folder", b"download_fold3r"),
    # Neutralize download-chooser policy blocks (return empty error string).
    (b"Downloads can go to a folder in /data or on a USB drive",
     b"\0ownloads can go to a folder in /data or on a USB drive"),
    (b"OrbisWeb keeps its own files there: choose another folder",
     b"\0rbisWeb keeps its own files there: choose another folder"),
    # Make "Data (/data)" place open filesystem root "/" instead of /data.
    # Label keeps same length (12 bytes).
    (b"Data (/data)", b"Root (/)    "),
    # Files "Go to" prompt.
    (b"Go to (/data, /mnt/usb0, ...)", b"Go to (/, /mnt/usb0, /user..)" ),
]

# Targeted binary patch: exact string "/data" (null-terminated) -> "/" (null-terminated)
# Only replaces the exact 6-byte sequence \0? No, we match b"/data\0" as bytes.
EXACT_REPLACEMENTS = [
    (b"/data\0", b"/\0ata\0"),  # 6 bytes -> 6 bytes; C reads as "/"
]

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit(f"not a directory: {root}")

for old, new in REPLACEMENTS + EXACT_REPLACEMENTS:
    if len(old) != len(new):
        raise SystemExit(f"length mismatch: {old!r} ({len(old)}) != {new!r} ({len(new)})")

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
    for old, new in EXACT_REPLACEMENTS:
        count = data.count(old)
        if count:
            data = data.replace(old, new)
            total += count
            print(f"patched {count}x exact {old!r} in {path.relative_to(root)}")
    if data != orig:
        path.write_bytes(data)

if total == 0:
    raise SystemExit("error: no expected strings found; refusing to build")

print(f"total replacements: {total}")
