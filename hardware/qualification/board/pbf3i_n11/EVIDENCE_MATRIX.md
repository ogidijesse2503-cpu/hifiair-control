# PBF3i_N11 evidence matrix

Last reviewed: 2026-12-23. This matrix separates direct observations, repository-recorded evidence and unresolved hypotheses. It is not a hardware certification.

| Item | Evidence / source | Classification | Confidence | Remaining work |
|---|---|---|---|---|
| Router management IP | PLM read-only check: PLM 192.168.1.100, gateway 192.168.1.1; HTTP GET returned 200 and 7,869 bytes, page title LTE Wireless Router | Direct observation | High for current connection | Preserve response metadata; no configuration writes |
| HTTP management service | TCP 80 reachable; tested 443, 22, 23, 5555, 8080 and 8443 not reachable in this check | Direct observation | High for test window only | Recheck only if management interface changes |
| Board label | PBF3i_N11 in project/device context | Repository/device-context evidence | High for board family; PCB revision unknown | Photograph label and PCB revision when safely opened by owner |
| Firmware family | PBF3i_RF31_HKM0127_V002 string in recovered engineering context | Repository-recorded evidence | Medium-high | Confirm against a full, authenticated stock image |
| Stock firmware sample metadata | Owner-uploaded PBF3i_RF31_HKM0127_V002_2025-07-17-11-29-14.bin, 7,544,832 bytes, SHA-256 5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D | Binary analyzed offline; hash recomputed and matched historical record; binary intentionally not committed to public repository | High for sample integrity and metadata | Still not a full-flash backup; obtain OEM authentication and recovery procedure |
| Platform | ASR1803 / PXA1803 family identification in recovered context | Repository-recorded evidence | High at family level | Exact silicon stepping/package and PCB population unverified |
| Modem | ASR / Nezha_MIFI revision 1.057.072 recorded in recovered context | Repository-recorded evidence | Medium-high | Obtain direct read-only device evidence |
| Cellular capability | ASR's official ASR1803 product page describes a Cat.4 baseband/RF platform; project device context reports LTE Cat.4 | Vendor statement + repository evidence | High for ASR1803 family; not a full device test | Verify modem capability report if safely exposed |
| USB composite device | PLM PnP enumeration on 2026-12-23: VID 1286 / PID 4E3D, device status OK; MI_00 is Remote NDIS, MI_02 is USB Serial Device COM5, MI_04 is USB Serial Device COM6 | Direct observation | High for USB interface descriptors | Do not open serial ports or transmit bytes |
| Comparable ASR USB layout | Yuge's ASR module FAQ (v1.30) gives a port map for its CLM920 family: interface 0 RNDIS, 1 CDC-DATA, 2 DIAG, 3 AT, 4 Modem; the document identifies CLM920_JC3/JD3 as ASR1803S and CLM920_AC3 as ASR1802S | Vendor-family reference for other modules; not target-device evidence | Low for relevance to this router | Do not map COM5/COM6 by analogy; target firmware, driver and USB descriptors must independently confirm the function |
| Internal modem AT path | No verified endpoint; tested router TCP ports do not expose a known AT console | Unknown | None | Identify with read-only driver/USB descriptor evidence |
| Wi-Fi chipset / bus | Not established | Unknown | None | Identify exact chip, bus, driver, firmware and calibration dependency |
| RAM / flash | Part numbers and geometry not established | Unknown | None | Read-only chip/boot log evidence; no probing writes |
| Boot chain / partition map | Not established | Unknown | None | Authenticated full stock image and documented recovery |
| SIM unlock / calibration / NVRAM | Must be preserved; no verified backup | Critical unknown | None | No image writes until complete verified backup and recovery |
| Carrier compatibility | MTN, Airtel, Glo and T2 acceptance not run | Pending qualification | None | Run controlled per-operator test matrix after safe modem access is established |

## Evidence handling rules

- Keep photographs, identifiers and local raw dumps private; do not upload IMEI, IMSI, calibration, NVRAM, SIM data or OEM binaries to public GitHub.
- Mark each new result as direct observation, vendor statement, repository evidence or hypothesis.
- Record date, method, tool/version and SHA-256 for any file used as evidence.
- Do not treat a static JavaScript endpoint string, a USB COM port, or a related model's specification as proof of a usable modem interface.
- Do not send diagnostic AT commands until the target port is identified and the command is explicitly confirmed read-only and safe for the live data session.


