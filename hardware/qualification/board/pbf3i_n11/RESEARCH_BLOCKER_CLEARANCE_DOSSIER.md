# KOGIDI RANGER RF31 — research and blocker-clearance dossier

Date: 2026-12-23
Target: HiFiAir / PBF3i_N11 / RF31 / HKM0127 / PXA1803
Branch: qualification/phase-1-7
Status: desk research consolidated; physical and OEM evidence still required; no firmware write authorized.

## Executive conclusion

Research has clarified the architecture, radio bands, USSD protocol, APN starting points and recovery risks. It cannot establish the exact physical flash, RF front end, boot chain, partition layout or supported recovery procedure for this specific N11 board.

The working router must remain on its current firmware. No persistent root, repackaging, partition modification, RF tuning, firmware write, boot-mode entry, reset or reboot is authorized.

### Established or clarified
- Owner reports the N10-labelled RFAPI/FEM software is currently running on this N11. Operational compatibility is accepted for this exact current configuration. Preserve it unchanged.
- ASR says ASR1803 integrates RF/RAM and supports QSPI NOR/NAND flash. This does not identify the N11 external flash.
- Full-flash readback is not guaranteed by ASR1803. Quectel support says its different ASR1803 EC200A-EU module does not support full flash readback through its supported toolchain.
- NCC publishes nationwide allocations in 700, 800, 900, 1800 and 2600 MHz ranges. Engineering LTE targets include B28, B20, B8, B3, B7 and B38, subject to the installed RF front end and local cell deployment.
- ETSI/3GPP TS 27.007 defines the +CUSD USSD protocol, but the target's AT port and modem implementation remain unverified.
- Official operator APN instructions provide starting profiles, but each must be confirmed against the actual SIM/operator.

## 1. Device and package baseline

- Board family: PBF3i_N11.
- Product family: PBF3i_RF31_HKM0127.
- Main chip family: PXA1803 / ASR1803.
- Embedded web UI version: NZ_MIFI_WEB_V1.05.5.20.
- Management IP: 192.168.1.1.
- USB VID/PID: 1286:4E3D.
- Enumerated interfaces: MI_00 RNDIS, MI_02 COM5, MI_04 COM6. Their modem functions are not established; neither COM port was opened.
- OEM update package: 7,544,832 bytes; SHA-256 5AD7A0E1EC0AD2BF9B7D5D2BC4549001B84DA18585491A4AA05113711B91BC8D. This is a structured update package, not a verified complete flash dump.

RF profile string found in the package:
Falcon_PBF3i_N10_XP5733-41_RFAPI_v5.53d_FEM_v5.45_RC11_20241114__RFVersion

Owner-reported runtime fact: the N10 RFAPI/FEM package is currently running on the N11. Treat operational compatibility as established for this exact configuration. Do not generalize to all PCB revisions or modified firmware. Do not alter the working profile.

## 2. ASR1803 memory architecture

ASR official references:
- https://www.asrmicro.com/en/goods/proinfo/10.html
- https://www.asrmicro.com/en/goods/proinfo/44.html

ASR describes ASR1803 as integrating RF and RAM, with external QSPI NOR/NAND flash support. Therefore:
1. Do not assume a separate RAM package must be visible.
2. Do not infer flash density from the firmware product-class string 128Mb.
3. Identify external flash from physical top markings and exact PCB revision, then decode using the chip manufacturer's datasheet.
4. Record flash technology, density, voltage, package, bus, page size, erase size, ECC/OOB requirements and supported read method.
5. Identify Wi-Fi chipset, bus, firmware, driver and calibration storage.

Required physical evidence:
- Whole PCB front and back, square-on and in focus.
- SoC top marking.
- Every external memory package marking.
- Wi-Fi chip marking.
- PA/FEM/LNA/switch/tuner markings.
- PCB silkscreen/revision and antenna feed area.

Do not desolder, remove soldered RF shields, short pads, probe a powered board or attempt undocumented memory access. Use a qualified technician if a shield blocks markings.

