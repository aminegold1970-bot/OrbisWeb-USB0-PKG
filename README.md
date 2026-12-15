# OrbisWeb real-root PKG builder

Builds an installable fake PKG from the official OrbisWeb v1.10 release with a real filesystem-root entry.

Unlike a label-only patch, this rewrites the compiled path pointer in `eboot.bin`: the place shown as **Root (/)** actually navigates to `/`.

- Default download location: `/`; old saved `download_folder` setting is ignored.
- Download-folder restriction blocks removed.
- Files "Go to" prompt accepts full absolute paths.

Build runs on GitHub Actions with LibOrbisPkg: extract → verify targeted binary patches → rebuild → validate → release.

Download: https://github.com/aminegold1970-bot/OrbisWeb-USB0-PKG/releases/latest
