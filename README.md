# HiFiAir Control

Experimental custom firmware engineering and router management platform for the Indosat HiFiAir HKM0127+ / PBF3i_N11.

> **Engineering preview only. This repository does not contain flashable firmware. Do not flash these materials to a router.**

## Project status

The recovered v0.1 management prototype and a separate USSD v2 component are available for engineering review. Hardware qualification is incomplete. The USSD v2 component is not yet integrated into the main FastAPI application.

- Device family: Indosat HiFiAir HKM0127+
- Board identifier: PBF3i_N11
- Firmware family observed: PBF3i_RF31_HKM0127_V002
- Cellular platform identification: ASR1803 / PXA1803 family (high confidence; exact silicon stepping/package not verified)
- Modem identity observed: ASR / Nezha_MIFI, revision 1.057.072
- Network capability observed: LTE Cat.4; this is not a 5G platform

## Safety and scope

This project prioritizes read-only hardware discovery, a mock modem for development, and carefully constrained control interfaces. It does not authorize arbitrary modem commands, factory resets, bootloader changes, IMEI changes, calibration/NVRAM writes, or unverified flashing.

Preserve the router's existing SIM-unlock state, IMEI, calibration data, NVRAM, bootloader, and recovery path. Never publish stock firmware dumps, proprietary OEM binaries, credentials, or personal device identifiers.

## Repository layout

- `src/hifiair_control/` — recovered FastAPI dashboard and modem adapter prototype.
- `components/ussd-v2/` — separately tested USSD controller and transport abstraction; integration remains open.
- `hardware/qualification/` — hardware evidence, discovery plan, dependency audit, and porting gates.
- `tools/` — read-only Windows probe and package verification utilities.
- `docs/` — roadmap, release status, and collaborator issue backlog.
- `firmware/buildroot-placeholder/` — placeholder only; not a complete Buildroot `br2-external` tree.

## Validation performed

- Main v0.1 unit tests: 6 passed.
- USSD v2 unit tests: 7 passed.
- Package verifier: passed; reports `flashable: false`.
- Credential-pattern scan: no private-key, AWS-key, GitHub-token, bearer-token literal, or credential-assignment matches found in the staged source.
- Python cache files and binary firmware/vendor images were excluded from the public staging set.

These checks are a baseline, not a security certification or hardware qualification.

## Known gaps

- No verified full stock backup, flash geometry, partition map, bootloader recovery procedure, or board-specific kernel/device tree.
- Wi-Fi chipset, driver, and calibration dependencies remain to be identified.
- Internal modem-control path remains unverified.
- Main API requires stronger Origin/CSRF enforcement, rate limiting, session hardening, and audit logging before exposure beyond a trusted development environment.
- USSD v2 remains a separate component pending API integration and end-to-end tests.
- Dependency lockfile, complete SBOM, and license/provenance review are outstanding.

## Getting started

Use Python 3.10+ in an isolated environment. Install dependencies from `requirements.txt`, then run the main tests:

```bash
PYTHONPATH=src/hifiair_control python -m unittest discover -s tests/v0_1 -v
PYTHONPATH=components/ussd-v2/src python -m unittest discover -s components/ussd-v2/tests -v
```

Consult `docs/RELEASE_STATUS.md`, `hardware/qualification/README.md`, and `LICENSE-STATUS.md` before attempting any hardware work or contributing code.

## Contributing

Read `CONTRIBUTING.md` and `SECURITY.md`. Hardware findings should include reproducible, read-only evidence and clearly state confidence and unknowns. Do not submit proprietary firmware or secrets.

## License

No open-source license has been granted yet. See `LICENSE-STATUS.md`. Until provenance and license decisions are finalized, public visibility does not grant permission to redistribute or create derivative works.