## 3. Backup and recovery — highest-risk blocker

Quectel support for a different ASR1803-based EC200A-EU module states that complete SPI-NOR readback is unsupported through its supported SWDownloader/QFlash path and factory RF calibration/NV is not host-readable:
https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207

This is not an RF31-specific ruling. It is sufficient to reject the assumption that ASR1803 implies a supported full-flash dump.

Required RF31 OEM response:
- Is complete raw flash readback supported for this exact RF31/N11 hardware and firmware?
- Which official tool, driver, mode and region map are supported, and is the operation guaranteed read-only?
- If not, what exact service recovery process restores the unit?
- How are unique RF calibration, NVRAM, IMEI-related data, Wi-Fi calibration/MAC and SIM-lock state preserved/restored?
- Can the method be rehearsed on a spare identical unit?

Acceptable fallback if full readback is unsupported:
- OEM-supplied exact-model recovery package and service procedure.
- Explicit OEM confirmation of how unique calibration and identity data survive or are restored.
- Successful recovery rehearsal on a spare identical or OEM-approved recoverable unit.
- Independent verification of original firmware, network registration, data, Wi-Fi, USSD and calibration.

A generic update package is not a complete backup. Do not use undocumented boot-ROM/JTAG/SWD/USB download tricks as a substitute for vendor-supported recovery.

## 4. Image authenticity, boot chain and partition map

The marker LOAD_TABLE_SIGN is a format marker/table label, not proof of cryptographic signing. Current evidence does not establish signature algorithm, trusted public key, certificate, verifier location, boot chain, secure-boot state, anti-rollback counter, physical partition map, A/B slots, factory-data placement or package-to-partition mapping.

General U-Boot references explain signed FIT image verification, but do not prove this router uses U-Boot or FIT:
- https://docs.u-boot-project.org/en/v2026.10/usage/fit/signature.html
- https://docs.u-boot-project.org/en/v2026.10/usage/fit/verified-boot.html

Required evidence:
1. OEM package-format specification and official verifier/version.
2. Known-good OEM package with documented signature metadata.
3. OEM confirmation of secure-boot and rollback policy.
4. Board-specific partition map with exact flash geometry.
5. Verified mapping between update payload names and physical regions.
6. OEM-supported restore method.

Do not bypass signature checks or infer a partition map from compressed package offsets.

## 5. Nigerian LTE band qualification

NCC frequency assignment index:
https://www.ncc.gov.ng/industry/spectrum-administration/frequency-management-assignment

NCC assignment sheets:
- 700 MHz: https://www.ncc.gov.ng/media/1074/view
- 800 MHz: https://www.ncc.gov.ng/media/1075/view
- 900 MHz: https://www.ncc.gov.ng/media/1076/view
- 1800 MHz: https://www.ncc.gov.ng/media/1077/view
- 2600 MHz: https://www.ncc.gov.ng/media/7369/view

Engineering mapping:
| NCC range | LTE band | UE uplink transmit | UE downlink receive | Duplex |
|---|---|---:|---:|---|
| 700 MHz APT | B28 | 703–748 MHz | 758–803 MHz | FDD |
| 800 MHz digital dividend | B20 | 832–862 MHz | 791–821 MHz | FDD |
| 900 MHz | B8 | 880–915 MHz | 925–960 MHz | FDD |
| 1800 MHz | B3 | 1710–1785 MHz | 1805–1880 MHz | FDD |
| 2600 MHz FDD | B7 | 2500–2570 MHz | 2620–2690 MHz | FDD |
| 2600 MHz TDD | B38 | 2570–2620 MHz | 2570–2620 MHz | TDD |

Band numbers and exact operating ranges are defined by ETSI/3GPP TS 36.101 Release 17, Table 5.5-1: https://etsi.org/deliver/etsi_ts/136100_136199/136101/17.18.00_60/ts_136101v171800p.pdf. NCC sheets are allocation evidence, not proof that a specific Kano cell site is transmitting LTE on each band. Use the serving cell's reported EARFCN/band and repeat per operator SIM.