## Vendor-family reference

ASR's official ASR1803 product information describes the chip family as Cat.4, with an integrated RF/baseband design, Cortex-A7 application processor, Linux/RTOS support and QSPI NOR/NAND boot options. These are vendor statements about the ASR1803 family, not proof that this router uses a particular memory part, boot configuration, kernel, partition map or board revision. Reference: https://www.asrmicro.com/en/goods/proinfo/10.html and https://www.asrmicro.com/en/goods/proinfo/44.html.


### Caution on comparable USB layouts

A Yuge ASR module FAQ documents one vendor's interface numbering for its CLM920 module family (interface 2 = DIAG, 3 = AT, 4 = Modem). That is not the HiFiAir PBF3i_N11 and must not be used to label COM5 or COM6. The current router enumerates MI_02 and MI_04 but the AT interface is not identified. Reference: https://iot.yuge-info.com/lib/exe/fetch.php?media=asr%3Acat4%3Adoc%3A%E4%B8%8A%E6%B5%B7%E5%9F%9F%E6%A0%BCasr%E6%A8%A1%E5%9D%97faq%E6%89%8B%E5%86%8C_v1.30.pdf.

## Latest read-only recheck — 2026-12-23

- Router HTTP GET to `http://192.168.1.1/`: status 200, 7,869 bytes, title `LTE Wireless Router`; TCP port 80 reachable.
- USB RNDIS adapter was Up. Composite device VID_1286/PID_4E3D was present and healthy; MI_00 = RNDIS, MI_02 = COM5 and MI_04 = COM6. Neither COM port was opened.
- Static JavaScript GET `/js/base.js`: status 200, 409,158 bytes. Static labels/identifiers include RSSI, RSRP, RSRQ, operator, network selection, APN, version and upgrade/backup terms. These are source-string observations only. No API route, form, upgrade, backup, or settings action was invoked.
- Recursive Git tree inspection at commit `2e34c8edace6c4125bfb78d866d49eabcfa870d1` found no firmware payload extensions (.bin, .img, .ubi, .itb, .trx, .elf, .dtb); only the stock-firmware recovery status document matched firmware-related paths.
- No modem command, configuration change, reset, reboot, firmware write, or flash operation occurred.


## OEM firmware package evidence — 2026-12-23

| Item | Evidence / source | Classification | Confidence | Remaining work |
|---|---|---|---|---|
| Uploaded OEM package integrity | Offline SHA-256 of 7,544,832-byte file exactly matches historical hash 5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D | Direct file observation | High for byte integrity | Preserve original unchanged and private |
| Product identity inside package | Embedded config: product class PBF3i_RF31_HKM0127_128Mb; hardware PBF3i_N11; main chip PXA1803; model LV01; web UI NZ_MIFI_WEB_V1.05.5.20 | Direct file observation | High for package metadata | Confirm against physical PCB revision and current router build |
| Package structure | LOAD_TABLE_SIGN, nine RW_CPZ code-region labels plus RW_CPZ_AREMAIN_, multiple valid LZMA streams and web/config resources | Direct file observation | High for identified structure | Decode vendor-specific table semantics only with additional reliable documentation |
| Modem software clues | Decompressed strings include LTE/RRC, EMAC, NAS/EPS and SIM/USIM references | Direct file observation | High that these strings exist | Do not infer source-level completeness or enabled features from strings alone |
| Wi-Fi/system clues | Decompressed payloads include WLAN settings, RTOS and system configuration references | Direct file observation | High that these strings exist | Identify chipset, bus and driver from board/driver evidence |
| RF profile label | 32 KiB payload contains Falcon_PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114; product config says PBF3i_N11 | Direct file observation | High for text | Preserve exact profile; owner reports this N10-named RFAPI/FEM is currently running on this N11. Board-wide equivalence and all-band calibration remain unverified |
| NVM/FOTA markers | NVM_BEGIN/END, FOTA_PKG, UPDATER markers and TerminalProfile.nvm/SystemControl.nvm references | Direct file observation | High for markers | Does not prove complete unit-specific NVRAM/calibration or restorable backup |
| Full-flash status | Package contains compressed update regions and padding; no complete physical partition map or full-flash backup established | Engineering conclusion | High that completeness is unproven | Obtain documented full stock backup and recovery path |
| Flash/root authorization | No flash, reset, reboot, modem command or configuration write performed | Direct activity record | High | No-go until full backup, signature policy, partition map and recovery are verified |

