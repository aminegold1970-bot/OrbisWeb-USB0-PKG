# OrbisWeb USB0 PKG builder

Builds an installable fake PKG from the official OrbisWeb v1.10 release, with the default download folder changed from `/data/Wisp/Downloads` to a folder on `/mnt/usb0`.

The build runs entirely on GitHub Actions. It uses LibOrbisPkg to extract the official package, patches the string in `eboot.bin`, rebuilds the package, validates it, and publishes the result as a GitHub release asset.

Download: https://github.com/aminegold1970-bot/OrbisWeb-USB0-PKG/releases/latest