MTN's 2025 audited statements record a three-year lease from T2 Mobile of 5 MHz FDD in 900 MHz and 15 MHz FDD in 1800 MHz, effective 1 October 2025, plus a national roaming agreement:
https://doclib.ngxgroup.com/Financial_NewsDocs/MTN_Nigeria_-_2025_AFS.pdf

Therefore, old static operator-to-band lists are unreliable. Record actual observed serving bands and operator identity during testing. For T2 SIM tests, record both the home PLMN and the serving PLMN/roaming state because the MTN–T2 national roaming agreement can make the serving radio network differ from the SIM's home operator.

### RF front-end risk

Xinpletek's public roadmap lists XP5733-41 as a 3×3 mm cellular PA for “4G + B71”, but does not publish the complete RF band table, register map, matching-network design, calibration instructions or N11 compatibility matrix:
https://www.xinpletek.com/product.html

B71 is not B28. The roadmap entry cannot certify Nigerian 700 MHz B28 support. A multi-band modem/baseband alone does not guarantee that the board RF front end and antennas support those bands.

Required: exact PA/FEM/LNA/switch/tuner markings; full manufacturer datasheet and supported-band matrix; N11 matching-network and antenna design; measured band reporting and stable data sessions on actual local bands. Preserve RF calibration.

## 6. Operator test sequence

For each SIM (MTN, Airtel, Glo, T2):
1. Record SIM detection and operator identity.
2. Record RAT, serving band/EARFCN, cell ID if exposed, RSRP, RSRQ, RSSI and SINR.
3. Verify LTE attach and data session.
4. Verify APN and PDP context.
5. Run repeatable download/upload/latency tests using the same server and time window.
6. Record disconnects, thermal/power state and sustained-session stability.
7. Repeat at another local location if practical.
8. Only after modem control is qualified, test USSD.

Do not force band locks or change RF mode on the production router until recovery is proven.

## 7. Official APN starting points

- MTN: web.gprs.mtnnigeria.net; official setup by texting SETTINGS to 3888. https://www.mtn.ng/personal/internet-settings/
- Airtel: Internet.ng.airtel.com, blank username/password; automatic setup by texting Internet to 232. https://webuat.airtel.com.ng/ng/personal/faq
- Glo: official self-care page lists APN as APN, username/password as Flat. Confirm current settings with the SIM/operator because these values are unusual. https://www.gloworld.com/ng/self-care/
- T2: T2mobile, blank username/password; settings by texting SETTINGS to 790. https://www.t2mobile.com.ng/data

Use editable operator profiles, not immutable firmware constants. Confirm current settings from the SIM/operator before testing.

## 8. USB modem control and USSD

Current USB evidence:
- VID/PID 1286:4E3D.
- MI_00 RNDIS.
- MI_02 COM5.
- MI_04 COM6.
- No serial port was opened. The actual AT port remains unknown.

A USB interface map from another ASR module cannot be transferred to this router. Identify the RF31 function through its own descriptors, driver names, OEM manual or vendor response.

ETSI/3GPP TS 27.007 Release 18 clause 7.15 defines +CUSD:
https://www.etsi.org/deliver/etsi_ts/127000_127099/127007/18.07.00_60/ts_127007v180700p.pdf

Software requirements:
- Support test/read/write forms and unsolicited +CUSD responses.
- Interpret status 0 complete, 1 reply required, 2 terminated, 3 other client, 4 unsupported and 5 network timeout.
- Handle DCS and GSM 7-bit/UCS2/8-bit encoding correctly.
- Support interactive reply and explicit cancellation.
- Use a configurable timeout suitable for carrier response times; do not assume 25–30 seconds is always sufficient.
- Serialize modem access and ensure one session owner.
- Do not expose arbitrary AT passthrough.
- Do not automatically retry.
- Do not log raw USSD codes/responses, IMSI, IMEI or credentials.
- Require explicit user confirmation before live requests that may incur charges or change services.