Detailed offline findings and component offsets: `FIRMWARE_PACKAGE_ANALYSIS.md`. The original firmware binary and decompressed payloads are not committed to the repository.


## Owner-reported operational RF compatibility — 2026-12-23

| Item | Evidence / source | Classification | Confidence | Remaining work |
|---|---|---|---|---|
| Current N10 RFAPI/FEM on N11 | Owner explicitly reports that the N10 RFAPI/FEM software package is currently running on the N11 router; package itself contains the matching N10-labelled profile string | Owner-reported runtime observation + direct package string | High for current configuration as reported; not independently queried from device | Preserve exact working profile. Obtain PCB BOM and OEM confirmation before claiming cross-revision or all-band calibration equivalence |
| ASR1803 RAM integration | ASR official product pages describe integrated RF/RAM and QSPI NOR/NAND flash support | Vendor-family statement | High at SoC family level | Exact N11 external flash marking and geometry still required |
| Nigerian LTE band plan | NCC assignment sheets cover 700/800/900/1800/2600 MHz and include nationwide state rows | Regulator assignment data | High for listed assignments; not a live site-band scan | Measure actual EARFCN/band by SIM in Kano and other test locations |
| USSD protocol | ETSI TS 27.007 Release 18 clause 7.15 defines +CUSD command/status/session behavior | Standards reference | High for protocol contract | Verify target modem implementation and actual AT port |
| Full-flash readback risk | Quectel support says readback/factory NV export is unsupported for its separate ASR1803 EC200A module | Vendor support statement for another product only | High for that product; low transferability to RF31 | Obtain RF31-specific OEM recovery/readback answer |


## HKM0127+ radio certificate — 2026-12-23

| Item | Evidence / source | Classification | Confidence | Remaining work |
|---|---|---|---|---|
| HKM0127+ certified radio frequencies | Indonesian government certificate 110089/DJID/2025 for HKM0127+ lists B5, B8, B3, B1, B40 frequency ranges and 2.4 GHz WLAN | Regulatory model-level evidence | High for the certificate record; uncertain mapping to exact PBF3i_N11 PCB | Obtain accredited test report and OEM confirmation that this certificate covers the exact N11 hardware revision |
| Nigerian band overlap | Certificate's B3/B8 overlap NCC's nationwide 1800/900 assignments; B20/B28/B7/B38 are not listed in certificate | Cross-source engineering inference | Moderate; model/revision linkage still unverified | Ask OEM for complete RF band matrix; measure actual EARFCN per operator SIM |
| “LTE 800” label in certificate | Listed UL 824–849 / DL 869–894 MHz maps to 3GPP LTE B5, not B20 | Standards-based mapping | High | Do not confuse with NCC's 800 MHz B20 allocation |
| LTE 2100 / B1 and B40 | Certificate lists 1920–1980 / 2110–2170 MHz B1 and 2300–2400 MHz B40 | Regulatory model-level evidence | High for certificate; local operator deployment unknown | Test only if local network advertises/serves those bands |


## Official HKM0127+ supported-band evidence — 2026-12-23

| Item | Evidence / source | Classification | Confidence | Remaining work |
|---|---|---|---|---|
| HKM0127+ band matrix | HKM official product page lists FDD 1/3/5/8 and TDD 40; CPU ASR1803 | Manufacturer model-level specification | High for model; exact PBF3i_N11 PCB revision link still needs OEM confirmation | Obtain written confirmation that this published model spec covers the exact N11 board/serial |
| Model-level government certification | Certificate 110089/DJID/2025 lists frequency ranges mapping to B5/B8/B3/B1/B40 | Regulatory model-level evidence | High for certificate record | Obtain underlying accredited radio test report |
| Nigerian common-band overlap | NCC 900/1800/2.1GHz assignment sheets include MTN, Airtel, Glo and 9mobile/T2; these map to B8/B3/B1 | Cross-source engineering inference | Moderate to high for allocation overlap; not proof of local LTE deployment | Measure actual RAT/EARFCN per SIM in Kano |
| Unsupported-band assumption | B20/B28/B7/B38 are absent from HKM's published HKM0127+ band list | Manufacturer published list | High for published list; not definitive for unlisted board revisions | Do not promise or attempt to enable these bands absent OEM evidence |
