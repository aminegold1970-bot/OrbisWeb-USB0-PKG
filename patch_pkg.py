#!/usr/bin/env python3
"""Patch the extracted OrbisWeb package so downloads default to /mnt/usb0."""
from pathlib import Path
import sys

OLD = b"/data/Wisp/Downloads"
# Same length as OLD (20 bytes), so the package's binaries keep their layout.
NEW = b"/mnt/usb0/Downloads/"

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit(f"not a directory: {root}")

total = 0
for path in root.rglob("*"):
    if not path.is_file():
        continue
    data = path.read_bytes()
    count = data.count(OLD)
    if count:
        path.write_bytes(data.replace(OLD, NEW))
        total += count
        print(f"patched {count} occurrence(s) in {path.relative_to(root)}")

if total == 0:
    raise SystemExit("error: no download-folder string found; refusing to build")

print(f"total replacements: {total}")