Mock-first remains the safe default. Real mode stays disabled until the exact AT interface and OEM-supported serial parameters are verified.

## 9. Software release gates

Before a release beyond source-preview:
- Pin transitive dependencies and generate a reproducible lockfile.
- Review third-party licenses and vulnerability advisories.
- Tie SBOM to the exact commit/build.
- Test USSD codec for GSM default alphabet, UCS2, malformed DCS, escaped quotes, long responses, statuses and timeouts.
- Add fake-serial tests for command ordering, URCs before/after OK, partial lines, disconnects and cancellation.
- Keep device-specific tests pending until hardware evidence exists.
- Keep OEM firmware, decompressed proprietary payloads, NVRAM, calibration, IMEI/IMSI and secrets out of public GitHub.

## 10. Exact OEM information request

Subject: RF31 / PBF3i_N11 engineering qualification — hardware BOM, RF profile, firmware verification and recovery documentation

We are qualifying a HiFiAir RF31 / HKM0127 router identified as PBF3i_N11 and PXA1803. The stock device is operational and must remain unmodified during this investigation.

Please provide or confirm:

1. Exact PCB revision and hardware BOM.
2. External QSPI flash manufacturer, part number, density, voltage, erase geometry and package.
3. Whether RAM is integrated in the ASR1803 package or separately populated.
4. Wi-Fi chipset, bus, firmware version and calibration storage method.
5. RF front-end BOM: PA/FEM/LNA/switch/tuner and supported LTE bands.
6. Confirmation that XP5733-41 RFAPI v5.53d / FEM v5.45 RC11 is approved for this exact N11 board revision and supported bands.
7. Full datasheet/register map and calibration requirements for the installed RF components.
8. Official firmware package format, signature verification algorithm/tool, trusted key/certificate ID, secure-boot and anti-rollback behavior.
9. Physical partition map and mapping from package load-table regions to flash addresses.
10. Whether complete raw flash readback is supported by the official RF31 service tool.
11. If readback is unsupported, the exact authorized recovery process and method for preserving/restoring unique RF calibration, NVRAM, Wi-Fi calibration/MAC, IMEI-related data and SIM-lock state.
12. Official USB interface map identifying RNDIS, AT, diagnostic and download interfaces, with driver and serial parameters.
13. Supported read-only commands for firmware version, band support, serving-cell information, APN state and USSD capability.
14. Spare-unit recovery procedure and confirmation of how the original build can be restored without recalibrating or replacing factory identity data.

We are not requesting private signing keys or a method to bypass security. We need official verification and recovery procedures for safe engineering qualification.

## 11. Closure checklist

### Desk research complete; evidence acquisition still open
- [x] ASR1803 family memory architecture researched.
- [x] Related ASR1803 full-readback risk researched and explicitly limited to another vendor's product.
- [x] U-Boot verified-boot/signature concepts researched as general context only.
- [x] NCC 700/800/900/1800/2600 assignment references collected.
- [x] T2-to-MTN 900/1800 spectrum lease and national roaming context recorded.
- [x] 3GPP USSD command contract identified.
- [x] Official APN starting points collected for MTN, Airtel, Glo and T2.
- [x] N10 RFAPI/FEM current-configuration compatibility reclassified from owner report.
- [ ] Exact PCB revision and chip markings photographed.
- [ ] Exact flash part/density/geometry established.
- [ ] RF/FEM/LNA/switch/antenna BOM and supported-band table established.
- [ ] RF31 OEM answers received.
- [ ] Signing/secure-boot/anti-rollback policy established.
- [ ] Physical partition map established.
- [ ] OEM-supported backup or recovery alternative established.
- [ ] Recovery rehearsed on a separate recoverable unit.
- [ ] Actual serving bands recorded for each SIM in Kano.
- [ ] AT interface identified and safe capability query completed.
- [ ] Live operator acceptance tests completed with user approval.
- [ ] Lockfile/license/security review and release evidence completed.

