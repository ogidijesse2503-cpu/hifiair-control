# RF31 hardware, image-authenticity and recovery investigation — supplemental findings

Date: 2026-12-23
Target: HiFiAir RF31 / PBF3i_N11 / PXA1803 / HKM0127
Branch: qualification/phase-1-7

## Executive decision

**Qualification remains NO-GO for any firmware write, root operation, repackaging or partition modification.** The available OEM .bin is an update package, not a verified full-device image. No device-specific signing policy, physical partition map, complete stock backup or tested recovery path has been established.

This document separates vendor-family facts from facts about the actual PBF3i_N11 board.

## 1. N10 RFAPI / XP5733-41 / FEM versus N11

### Direct package evidence
The uploaded package's product metadata identifies PBF3i_N11. A separate 32 KiB decompressed RF-related block contains:

`Falcon_PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114__RFVersion`

The label is evidence that the package carries an RFAPI/FEM software profile named for PBF3i_N10 and XP5733-41. It is **not** proof that the physical N11 board uses that exact PA/FEM, nor proof that N10 and N11 are electrically identical.

### External vendor evidence
Xinpletek's official product roadmap lists XP5733-41 as a 3×3 mm cellular PA for 4G plus Band 71, with 27.5/28/28 dBm output classes. It does not publish a PBF3i_N10/N11 compatibility matrix, FEM register map, calibration requirements or package integration guide:
- https://xinpletek.com/product.html

### Conclusion
**Unresolved; do not call it compatible or incompatible yet.** The part number is plausible as a cellular PA component, but the actual RF front-end population and board revision must be identified. Required evidence:
1. Clear, high-resolution, in-focus photos of both PCB sides, with shields removed only by a competent owner/technician if that can be done without damage.
2. Close-ups of every RF FEM/PA/LNA/switch component marking, antenna feed, matching network and board revision.
3. Manufacturer BOM/schematic or written confirmation that RFAPI v5.53d / FEM v5.45 RC11 is valid for that exact N11 PCB and RF component population.
4. Confirmation of RF calibration schema and whether this profile changes calibration tables or only control logic.

No inference from the N10 token alone is safe.

## 2. Flash and RAM components

ASR's official ASR1803 product information describes the SoC family as an integrated Cat.4 baseband/RF design with Cortex-A7 and memory, and states support for QSPI NOR/NAND flash:
- https://www.asrmicro.com/en/goods/proinfo/10.html
- https://www.asrmicro.com/en/goods/proinfo/44.html

This is family-level architecture information only. It does not disclose the exact external flash manufacturer, density, package, bus wiring, or the exact memory configuration populated on this PBF3i_N11 PCB. The package's `PBF3i_RF31_HKM0127_128Mb` product-class string is not a verified physical chip marking or a measured flash capacity.

Current PLM enumeration identifies the router as USB VID:PID 1286:4E3D with RNDIS and two serial interfaces. It does not enumerate internal flash/RAM part numbers. The laptop's own RAM/SSD inventory is unrelated and must not be used as router evidence.

**Required:** board photos showing all memory packages and legible top markings; then decode each marking against the chip maker's datasheet. If packages are under shields, obtain technician-assisted visual inspection. Do not attempt undocumented memory-bus probing or open serial ports for guessed commands.

## 3. Firmware package signing and verification

The uploaded .bin contains a vendor header marker `LOAD_TABLE_SIGN`, named load-table entries, and compressed regions. That marker establishes a format marker/table label only. It does **not** prove a cryptographic signature, identify an algorithm, establish a trust root, or show where verification occurs.

No signature block, public-key certificate, key identifier, digest algorithm, signature algorithm, secure-boot policy, anti-rollback counter, or boot-ROM verification flow has been authenticated from the available evidence. A SHA-256 checksum verifies file identity/integrity against a known digest; it is not a vendor authenticity signature.

Quectel's ASR-series documentation describes a download flow in which a host tool transfers a RAM-resident flasher, which writes a partition table and then image/NV/user data to selected partitions. This is useful ASR-family context, but it is not documentation for this ZTE/HiFiAir OEM package or its signing policy:
- https://docs.quectel.com/en/QuecPython/QuecPython/Application_guide/firmware-upgrade/firmware-burning.html

**Required to establish signing:** vendor-supplied package-format specification and verifier/tool version; a known-good signed package plus any documented signature metadata; verification logs from the OEM updater/boot chain; and written confirmation of secure-boot/anti-rollback behavior. Do not reverse-engineer trust keys from device memory or bypass signature enforcement.

