#!/usr/bin/env python3
"""Patch the extracted OrbisWeb package so downloads default to /mnt/usb0."""
from pathlib import Path
import sys

REPLACEMENTS = [
    # Same length as the original, so the package's binaries keep their layout.
    (b"/data/Wisp/Downloads", b"/mnt/usb0/Downloads/"),
    # Ignore an old download_folder setting left by a previous install, so the
    # new default applies even when installing over an existing OrbisWeb.
    (b"download_folder", b"download_fold3r"),
]

root = Path(sys.argv[1])
if not root.is_dir():
    raise SystemExit(f"not a directory: {root}")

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
            print(f"patched {count} occurrence(s) of {old!r} in {path.relative_to(root)}")

if total == 0:
    raise SystemExit("error: no download-folder string found; refusing to build")

print(f"total replacements: {total}")