## 12. Source register

- ASR1803 product information: https://www.asrmicro.com/en/goods/proinfo/10.html
- ASR1803 Cat.4 platform overview: https://www.asrmicro.com/en/goods/proinfo/44.html
- Quectel ASR1803 readback/factory NV answer for EC200A-EU: https://forums.quectel.com/t/ec200a-eu-asr1803-how-to-perform-a-full-spi-nor-flash-backup-using-swdownloader-wtptp/63207
- U-Boot FIT signature verification: https://docs.u-boot-project.org/en/v2026.10/usage/fit/signature.html
- U-Boot verified boot: https://docs.u-boot-project.org/en/v2026.10/usage/fit/verified-boot.html
- Linux MTD overview: https://linuxlink.timesys.com/docs/wiki/engineering/HOWTO_Use_MTD
- NCC spectrum assignment index: https://www.ncc.gov.ng/industry/spectrum-administration/frequency-management-assignment
- NCC 700 MHz assignment: https://www.ncc.gov.ng/media/1074/view
- NCC 800 MHz assignment: https://www.ncc.gov.ng/media/1075/view
- NCC 900 MHz assignment: https://www.ncc.gov.ng/media/1076/view
- NCC 1800 MHz assignment: https://www.ncc.gov.ng/media/1077/view
- NCC 2600 MHz assignment: https://www.ncc.gov.ng/media/7369/view
- NCC 2025 Annual Mobile Subscriber/Network Performance Report: https://www.ncc.gov.ng/sites/default/files/2026-12/2025-Year-End-Performance-Report_2.pdf
- MTN Nigeria 2025 audited financial statements: https://doclib.ngxgroup.com/Financial_NewsDocs/MTN_Nigeria_-_2025_AFS.pdf
- Xinpletek PA roadmap: https://www.xinpletek.com/product.html
- ETSI TS 127 007 Release 18: https://www.etsi.org/deliver/etsi_ts/127000_127099/127007/18.07.00_60/ts_127007v180700p.pdf
- MTN APN: https://www.mtn.ng/personal/internet-settings/
- Airtel APN FAQ: https://webuat.airtel.com.ng/ng/personal/faq
- Glo APN: https://www.gloworld.com/ng/self-care/
- T2 APN: https://www.t2mobile.com.ng/data

Final decision: continue read-only qualification. No firmware write or root operation until all target-specific recovery gates pass.


## 13. Code review finding — USSD response timeout

The current FastAPI application sets HIFIAIR_USSD_TIMEOUT to 25 seconds by default (src/hifiair_control/app/main.py), overriding the controller class's 30-second default. A Quectel EC20 AT command manual describes a maximum +CUSD response time of 120 seconds, determined by the network. That is a related modem-family reference, not the RF31's confirmed timeout:
- https://docs.rs-online.com/e814/0900766b8147dbbd.pdf

Action: keep the timeout configurable, obtain the RF31 modem's own command manual, and test slow carrier responses. The UI/client/proxy timeout must be coordinated with the modem timeout. Do not automatically retry on timeout; report the session as uncertain until an explicit cancellation or terminal URC is observed.


## 14. Serial transport code review — unsolicited response handling

The current PySerialTransport resets the serial input buffer at the start of every command. This is acceptable only for a strictly synchronous request/response transport after stale input has been safely accounted for. It can discard late or network-initiated unsolicited result codes, including +CUSD indications, if they arrive between calls. The current controller is principally mobile-initiated; network-initiated USSD is not yet proven.

Before real serial mode:
- Replace blind input-buffer clearing with a persistent reader/URC dispatcher or a bounded stale-line drain that preserves recognized unsolicited results.
- Add tests for +CUSD arriving before the command's final OK, after OK, after a timeout, while idle, and during cancellation.
- Keep command/URC parsing serialized and never allow arbitrary AT input.
- Verify the modem's actual URC behavior with its RF31-specific manual before connecting the live port.