## 4. Physical partition map

The package's compressed payload offsets are offsets within the update container, not physical flash addresses. The `RW_CPZ_*` labels describe update payload regions. They cannot be treated as physical partition names, offsets, erase blocks or complete flash coverage.

No physical partition map has been recovered. No MTD/GPT/FTL/bootloader table has been read from the target. The package does not establish boot ROM, first-stage loader, partition table location, redundant metadata, A/B slots, bad-block handling, or factory-data placement.

**Required:** OEM board-specific partition table or supported read-only diagnostic output with address/size/erase geometry; independent reconciliation against the exact flash datasheet and total density. Any read operation must be documented as read-only and must not require entering an undocumented mode or issuing guessed AT commands.

## 5. Complete stock backup and calibration preservation

The current 7,544,832-byte package is not a full-flash backup. It cannot be promoted to one because it has code/update regions and NVM/FOTA markers. Those markers do not prove it includes unique device calibration, IMEI-related NV, RF trim, Wi-Fi calibration, MAC addresses, SIM-lock state, bootloader or all partitions.

Quectel's ASR-family download documentation describes a write/download path, not a readback guarantee. A recent Quectel forum response for a different ASR1803-based EC200A-EU product says its supported update tools do not provide a complete flash readback and that factory NV/RF calibration are held internally and not separately host-readable. This is **not proof that the RF31 uses the same restriction**, but it is a serious warning against assuming a full backup can be obtained over USB:
- https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207

**Current state:** no complete verified stock backup exists in the project evidence. Do not claim otherwise.

A qualifying backup must include a documented complete set of boot/system/modem/NV/factory/calibration partitions, have per-region size and hash records, be read twice or otherwise independently verified, and be stored offline in at least two locations. Sensitive identifiers and calibration blobs must remain private and must never be committed to GitHub.

If the OEM does not support a complete readback, the acceptable alternative is a manufacturer-provided device-specific recovery image/process plus written confirmation of how unique calibration/NV is retained or restored. A generic firmware update package is not an adequate substitute.

## 6. Safe recovery method and rehearsal

No safe recovery method is currently established. A recovery procedure is not qualified until it is specific to this PCB/flash/boot chain, uses a known-good OEM image and tool, preserves device-unique data, and has been rehearsed successfully on a spare identical unit or a vendor-approved recoverable test unit.

Before any write is considered:
- Identify exact PCB revision, SoC marking, flash/RAM packages and RF FEM population.
- Obtain OEM package authenticity/signing and partition documentation.
- Obtain and verify the complete device backup or OEM-approved unique-data preservation/recovery mechanism.
- Obtain a written, model-specific unbrick/recovery procedure, including power/USB sequence and tool/driver versions.
- Rehearse on a spare identical unit; verify boot, management UI, SIM registration, data, Wi-Fi, USSD and restoration of calibration after recovery.
- Confirm rollback to the exact original build and verify all hashes.
- Keep the user's working router untouched until all gates pass.

## 7. Latest read-only PLM observation

On 2026-12-23 the PLM laptop enumerated:
- RNDIS: `USB\\VID_1286&PID_4E3D&MI_00`
- COM5: `USB\\VID_1286&PID_4E3D&MI_02`
- COM6: `USB\\VID_1286&PID_4E3D&MI_04`
- RNDIS address: 192.168.1.100; router gateway: 192.168.1.1.

Neither COM port was opened. No modem commands, HTTP write actions, reset, reboot, flash or configuration writes occurred.

## 8. Next evidence request

The next physical evidence required from the owner/technician is:
- One photo of the entire front of the PCB, square-on, high resolution.
- One photo of the entire back of the PCB.
- Close-up photos of the SoC, every memory package, and each RF FEM/PA package so top markings are readable.
- A photo of any PCB silkscreen/revision label.

Do not remove soldered shields, desolder components, short test pads, or connect probes. If a shield prevents visibility, stop and use a qualified repair technician.

## Gate status

| Gate | Status |
|---|---|
| N10/N11 RFAPI + FEM compatibility | OPEN — board BOM/markings and OEM confirmation absent |
| Physical flash/RAM part numbers | OPEN — no chip markings |
| Package cryptographic signing | OPEN — marker is not a signature proof |
| Physical partition map | OPEN — update offsets are not flash addresses |
| Complete stock + calibration backup | OPEN — no verified full dump or OEM equivalent |
| Safe recovery rehearsal | OPEN — no documented target-specific recovery |
| Persistent root/custom firmware | NOT AUTHORIZED — all prerequisite gates open |
