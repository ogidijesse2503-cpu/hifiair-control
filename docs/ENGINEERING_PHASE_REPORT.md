# KOGIDI RANGER RF31 — seven-phase engineering report

Date: 2026-12-23  
Repository: ogidijesse2503-cpu/hifiair-control  
Implementation branch: qualification/phase-1-7  
Base commit: 9f201f82a646da49b5bc875ba3c9331576bfc737

## Phase status

| Phase | Scope | Status |
|---|---|---|
| 1 | Repository audit, baseline, CI and source quality | Baseline audited; secure API, tests, Python 3.10–3.12 CI and CycloneDX SBOM generation implemented on an isolated branch. GitHub Actions run 51235061302 passed compilation, both test suites, SBOM generation and artifact upload on all three Python versions. |
| 2 | Read-only hardware identification | Router IP/HTTP and USB descriptors refreshed; static web asset retrieved read-only; exact PCB, RAM/flash, Wi-Fi and AT function remain incomplete. |
| 3 | Stock firmware recovery and offline analysis | Exact OEM update package now recovered and SHA-256 verified; vendor header, CP code regions, LZMA payloads and embedded N11/PXA1803 metadata analyzed offline. It is an update package, not a complete full-flash backup; Owner reports the N10-labelled RFAPI/FEM profile is currently running on this N11; operational compatibility is accepted for this current configuration. Board-wide equivalence and all-band calibration remain unverified. |
| 4 | Safe root method and recovery | Blocked: boot chain, signing, partitions, calibration preservation and recovery are unknown; no root method or flashable image is established. |
| 5 | Management software and USSD integration | USSD v2 integrated into FastAPI; mock-first API, session ownership, Origin/Host checks, request framing/size limits, rate limiting and audit logging implemented and tested. Real serial path remains disabled. |
| 6 | MTN/Airtel/Glo/T2 compatibility | Independent operator acceptance matrix defined; all live operator tests pending because modem access and recovery are not qualified. |
| 7 | Engineering release and acceptance | Source-preview engineering branch with CI SBOM artifact generation; no firmware image, release tag, device installation or hardware acceptance. |

## Phase 1 — repository and source quality

- Baseline commit: 9f201f82a646da49b5bc875ba3c9331576bfc737.
- Baseline GitHub Actions run 49804792968 passed on Python 3.10, 3.11 and 3.12.
- Current PR CI run 51235061302 passed compile, main/API tests, standalone USSD tests, CycloneDX SBOM generation and artifact upload on Python 3.10, 3.11 and 3.12.

- Follow-up documentation commits were pushed after the passing code-validation run. The first follow-up CI run (51236407912) was cancelled by the second documentation push; the connected GitHub credential cannot rerun that cancelled run (403). The successful code-validation run remains 51235061302; a fresh run on the final documentation tip is required before merge.

- The secure API test suite covers mock-only behavior, interactive USSD, missing/cross-origin rejection, invalid codes, browser session ownership, cookie persistence, oversized and chunked-body rejection, and rate limiting.
- Work remains isolated on qualification/phase-1-7; main has not been modified.
- Repository has no release tags/artifacts and no open-source license grant. Source provenance, licensing and contributor terms remain an owner decision.
- Runtime dependencies remain version ranges, not a complete pinned lockfile. CI SBOM artifacts are generated, but license/vulnerability review and lockfile generation remain open.
- The GitHub integration cannot read branch protection (403 permission response); no protection settings were changed.

## Phase 2 — read-only hardware identification

Latest PLM read-only recheck (2026-12-23): 192.168.1.1:80 reachable; HTTP GET returned 200, 7,869 bytes and title "LTE Wireless Router". USB PnP enumeration again showed VID_1286/PID_4E3D composite device, MI_00 Remote NDIS, MI_02 COM5 and MI_04 COM6. Both serial ports remained unopened; no bytes or AT commands were sent. The USB RNDIS adapter was Up. No reset or reboot occurred.

The router's static JavaScript asset /js/base.js was retrieved by HTTP GET (200; 409,158 bytes). Static strings include signal and network telemetry labels (RSSI, RSRP, RSRQ), operator, network selection, APN, version and upgrade/backup labels. These strings establish only that the UI bundle contains related labels/code references; they do not prove that any endpoint is safe, authenticated, read-only, or suitable to invoke. No candidate API route was called and no form or settings action was executed.

