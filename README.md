# OrbisWeb full-filesystem PKG builder

Builds an installable fake PKG from the official OrbisWeb v1.10 release with OrbisWeb's download-folder restrictions removed.

- Allows selecting any writable folder on the filesystem (including `/`, `/mnt/*`, `/user`, `/data`, etc.).
- Does **not** force `/mnt/usb0` and does **not** override your saved download folder setting.
- Updates the Files "Go to" prompt to show full absolute-path examples.

The build runs on GitHub Actions. It uses LibOrbisPkg to extract the official package, applies same-length binary string patches, rebuilds, validates, and publishes a GitHub release asset.

Download: https://github.com/aminegold1970-bot/OrbisWeb-USB0-PKG/releases/latest
