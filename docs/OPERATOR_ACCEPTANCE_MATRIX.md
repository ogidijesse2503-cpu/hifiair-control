# Nigerian operator acceptance matrix

Target operators: MTN, Airtel, Glo and T2 (formerly 9mobile). This is a test specification, not a claim that any operator has passed.

| Test | MTN | Airtel | Glo | T2 |
|---|---|---|---|---|
| SIM recognized without unlock loss | Pending | Pending | Pending | Pending |
| Network registration | Pending | Pending | Pending | Pending |
| LTE attach and data session | Pending | Pending | Pending | Pending |
| Correct APN / PDP context | Pending | Pending | Pending | Pending |
| Download / upload stability | Pending | Pending | Pending | Pending |
| Signal metrics (RSRP / RSRQ / RSSI / SINR) | Pending | Pending | Pending | Pending |
| Supported LTE band reporting | Pending | Pending | Pending | Pending |
| USSD one-shot request | Pending | Pending | Pending | Pending |
| Interactive USSD reply / cancel | Pending | Pending | Pending | Pending |
| Wi-Fi client and LAN stability | Pending | Pending | Pending | Pending |
| Reboot persistence and rollback | Blocked | Blocked | Blocked | Blocked |

## Controlled test protocol

- Use the owner's active SIMs and existing plan; do not purchase bundles solely for qualification.
- Record operator, SIM state, APN, RAT, band, signal metrics, timestamp, request/response status and duration. Do not publish IMSI, ICCID, MSISDN or IMEI.
- Do not change APN, band or radio mode on the production router until a verified backup and rollback exist.
- USSD requests can trigger carrier-side actions or charges. Obtain explicit confirmation for each live code and never auto-retry.
- Test all four operators independently; success on one network does not imply success on another.
- Run the full matrix only after the modem control path and a safe recovery plan are verified.


## Band coverage evidence — must be qualified per SIM and location

A government radio certificate for the commercial model HKM0127+ lists 824–849/869–894 MHz (LTE B5), 880–915/925–960 MHz (B8), 1710–1785/1805–1880 MHz (B3), 1920–1980/2110–2170 MHz (B1), and LTE B40 at 2300–2400 MHz TDD. It does not explicitly list B20, B28, B7 or B38. The certificate does not identify the exact PBF3i_N11 PCB revision, so these are model-level evidence pending OEM confirmation:
https://sertifikasi.postel.go.id/sertifikat/104221

NCC assignments include 700/B28, 800/B20, 900/B8, 1800/B3 and 2600/B7/B38:
https://www.ncc.gov.ng/industry/spectrum-administration/frequency-management-assignment

For each SIM, record the actual serving EARFCN and LTE band. Prioritize B3/B8 first; treat B20/B28/B7/B38 as unverified until OEM documentation or actual modem reporting establishes support. Do not infer B20 from the certificate's “LTE 800” label: its listed frequencies are B5, not B20. Also record home PLMN, serving PLMN and roaming state, especially for T2 because of the MTN national-roaming agreement.


## Additional NCC 2.1 GHz/B1 qualification

NCC's 2.1 GHz assignment sheet includes the four target operators (MTN, Glo, 9mobile/T2 and Airtel) across the 1920–1980 MHz uplink / 2110–2170 MHz downlink allocation, which maps to LTE B1 under 3GPP TS 36.101:
https://www.ncc.gov.ng/media/1068/view

The HKM0127+ certificate also lists B1. Include B1 in the operator matrix, but confirm the actual serving RAT and EARFCN because the allocation itself does not establish that a particular local site uses LTE rather than UMTS/3G.


## Official HKM0127+ supported band specification

HKM's official product page lists the HKM0127+ as ASR1803-based LTE Cat.4 with FDD bands 1/3/5/8 and TDD band 40:
https://hkm.co.id/product/detail/28

Test priority:
1. B3 and B8 for each target SIM (MTN, Airtel, Glo, T2).
2. B1 where the serving network is LTE rather than UMTS.
3. B40 only where the local serving network uses it.
4. Do not mark B20/B28/B7/B38 as supported; they are not in the official HKM0127+ published list.

The government HKM0127+ certificate independently lists the frequency ranges for B5/B8/B3/B1/B40:
https://sertifikasi.postel.go.id/sertifikat/104221

For every test record the SIM's home PLMN, serving PLMN, RAT, EARFCN/band, RSRP, RSRQ, RSSI, SINR, APN and data-session outcome. A B3 pass does not prove B8/B1/B40.