This is a software qualification issue only; no port was opened during this review.

### Model-level regulatory evidence — important qualification caveat

A government-issued Indonesian radio-equipment certificate was found for brand HKM, model HKM0127+, certificate 110089/DJID/2025, issued 9 May 2025. The certificate's listed operating frequencies are:
- LTE 800 label: UE transmit 824–849 MHz, receive 869–894 MHz.
- LTE 900: transmit 880–915 MHz, receive 925–960 MHz.
- LTE 1800: transmit 1710–1785 MHz, receive 1805–1880 MHz.
- LTE 2100: transmit 1920–1980 MHz, receive 2110–2170 MHz.
- LTE Band 40: 2300–2400 MHz TDD.
- WLAN 2.4 GHz: 2400–2483.5 MHz.

Primary certificate record:
https://sertifikasi.postel.go.id/sertifikat/104221

Important band mapping using ETSI/3GPP TS 36.101 Table 5.5-1:
- 824–849 / 869–894 MHz is LTE Band 5 (B5), despite the certificate's generic “LTE 800” label. It is not LTE B20.
- 880–915 / 925–960 MHz is B8.
- 1710–1785 / 1805–1880 MHz is B3.
- 1920–1980 / 2110–2170 MHz is B1.
- 2300–2400 MHz TDD is B40.

ETSI reference:
https://etsi.org/deliver/etsi_ts/136100_136199/136101/17.18.00_60/ts_136101v171800p.pdf

This certificate is a significant model-level lead because the commercial model HKM0127+ matches the router's HKM0127 family, but it does not explicitly identify the PBF3i_N11 PCB revision or serial range. We therefore do not yet treat the list as a definitive RF capability statement for this exact board. Obtain the underlying accredited radio test report and OEM confirmation that the certified model variant is the same hardware revision as this PBF3i_N11.

### Consequence for the Nigerian operator plan

NCC's current assignment sheets show the common Nigerian MNO spectrum families in 700/B28, 800/B20, 900/B8, 1800/B3 and 2600/B7/B38. The HKM0127+ certificate list overlaps clearly with B8 and B3, and also lists B1 and B40. It does not list B20, B28, B7 or B38. This is not proof that the router lacks those bands, but it is a serious verification gap. In particular, do not mistake certificate “LTE 800” (B5) for the NCC 800 MHz allocation (B20).

The immediate qualification priority should be:
1. Confirm B3 and B8 support on the exact PBF3i_N11, because these are the strongest overlap between the certificate and common MNO allocations.
2. Ask the OEM whether B20, B28, B7 and B38 are also supported on this exact board, and request the accredited RF test report / band matrix.
3. Check B1 and B40 only where the local operator actually deploys them; do not assume they are the primary MTN/Airtel/Glo/T2 LTE layers.
4. During live tests, record serving EARFCN and band for each SIM. A SIM registering on B3/B8 is evidence of compatibility on that band only, not on every Nigerian band.
5. Do not change band locks or RF configuration on the production router to force a test before a recovery route exists.

This new certificate evidence narrows the likely all-operator strategy: reliable B3/B8 operation may be sufficient for baseline LTE attachment across operators where those layers are active, while additional low-band/high-capacity coverage depends on whether the N11 hardware truly supports the missing NCC bands.


## 15. NCC 2.1 GHz assignment — B1 is another candidate

The NCC 2.1 GHz assignment sheet lists FDD frequency blocks spanning the LTE B1 pair (UE uplink 1920–1980 MHz, downlink 2110–2170 MHz) and names MTN, Globacom, 9mobile/T2 and Airtel among the operators, alongside other assignments:
https://www.ncc.gov.ng/media/1068/view

The HKM0127+ certificate also lists exactly the B1 pair. This is a stronger model-level overlap than the lower/upper band assumptions alone. However, spectrum assignment does not prove LTE deployment; 2100 MHz may be used for UMTS/3G in a given location. Record the actual RAT and EARFCN when testing each SIM.

