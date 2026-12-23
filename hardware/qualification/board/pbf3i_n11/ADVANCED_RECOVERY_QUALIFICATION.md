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
**Operational compatibility is established for the user's current N11 configuration**, based on the owner's direct report that the N10 RFAPI/FEM software package is currently running on this N11 router. This removes the naming mismatch as a suspected operational incompatibility for this specific configuration. It does not prove that all N10/N11 PCB revisions are identical, that all calibration values are correct across every band, or that modified firmware can safely reuse the profile. Preserve the exact working profile unchanged. Remaining evidence:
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
| N10/N11 RFAPI + FEM operational compatibility | ESTABLISHED FOR CURRENT CONFIGURATION — owner reports N10 RFAPI/FEM is running on N11; board-wide equivalence and all-band calibration remain unverified |
| Physical flash/RAM part numbers | OPEN — no chip markings |
| Package cryptographic signing | OPEN — marker is not a signature proof |
| Physical partition map | OPEN — update offsets are not flash addresses |
| Complete stock + calibration backup | OPEN — no verified full dump or OEM equivalent |
| Safe recovery rehearsal | OPEN — no documented target-specific recovery |
| Persistent root/custom firmware | NOT AUTHORIZED — all prerequisite gates open |


## 9. Owner clarification — operational RF profile compatibility

On 2026-12-23 the owner explicitly clarified that the N10 RFAPI/FEM software package is currently running on the PBF3i_N11 router. This is recorded as owner-reported runtime evidence. Combined with the matching N10-labelled profile string found in the N11-targeted OEM package, this supports operational compatibility for this specific current N11 configuration.

This does not establish exact RF component BOM, board-revision interchangeability, factory calibration validity on every supported band, or compatibility with altered modem/kernel/bootloader software. Preserve the exact currently working profile bit-for-bit. No RF profile substitution, calibration regeneration or RF register changes are permitted in this qualification stage.

## 10. ASR1803 memory architecture

ASR's official ASR1803 product information describes integration of RF and RAM, and support for external QSPI NOR/NAND flash:
- https://www.asrmicro.com/en/goods/proinfo/10.html
- https://www.asrmicro.com/en/goods/proinfo/44.html

Do not assume a separate RAM package exists. Do not infer flash density from the firmware product-class string 128Mb. Identify the external flash by its physical top marking and exact PCB revision, then decode the part number using the manufacturer's datasheet. The family-level description does not establish the N11 flash vendor, density, package, bus wiring, erase geometry or boot configuration.

## 11. Full-flash readback risk

Quectel support has stated that full SPI-NOR readback and host export of factory RF calibration/NV are unsupported for its separate ASR1803-based EC200A-EU module. This is not an RF31-specific ruling, but it rejects the assumption that ASR1803 implies a supported full-flash dump:
- https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207

The RF31 OEM must answer in writing whether its own tool supports readback, which regions are readable, and how unique calibration/NV is preserved during service recovery. If readback is unsupported, the acceptable fallback is an OEM-approved service recovery route plus an explicit mechanism to retain or restore device-unique data, tested on a spare identical unit. An update package alone is not a backup.

## 12. Nigerian LTE band qualification

NCC publishes nationwide frequency assignment sheets covering 700, 800, 900, 1800 and 2600 MHz:
- Index: https://www.ncc.gov.ng/industry/spectrum-administration/frequency-management-assignment
- 700 MHz: https://www.ncc.gov.ng/media/1074/view
- 800 MHz: https://www.ncc.gov.ng/media/1075/view
- 900 MHz: https://www.ncc.gov.ng/media/1076/view
- 1800 MHz: https://www.ncc.gov.ng/media/1077/view
- 2600 MHz: https://www.ncc.gov.ng/media/7369/view

Engineering mapping for the RF qualification plan: 700 MHz APT = LTE B28; 800 MHz digital dividend = B20; 900 MHz = B8; 1800 MHz = B3; 2600 MHz FDD = B7; 2570–2620 MHz TDD = B38 family. NCC sheets are allocation evidence, not proof that a specific Kano cell site is currently transmitting LTE on each band.

MTN's 2025 audited report records a three-year lease from T2 Mobile of 5 MHz FDD at 900 MHz and 15 MHz FDD at 1800 MHz, effective 1 October 2025, plus a national roaming agreement:
- https://doclib.ngxgroup.com/Financial_NewsDocs/MTN_Nigeria_-_2025_AFS.pdf

Therefore, do not freeze the operator-to-band matrix from old third-party lists. Measure the actual serving EARFCN/band per SIM and location.

Xinpletek's public roadmap lists XP5733-41 as a 3×3 mm cellular PA for “4G + B71”, but does not provide a public RF register map, detailed band table, matching network, calibration instructions or N11 compatibility matrix:
- https://www.xinpletek.com/product.html

