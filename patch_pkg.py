#!/usr/bin/env python3
"""Patch the extracted OrbisWeb package for broader filesystem/download access."""
from pathlib import Path
import sys

# All replacements must keep the exact same byte length.
REPLACEMENTS = [
    # Default download location.
    (b"/data/Wisp/Downloads", b"/mnt/usb0/Downloads/"),
    # Ignore an old download_folder setting left by a previous install.
    (b"download_folder", b"download_fold3r"),
    # Neutralize download-chooser policy blocks (return empty error string).
    (b"Downloads can go to a folder in /data or on a USB drive",
     b"\0ownloads can go to a folder in /data or on a USB drive"),
    (b"OrbisWeb keeps its own files there: choose another folder",
     b"\0rbisWeb keeps its own files there: choose another folder"),
    # Make the Go-to prompt show full filesystem examples.
    (b"Go to (/data, /mnt/usb0, ...)", b"Go to (/, /mnt/usb0, /user..)" ),
]

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit(f"not a directory: {root}")

# Validate lengths.
for old, new in REPLACEMENTS:
    if len(old) != len(new):
        raise SystemExit(f"length mismatch: {old!r} ({len(old)}) != {new!r} ({len(new)})")

total = 0
for old, new in REPLACEMENTS:
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        data = path.read_bytes()
        count = data.count(old)
        if count:
            path.write_bytes(data.replace(old, new))
            total += count
            print(f"patched {count} occurrence(s) of {old[:50]!r} in {path.relative_to(root)}")

if total == 0:
    raise SystemExit("error: no expected strings found; refusing to build")

print(f"total replacements: {total}")
