# Release status — Engineering Preview v0.1

## Recovered artifacts

| Artifact | Recorded archive SHA-256 | Recovery result |
|---|---|---|
| Main engineering package | `d12cb75e0c4b656ef6813f2cf9fc18126a7755b06a1d82898c40bfd4dc94ce2b` | Archive recovered; verifier reports 15 files, status ok, flashable false |
| USSD component v2 | `d1e553b233962f9588cdc7051dc5018da01b4b6e39bd24f423a256533e38be17` | Archive recovered; 7 unit tests pass |
| Hardware research update | `13e81538bcb37dfc6899e69b9c9b68af4982e7c5fa7fc7c3da587dcd31ef3255` | Research scaffold recovered; no firmware binary included |

These hashes identify recovered ZIP archives, not firmware images. An unofficial firmware sample is referenced by metadata/hash in research notes only and is intentionally excluded.

## Validation performed during repository preparation

- Main package verifier: passed.
- Main v0.1 unit tests: 6 passed.
- Standalone USSD v2 unit tests: 7 passed.
- Secret-pattern scan over recovered text files: no credential/token/private-key matches found.
- Compiled Python caches: excluded.
- Vendor/OEM firmware, bootloader, flash dumps, calibration data and images: excluded.
- License files / SPDX declarations: none found in recovered source archives.

## Not established

- No verified complete stock firmware backup.
- No verified bootloader/recovery path or flash/partition geometry.
- No exact Wi-Fi chipset/driver.
- No exact internal modem control path.
- No board-specific kernel/device tree or complete Buildroot external tree.
- No reproducible firmware image.

This is a source and documentation preview, not a flashable release.
