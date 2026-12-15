# OrbisWeb full-filesystem PKG builder

Builds an installable fake PKG from the official OrbisWeb v1.10 release, with filesystem access restrictions relaxed:

- Download folder can be set anywhere on the console filesystem (including `/mnt/usb0` and other mounted paths).
- Default download folder is set to `/mnt/usb0/Downloads/`.
- Previous `download_folder` setting is ignored on install so the new default applies.
- File manager / chooser prompts point to real absolute paths (`/`, `/mnt/usb0`, `/user`, etc.).

The build runs on GitHub Actions. It uses LibOrbisPkg to extract the official package, applies same-length binary string patches, rebuilds, validates, and publishes a GitHub release asset.

Download: https://github.com/aminegold1970-bot/OrbisWeb-USB0-PKG/releases/latest
