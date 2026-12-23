# RF31 OEM firmware package — offline forensic analysis

Date: 2026-12-23  
Input filename: `PBF3i_RF31_HKM0127_V002_2025-07-17-11-29-14.bin`

## 1. Chain of custody and integrity

- File size: **7,544,832 bytes**.
- SHA-256: **`5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D`**.
- The computed SHA-256 exactly matches the previously recorded historical metadata.
- Analysis was performed offline against a read-only copy. The uploaded original was not modified.
- No router requests, modem commands, configuration changes, resets, reboots, or flash operations were performed.

## 2. Package identification

This is a structured vendor firmware/update package, not a raw full-flash dump.

Evidence:
- A vendor header contains `LOAD_TABLE_SIGN` and a table of named code regions.
- The table identifies nine `RW_CPZ_*` code regions plus `RW_CPZ_AREMAIN_`.
- The corresponding payload regions contain valid LZMA-Alone streams. The first nine stream starts and reserved block sizes align with the code-region table.
- At least 20 larger LZMA payload streams were decompressed successfully; further small compressed resources include web UI assets.
- The package also contains configuration/XML and web UI resources, RF-related data, and updater/FOTA/NVM marker strings.
- Large erased/padding regions are present. This is consistent with a packaged update layout and is not evidence of a complete physical flash readout.

## 3. Device compatibility evidence embedded in the package

An embedded configuration resource identifies:
- Product class: `PBF3i_RF31_HKM0127_128Mb`
- Hardware version: `PBF3i_N11`
- Main chip name: `PXA1803`
- Device name: `PBF3i`
- Model name: `LV01`
- Web UI version: `NZ_MIFI_WEB_V1.05.5.20`

This is strong internal evidence that the package targets the PBF3i_N11 / RF31 family. It corroborates the router-family context; it does not establish the exact PCB revision, flash geometry, or bootloader compatibility.

An embedded configuration field reports `version_date=28/10/2021`; this appears as configuration metadata and must not be treated as the package release date. A separate decompressed code string contains the build timestamp `Jul 17 2025 11:44:09`.

## 4. Compressed code-region inventory

The vendor table labels and matching LZMA payload starts are:

| Table label | File offset | Decompressed bytes |
|---|---:|---:|
| `RW_CPZ_1CODE_PS` | `0x004000` | 816,988 |
| `RW_CPZ_2CODEPSB` | `0x072000` | 1,015,616 |
| `RW_CPZ_3CODEPSC` | `0x0ED000` | 907,600 |
| `RW_CPZ_4CODEPSD` | `0x161000` | 984,628 |
| `RW_CPZ_5CODEPSE` | `0x1DD000` | 811,248 |
| `RW_CPZ_6CODE_AP` | `0x24C000` | 1,208,724 |
| `RW_CPZ_7CODE_NT` | `0x2DB000` | 944,632 |
| `RW_CPZ_8CODE_PL` | `0x353000` | 818,284 |
| `RW_CPZ_9CODEPLB` | `0x3BC000` | 761,948 |
| `RW_CPZ_AREMAIN_` | `0x405000` | 397,180 |

The decompressed strings include cellular protocol and modem software references such as LTE/RRC, EMAC, NAS/EPS and SIM/USIM, as well as Wi-Fi, RTOS and system-configuration references. These are component-identification clues, not a complete source-level description of each region.

Additional compressed regions were found after the CP code table. One 32 KiB decompressed region contains the RF profile string:

`Falcon_PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114__RFVersion`

The package's embedded device configuration says `PBF3i_N11`, while this RF profile label names `PBF3i_N10`. The owner has explicitly confirmed that this N10 RFAPI/FEM software package is currently running on the N11 router. Therefore, operational compatibility is accepted for this exact current configuration based on owner-reported runtime evidence. This does not prove cross-revision board equivalence, exact physical RF/FEM BOM, calibration correctness across every band, or compatibility with modified firmware. Preserve the currently working profile unchanged; do not substitute, edit, regenerate or flash RF data.

The package also contains `NVM_BEGIN/END`, `FOTA_PKG_S/E`, `UPDATER_S/E`, RF-address marker names, and references to `TerminalProfile.nvm`, `SystemControl.nvm` and `aci_rtos.cfg`. These show that NVM/configuration-related structures are represented in the package. They do not prove that the file contains a complete device-specific NVRAM/calibration backup.

## 5. What this file does and does not establish

Established:
- The file is authentic to the extent of the exact SHA-256 match against the prior recorded hash.
- It is structurally parseable as a vendor update package with multiple LZMA-compressed firmware regions and UI/config resources.
- Embedded product metadata identifies PBF3i_N11, RF31/HKM0127, PXA1803 and the known web UI version.
- The package contains cellular, Wi-Fi, RF and NVM/configuration-related component references.

Not established:
- That this is a complete byte-for-byte dump of all physical flash.
- A complete physical partition map, bootloader layout, signing policy, or verified boot/recovery sequence.
- Exact RAM/flash part numbers or board revision.
- Whether the exact physical RF/FEM BOM and factory calibration are validated across all bands and PCB revisions. Current N10 RFAPI/FEM operation on this N11 is owner-reported and accepted for this configuration.
- Whether all device-specific RF calibration, IMEI/NVRAM, SIM-unlock state, and factory data are present and restorable.
- A safe persistent-root method or a verified rollback procedure.

## 6. Engineering decision

**Classify this file as a verified OEM update package, not as a complete stock backup.**

It is now suitable for continued offline format analysis and comparison against the exact router build. It is not yet suitable for flashing, repacking, root modification, or use as the only recovery image.

Next evidence required:
1. Identify the exact PCB revision and RF/FEM components without disturbing the working router.
2. Obtain a documented complete stock backup or vendor recovery package that covers every required boot, system, modem, RF and NVM region.
3. Establish the package signature/checksum rules and physical partition map from reliable device-specific evidence.
4. Preserve the currently working N10 RFAPI/FEM profile; obtain OEM confirmation of the exact physical RF/FEM BOM and calibration scope across bands/revisions.
5. Rehearse restore on a separate recoverable unit before any write operation.

Preserve the original binary unchanged and keep it private. Do not publish the binary or decompressed proprietary payloads in the Git repository.