The two serial ports were not opened and no bytes or AT commands were sent. A separate Yuge ASR module FAQ shows one other module family's interface map, but that mapping is not assumed to apply to PBF3i_N11. The exact AT port remains unknown.

ASR's official product pages describe the ASR1803 family as Cat.4 and mention Cortex-A7, Linux/RTOS and QSPI NOR/NAND support. Those are SoC-family statements, not confirmation of this board's flash part, boot configuration or PCB revision.

## Phase 3 — stock firmware recovery

The exact historical sample filename, reported size and SHA-256 are recorded in hardware/qualification/STOCK_FIRMWARE_RECOVERY.md. A recursive Git tree inspection of the current qualification commit found no .bin, .img, .ubi, .itb, .trx, .elf or .dtb firmware/build payload; only the recovery-status document matched firmware-related paths. This earlier repository-tree check preceded the later user upload of the exact OEM update package. The uploaded package was subsequently re-read, measured and SHA-256 verified in the 2026-12-23 Phase 3 update below. It remains an update package, not a complete full-flash backup. No image repacking or device writing was performed.

## Phase 4 — safe root method and recovery

No custom root image can be qualified until exact PCB/component population, RAM/flash geometry, a complete verified stock backup, boot chain, partition map, image format/signature policy, Wi-Fi/calibration handling, modem path, board kernel/device tree, reproducible build and a separate-unit recovery rehearsal are established. No root claim or flashable artifact is produced.

## Phase 5 — management software

- Integrated standalone USSD v2 controller into FastAPI.
- Mock transport is default and simulates an interactive menu without contacting a carrier or router.
- Serial mode requires explicit configuration, a bearer token of at least 24 characters and a verified device path.
- API writes require an allowed Host, exact same-origin Origin header, Content-Length, 2 KiB body cap and per-client rate limit.
- Browser session cookie is HttpOnly/SameSite Strict, survives refresh, and owns its active USSD session.
- USSD replies are validated; arbitrary AT passthrough and automatic retries are not exposed.
- Audit logs record operation outcomes only, not USSD codes, responses, tokens, IMSI or IMEI.

## Phase 6 — operator qualification

The acceptance matrix defines separate tests for MTN, Airtel, Glo and T2: SIM recognition, network registration, LTE attach, APN, stability, radio telemetry, USSD lifecycle, Wi-Fi/LAN and rollback. Every live operator result remains pending. No live USSD code was sent.

## Phase 7 — engineering release

The qualification branch is a software/source preview, not a firmware release. It does not include a stock firmware image, root payload, Buildroot board package, release tag or device installer. CI produces environment SBOM artifacts, but a pinned lockfile, source-license review, complete hardware evidence and recovery rehearsal remain outstanding.

## Current release decision

**Engineering source preview only. Not flashable. Persistent root not established. Do not flash.** Preserve the SIM-unlock state, IMEI, calibration data, NVRAM, bootloader and current working firmware.


## Phase 3 update — OEM package received and verified (2026-12-23)

The uploaded `PBF3i_RF31_HKM0127_V002_2025-07-17-11-29-14.bin` is 7,544,832 bytes. Its computed SHA-256 is `5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D`, an exact match for the historical recorded hash.

Offline analysis identifies a vendor update package with `LOAD_TABLE_SIGN`, nine named `RW_CPZ_*` code regions plus `RW_CPZ_AREMAIN_`, multiple valid LZMA streams, web/config resources and RF/NVM/FOTA markers. Embedded configuration identifies product class `PBF3i_RF31_HKM0127_128Mb`, hardware `PBF3i_N11`, main chip `PXA1803`, model `LV01` and web UI `NZ_MIFI_WEB_V1.05.5.20`. Decompressed code strings include LTE/RRC, EMAC, NAS/EPS, SIM/USIM, Wi-Fi and RTOS references.

A 32 KiB RF-related payload contains the label `Falcon_PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114`. The owner has clarified that this N10 RFAPI/FEM package is currently running on the N11. Classify as operationally compatible for this exact current configuration based on owner-reported runtime evidence; preserve the profile unchanged. This does not prove PCB equivalence, calibration correctness on every band, or compatibility with modified firmware.

