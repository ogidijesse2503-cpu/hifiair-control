# Stock firmware recovery and image-analysis status

## Recovered OEM package

The exact historical sample has now been uploaded and verified offline:

- Filename: `PBF3i_RF31_HKM0127_V002_2025-07-17-11-29-14.bin`
- Size: 7,544,832 bytes
- Computed SHA-256: `5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D`
- Historical SHA-256: exact match
- Embedded product class: `PBF3i_RF31_HKM0127_128Mb`
- Embedded hardware version: `PBF3i_N11`
- Embedded main chip: `PXA1803`
- Embedded web UI: `NZ_MIFI_WEB_V1.05.5.20`

The binary has a vendor load table, nine named CP code regions plus a remainder region, multiple valid LZMA-compressed payloads, configuration/web resources, RF-related data and NVM/FOTA/updater markers. Detailed offsets and findings are recorded in `FIRMWARE_PACKAGE_ANALYSIS.md`.

## Important qualification

**The file is a structured OEM update package, not a verified full-flash backup.** Successful decompression and embedded board identifiers do not establish that it contains every physical partition or the bootloader, complete device-specific NVRAM, calibration, or recovery data.

An RF component string names `PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114`, while embedded product configuration identifies `PBF3i_N11`. This discrepancy is unresolved and must be checked against the actual board/RF/FEM population or vendor compatibility documentation before any image can be considered flashable.

## Recovery decision

1. Preserve the original uploaded bytes unchanged; retain the computed SHA-256.
2. Continue offline analysis only. Do not modify, repack, patch, or flash this update package.
3. Identify the exact PCB revision, flash part/geometry and RF/FEM components without disturbing the working router.
4. Obtain a documented complete stock backup or vendor recovery package covering boot, system, modem, RF and NVM regions.
5. Establish device-specific physical partition layout, image signature/checksum rules, boot chain and recovery procedure.
6. Resolve the N10 RFAPI versus N11 product configuration discrepancy.
7. Verify that device-specific calibration, IMEI/NVRAM and SIM-unlock state can be preserved and restored.
8. Rehearse recovery on a separate recoverable unit before any write operation.

## Current no-go

No complete full-flash backup, verified physical partition map, confirmed signing policy, or tested recovery path is available. No persistent-root method or flashable custom image is established.

**Do not flash this file.** Preserve the current working firmware, modem calibration, IMEI, NVRAM and SIM-unlock state. Keep the OEM package and all decompressed proprietary payloads private; do not commit them to the repository.
