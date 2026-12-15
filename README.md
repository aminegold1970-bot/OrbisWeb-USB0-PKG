# OrbisWeb root-filesystem PKG builder

Builds an installable fake PKG from the official OrbisWeb v1.10 release with OrbisWeb download-folder restrictions removed and default location set to `/`.

- Default download location: `/` (filesystem root).
- Ignores old saved `download_folder` setting so root default applies on install.
- Removes OrbisWeb's download-folder restriction checks.
- Updates Files "Go to" prompt to accept full absolute paths.

Build runs on GitHub Actions using LibOrbisPkg (extract -> same-length binary patch -> rebuild -> validate -> release).

**Note:** This removes OrbisWeb's own path limits only. Actual PS4 filesystem permissions depend on GoldHEN/jailbreak.