This file is **not** a verified full-flash backup. Its embedded NVM/FOTA/updater markers do not prove complete device-specific calibration/NVRAM or bootloader coverage. No write or flash was attempted. See `hardware/qualification/board/pbf3i_n11/FIRMWARE_PACKAGE_ANALYSIS.md` and the updated stock recovery note.


## Research addendum — 2026-12-23

ASR's official ASR1803 product information describes RF/RAM integration and support for QSPI NOR/NAND flash. Exact N11 external flash part, density and geometry remain unknown; separate RAM package presence must not be assumed. References: https://www.asrmicro.com/en/goods/proinfo/10.html and https://www.asrmicro.com/en/goods/proinfo/44.html.

A Quectel support response for a different ASR1803 EC200A-EU module states that its supported SWDownloader/QFlash path does not provide full flash readback and factory RF calibration/NV is not host-readable. This is not an RF31-specific ruling, but makes an OEM answer essential: https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207.

NCC frequency assignment sheets cover 700, 800, 900, 1800 and 2600 MHz; the official index and sheets are recorded in hardware/qualification/board/pbf3i_n11/RESEARCH_BLOCKER_CLEARANCE_DOSSIER.md. These allocations do not prove the LTE band used by a particular Kano cell site. MTN's 2025 audited report records a 5 MHz 900 MHz and 15 MHz 1800 MHz spectrum lease from T2, effective 1 October 2025, and a national roaming agreement. Operator-to-band assumptions must be measured per SIM and location.

The ETSI/3GPP TS 27.007 Release 18 clause 7.15 defines the +CUSD USSD command and session status behavior. The repository must test DCS/character-set handling and allow sufficient time for network response before enabling a real modem transport. Reference: https://www.etsi.org/deliver/etsi_ts/127000_127099/127007/18.07.00_60/ts_127007v180700p.pdf.

A detailed research and evidence plan has been added at hardware/qualification/board/pbf3i_n11/RESEARCH_BLOCKER_CLEARANCE_DOSSIER.md. It separates remotely researchable facts from evidence that requires board photos, OEM documentation or controlled operator tests.


## Research update — HKM0127+ manufacturer band specification

HKM's official product page for HKM0127+ lists ASR1803, LTE Cat.4, FDD LTE bands 1/3/5/8 and TDD band 40:
https://hkm.co.id/product/detail/28

The Indonesian government certificate 110089/DJID/2025 independently lists matching frequency ranges:
https://sertifikasi.postel.go.id/sertifikat/104221

This model-level specification aligns with the recovered package's HKM0127 / PXA1803 / PBF3i_N11 metadata, but the exact PCB revision and serial applicability still need OEM confirmation. The target operator qualification should prioritize B3 and B8 for MTN, Airtel, Glo and T2, then B1 where the serving RAT is LTE, and B40 where locally deployed. B20/B28/B7/B38 are not in HKM's published HKM0127+ band list and must not be promised without revision-specific OEM evidence.

The research dossier includes the official HKM contact page and the complete remaining evidence checklist.


## Software follow-up — safe Track A implementation

- Replaced serial input-buffer clearing with a dedicated reader thread and serialized command writes. `+CUSD` URCs arriving before or after `OK`, while idle, or after a command timeout are retained rather than silently discarded. Simulated serial tests cover these orderings. This is software-level behavior only; the RF31 COM port has not been opened and no live modem validation has occurred.
- USSD controller timeout is configurable using `HIFIAIR_USSD_TIMEOUT`, defaults to 120 seconds and is bounded to 1–180 seconds. The health endpoint reports the configured timeout. No automatic retries were added.
- Added a local APN reference library for user-entered operator profiles. The UI explicitly states that profiles are not applied to the router; no APN credentials or guessed operator defaults are included.
- Added manual operator diagnostics for home PLMN, serving PLMN, RAT, EARFCN, band, RSRP, RSRQ, SINR, APN and data/USSD outcomes, plus CSV export. Device identifiers and credentials are not requested.
- Added unit/API tests for these features. A new CI run is required to verify the complete latest branch tip before merge.