Updated baseline band priority for the four target operators:
- B3 (1800 MHz) and B8 (900 MHz): first priority, because NCC lists all four target operators and the HKM0127+ certificate includes these ranges.
- B1 (2100 MHz): second priority; both NCC assignments and certificate align, but confirm LTE rather than 3G on the local site.
- B40 (2300 MHz): certificate lists it, but NCC's 2.3 GHz sheet primarily lists other broadband providers rather than the four MNOs; test only where a local cell is actually available.
- B5 (824–849/869–894): appears in the HKM0127+ certificate but is not the same as NCC's 800 MHz B20 allocation.
- B20/B28/B7/B38: still not shown on the certificate; OEM confirmation is needed before claiming support.


## 16. Official HKM product specification — band matrix confirmed at model level

HKM's official product page for model HKM0127+ lists:
- LTE Cat.4, maximum rated peak 150 Mbps downlink / 50 Mbps uplink.
- FDD LTE bands 1, 3, 5 and 8.
- TDD LTE band 40.
- CPU ASR1803.
- Wi-Fi 6 2.4 GHz 802.11 b/g/n/ax.
- https://hkm.co.id/product/detail/28

This is the strongest public band evidence found because it is the manufacturer's own product page and its model/SoC align with the recovered RF31/HKM0127/PXA1803 package metadata. It remains model-level evidence rather than a serial-number/PCB-revision-specific BOM. The Indonesian government certificate 110089/DJID/2025 independently lists the corresponding frequencies:
https://sertifikasi.postel.go.id/sertifikat/104221

### Engineering consequence

The supported band matrix for the HKM0127+ product should be treated as FDD B1/B3/B5/B8 and TDD B40 unless the OEM supplies a revision-specific addendum. Do not assume B20, B28, B7 or B38. The certificate's generic “LTE 800” label is 824–849 MHz UL / 869–894 MHz DL, which maps to B5, not B20.

For the user's four target MNOs:
- B3 and B8 are the first baseline bands to validate.
- B1 is a second candidate; confirm the local site is using LTE, not UMTS.
- B5 is not the same as the NCC 800 MHz B20 allocation.
- B40 is a supported device band, but the NCC 2.3 GHz assignment sheet lists other broadband providers in the local region rather than the four target MNOs.
- B20/B28/B7/B38 are outside the manufacturer's published HKM0127+ band list and must not be promised.

The official HKM page makes baseline all-operator operation technically plausible because NCC's 900 MHz, 1800 MHz and 2.1 GHz allocation sheets list MTN, Airtel, Glo and 9mobile/T2. This does not prove a local LTE deployment on each band. The next test must capture RAT + EARFCN + serving PLMN for every SIM at the actual location.

The project should no longer spend effort trying to add B20/B28/B7/B38 in software unless the OEM proves that the specific N11 RF hardware actually supports them. A firmware band mask cannot create missing PA/FEM, filter, duplexer or antenna coverage.


## 17. Official OEM / service contacts

The HKM official website identifies PT Harapan Karunia Makmur as the company behind the HKM0127+ product:
- Product page: https://hkm.co.id/product/detail/28
- Official contact page: https://hkm.co.id/contact
- Head office: +62 21 5031 6060
- Service center: +62 21 6258 688
- The official contact page also provides a web contact form.

Indosat HiFi customer support is a secondary channel for the bundled product:
- Phone: +62 21 3000 1515
- Email: contact@hifi.co.id
- WhatsApp: +62 815 9000 1515
- https://ioh-hifi.com/privacy-policy/

Recommended order: contact HKM first for the hardware test report, exact PCB revision and RF band matrix; contact Indosat HiFi second for the model-specific service/recovery route and whether the bundle has a regional firmware/hardware variant. Ask for documents, not a firmware update or remote reset. Do not provide IMEI, SIM identifiers or passwords in public messages.
