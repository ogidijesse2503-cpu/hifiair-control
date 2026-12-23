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

The package contains an N10-labelled RF component string: `PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114`, while embedded product configuration identifies `PBF3i_N11`. The owner has clarified that this N10 RFAPI/FEM package is currently running on the N11 router. We therefore classify it as operationally compatible with this specific current configuration, based on owner-reported runtime evidence. This does not prove board-revision equivalence, all-band calibration validity, or compatibility with modified firmware. Preserve the exact working profile unchanged.

## Recovery decision

1. Preserve the original uploaded bytes unchanged; retain the computed SHA-256.
2. Continue offline analysis only. Do not modify, repack, patch, or flash this update package.
3. Identify the exact PCB revision, flash part/geometry and RF/FEM components without disturbing the working router.
4. Obtain a documented complete stock backup or vendor recovery package covering boot, system, modem, RF and NVM regions.
5. Establish device-specific physical partition layout, image signature/checksum rules, boot chain and recovery procedure.
6. Preserve the currently working N10 RFAPI/FEM profile unchanged; obtain board BOM and OEM confirmation for cross-revision and all-band calibration scope.
7. Verify that device-specific calibration, IMEI/NVRAM and SIM-unlock state can be preserved and restored.
8. Rehearse recovery on a separate recoverable unit before any write operation.

## Current no-go

No complete full-flash backup, verified physical partition map, confirmed signing policy, or tested recovery path is available. No persistent-root method or flashable custom image is established.

**Do not flash this file.** Preserve the current working firmware, modem calibration, IMEI, NVRAM and SIM-unlock state. Keep the OEM package and all decompressed proprietary payloads private; do not commit them to the repository.


## Additional research — backup feasibility and radio qualification

ASR's official ASR1803 pages describe integrated RF/RAM and support for QSPI NOR/NAND flash. This does not identify the N11 flash chip or prove that its RAM is a separate package:
- https://www.asrmicro.com/en/goods/proinfo/10.html
- https://www.asrmicro.com/en/goods/proinfo/44.html

A Quectel support answer for a different ASR1803-based EC200A-EU module says full SPI-NOR readback and host export of factory RF calibration/NV are unsupported for that module. This cannot be applied as a definitive RF31 restriction, but makes an OEM answer essential:
- https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207

NCC frequency assignment references for 700, 800, 900, 1800 and 2600 MHz are indexed at:
- https://www.ncc.gov.ng/industry/spectrum-administration/frequency-management-assignment
- https://www.ncc.gov.ng/media/1074/view
- https://www.ncc.gov.ng/media/1075/view
- https://www.ncc.gov.ng/media/1076/view
- https://www.ncc.gov.ng/media/1077/view
- https://www.ncc.gov.ng/media/7369/view

Treat these as spectrum allocation evidence, not proof of the band currently used by a particular Kano cell site. MTN's 2025 audited report records a 5 MHz 900 MHz and 15 MHz 1800 MHz spectrum lease from T2, effective 1 October 2025, and a national roaming agreement:
- https://doclib.ngxgroup.com/Financial_NewsDocs/MTN_Nigeria_-_2025_AFS.pdf

The ETSI/3GPP TS 27.007 Release 18 clause 7.15 defines the +CUSD USSD command and session status behavior:
- https://www.etsi.org/deliver/etsi_ts/127000_127099/127007/18.07.00_60/ts_127007v180700p.pdf

A detailed research and evidence plan has been added at hardware/qualification/board/pbf3i_n11/RESEARCH_BLOCKER_CLEARANCE_DOSSIER.md.
