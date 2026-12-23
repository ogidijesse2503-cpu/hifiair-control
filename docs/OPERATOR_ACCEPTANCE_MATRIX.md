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
