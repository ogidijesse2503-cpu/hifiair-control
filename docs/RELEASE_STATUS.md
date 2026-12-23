# Release status — Engineering Preview v0.2.0

## Software source preview

The qualification branch integrates the recovered USSD v2 controller into the FastAPI application and adds a mock-first interactive transport. The default mode remains mock and cannot contact the carrier or physical router. API write requests require a valid Host, same-origin Origin header, bounded request size and rate-limit budget. Browser sessions own their active USSD session. Serial mode additionally requires a bearer token and an explicitly configured serial path.

The CI workflow covers Python 3.10, 3.11 and 3.12, compiles source, runs main/API and standalone USSD tests, and produces CycloneDX environment SBOM artifacts.

## Historical recovered archives

| Artifact | Recorded archive SHA-256 | Recovery result |
|---|---|---|
| Main engineering package | d12cb75e0c4b656ef6813f2cf9fc18126a7755b06a1d82898c40bfd4dc94ce2b | Recovered archive; verifier previously reported 15 files, flashable false |
| USSD component v2 | d1e553b233962f9588cdc7051dc5018da01b4b6e39bd24f423a256533e38be17 | Recovered archive; seven baseline tests |
| Hardware research update | 13e81538bcb37dfc6899e69b9c9b68af4982e7c5fa7fc7c3da587dcd31ef3255 | Research scaffold; no firmware binary |

These hashes identify ZIP archives, not firmware images. They have not been re-created or re-hashed by this branch.

## Hardware status

No verified full stock firmware binary/backup, flash geometry, partition map, bootloader recovery procedure, signing policy, board kernel/device tree, Wi-Fi chipset/driver/calibration, or internal modem-control path is available. The historical sample filename/hash in hardware/qualification/STOCK_FIRMWARE_RECOVERY.md is metadata only; its bytes are not in the accessible repository.

## Release decision

- Software source preview: in qualification; CI results must be checked on this branch before merging.
- Firmware binary: none.
- Flashable: **false**.
- Rooted/persistent root: **not established**.
- Physical router tests: read-only HTTP/IP/port discovery only; no modem command or setting change.
- Operator acceptance: MTN, Airtel, Glo and T2 all pending.

No firmware upload, reset, reboot, partition write or flashing is authorized. Preserve SIM-unlock state, IMEI, calibration, NVRAM and the current working firmware.