B71 and Nigerian APT700/B28 are distinct LTE bands. The roadmap entry is not enough to certify B28 support. Do not infer Nigerian B28 capability from “4G + B71”.

## 13. USSD command contract

ETSI/3GPP TS 27.007 Release 18 clause 7.15 defines +CUSD, including test/read/write forms, unsolicited responses, status values and cancellation:
- https://www.etsi.org/deliver/etsi_ts/127000_127099/127007/18.07.00_60/ts_127007v180700p.pdf

The implementation must handle DCS/character-set conversion, interactive replies, cancellation, terminal statuses and network timeouts. The repository's mock-first design is appropriate. Before real mode:
1. Identify the actual AT interface from this target's own USB descriptors, OEM documentation or vendor confirmation.
2. Obtain supported baud rate, flow control and unsolicited-result behavior.
3. Use a configurable timeout suitable for carrier response times; do not assume 25–30 seconds is always sufficient.
4. Test GSM 7-bit, UCS2/8-bit DCS, escaped strings, terminal statuses, timeouts and cancellation.
5. Do not auto-retry. Obtain explicit approval for each live code that may incur charges or change services.

## 14. Official APN starting points

- MTN: APN web.gprs.mtnnigeria.net; official setup by texting SETTINGS to 3888. https://www.mtn.ng/personal/internet-settings/
- Airtel: APN Internet.ng.airtel.com, blank username/password; automatic setup by texting Internet to 232. https://webuat.airtel.com.ng/ng/personal/faq
- Glo: official self-care page lists APN as APN and username/password as Flat. Confirm with current SIM settings because these values are unusual. https://www.gloworld.com/ng/self-care/
- T2: APN T2mobile, blank username/password; settings by texting SETTINGS to 790. https://www.t2mobile.com.ng/data

Use these as editable operator profiles, not immutable firmware constants. Confirm current settings from the SIM/operator before testing.

## 15. Remaining blocker closure

### Remote work now possible
- Correct the evidence classification for N10 RFAPI/FEM compatibility.
- Preserve and document the working RF profile.
- Maintain mock-only USSD and improve protocol tests.
- Build the operator matrix around B3/B8 first, then B20/B28/B7/B38 where the RF chain and local sites support them.
- Request written OEM documentation.

### Requires physical board evidence
- Exact PCB revision and silkscreen.
- SoC top marking/package.
- External flash top marking, manufacturer and density.
- Any separate RAM package, if present.
- PA/FEM/LNA/switch/tuner markings and antenna feed layout.
- Wi-Fi chipset marking, bus, firmware and calibration dependency.

Capture square-on, high-resolution photos of both PCB sides and close-ups of all markings. Do not desolder, remove soldered RF shields, short test pads or probe powered RF circuitry. Use a qualified technician if shielding prevents visual identification.

### Requires OEM/vendor written answers
1. Is firmware PBF3i_RF31_HKM0127_V002 the correct signed package for this exact N11 PCB revision and serial range?
2. Is the current XP5733-41 RFAPI v5.53d / FEM v5.45 RC11 profile approved for this exact board and its factory-supported LTE bands?
3. What exact bands, PA/FEM parts, antenna matching and calibration datasets are supported? Is B28 supported by the installed RF front end?
4. What is the package signature format, signing algorithm, certificate/key ID, trusted verifier location and anti-rollback behavior?
5. What is the authoritative physical partition map, flash geometry, bad-block/ECC handling and package-to-partition mapping?
6. Does the RF31 service tool support full readback? If not, what is the official recovery process and how are unique RF calibration, NVRAM, Wi-Fi calibration/MAC, IMEI-related data and SIM-lock state preserved/restored?
7. What are the supported USB interface roles, AT port, baud/flow control, diagnostic commands, modem firmware identifiers and recovery drivers?
8. Is there a recoverable spare-unit procedure and OEM-approved restoration process?

### Release gate
No root, repackaging, partition modification, RF tuning or firmware write until exact hardware, signed-package policy, partition layout, unique-data preservation and a model-specific recovery rehearsal are established. If OEM policy does not permit full readback, use a documented OEM service-recovery alternative rather than undocumented extraction.

## 16. Evidence hierarchy

1. Target-device direct observations and exact PCB markings.
2. OEM documentation for this exact RF31/N11 hardware revision.
3. ASR/Xinpletek component-family documentation.
4. NCC frequency assignments and operator disclosures.
5. 3GPP/ETSI standards for protocol behavior.
6. Related ASR1803 modules and third-party frequency databases, used only as leads, never as target-specific proof.

This investigation did not alter the live router. It did not send modem commands, alter APNs, change band locks, reset/reboot, enter boot/download mode, read/write flash or publish OEM firmware/calibration data.
