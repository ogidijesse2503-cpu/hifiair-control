# HiFiAir Control

KOGIDI RANGER RF31 engineering project for the HiFiAir / ZTE RF31 family marketed as Indosat HiFiAir HKM0127+ / PBF3i_N11.

> **Engineering source preview only. This repository does not contain flashable firmware. Do not flash these materials to a router.**

## Current project status

- Target board: PBF3i_N11.
- Firmware family observed: PBF3i_RF31_HKM0127_V002 (exact version lineage still requires confirmation).
- Platform family: ASR1803 / PXA1803; exact silicon stepping/package unverified.
- Modem identity recorded in engineering context: ASR / Nezha_MIFI, revision 1.057.072.
- Current capability evidence: LTE Cat.4, not 5G.
- Main application: FastAPI dashboard with mock-first integrated USSD v2 controller.
- Hardware integration: not qualified; serial mode must remain disabled until a verified modem-control path is established.
- Firmware status: no verified stock backup, partition map, bootloader recovery or reproducible board image.

## Safety and scope

The project prioritizes read-only hardware discovery, deterministic mock testing and tightly constrained controls. It does not provide arbitrary modem commands, factory resets, bootloader changes, IMEI changes, calibration/NVRAM writes or unverified flashing.

Preserve the existing SIM-unlock state, IMEI, calibration data, NVRAM, bootloader and recovery path. Never publish stock firmware dumps, OEM binaries, credentials, tokens or personal device identifiers.

## Software setup

Use Python 3.10+ in an isolated environment:

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    PYTHONPATH=src/hifiair_control:components/ussd-v2/src python -m unittest discover -s tests/v0_1 -v
    PYTHONPATH=components/ussd-v2/src python -m unittest discover -s components/ussd-v2/tests -v

Start the dashboard in safe mock mode:

    PYTHONPATH=src/hifiair_control:components/ussd-v2/src uvicorn app.main:app --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/. Mock mode demonstrates an interactive USSD flow but never contacts a carrier or router. The API accepts write requests only from an allowed same-origin browser session.

### Network exposure

The default Host allowlist is localhost,127.0.0.1,::1. For a trusted LAN deployment, set HIFIAIR_ALLOWED_HOSTS to the exact hostnames/IPs and HIFIAIR_ALLOWED_ORIGINS to exact origins, including scheme and port. Do not expose the prototype to the public internet or cellular WAN. Use HTTPS and a separately reviewed reverse-proxy configuration for any non-loopback deployment.

### Real serial mode — disabled until qualified

Real mode requires all of the following to be explicitly configured:
- HIFIAIR_MODE=serial
- HIFIAIR_API_TOKEN with at least 24 characters
- HIFIAIR_SERIAL_DEVICE set to a verified AT-capable interface
- HIFIAIR_ALLOWED_HOSTS and HIFIAIR_ALLOWED_ORIGINS set for the exact deployment

**Do not set serial mode to COM5, COM6 or any guessed device.** The router's internal modem path has not been proven. No AT command should be sent to the current live router during discovery.

## Hardware evidence and roadmap

- hardware/qualification/board/pbf3i_n11/EVIDENCE_MATRIX.md separates direct observations, historical records and unknowns.
- hardware/qualification/STOCK_FIRMWARE_RECOVERY.md records stock-image metadata and the current recovery blocker.
- docs/OPERATOR_ACCEPTANCE_MATRIX.md defines independent acceptance tests for MTN, Airtel, Glo and T2.
- docs/ENGINEERING_PHASE_REPORT.md records the seven-phase status and release decision.
- docs/PROJECT_ROADMAP.md tracks remaining gates.
- LICENSE-STATUS.md records that no open-source license has been granted.

## Validation

GitHub Actions tests Python 3.10, 3.11 and 3.12, runs both unit-test suites, compiles source and generates CycloneDX environment SBOM artifacts. CI passing is software evidence only, not hardware qualification.

## Release decision

This is a source and engineering preview, not a flashable release. No root claim, custom image or device installation is authorized until the ten PBF3i_N11 porting gates are independently evidenced and recovery is rehearsed on a separate recoverable unit.


## APN and operator qualification workspace

The Network page includes a local APN profile library and a manual operator evidence log. APN profiles are user-entered reference data only and are never pushed to the router. No carrier APN defaults are assumed. The diagnostic log records home and serving PLMN separately (important when roaming), RAT, EARFCN, band, RSRP/RSRQ/SINR, APN and data/USSD outcomes; it can be exported as CSV. The log is application-memory only and is cleared when the server process restarts.

USSD uses a configurable `HIFIAIR_USSD_TIMEOUT` (default 120 seconds; allowed range 1–180). The serial transport uses a background reader and does not flush the input buffer, preserving unsolicited `+CUSD` notifications. This does not qualify the RF31's COM interfaces: serial mode must remain disabled until the exact port and recovery path are verified.
