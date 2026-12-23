# KOGIDI RANGER RF31 — seven-phase engineering report

Date: 2026-12-23  
Repository: ogidijesse2503-cpu/hifiair-control  
Implementation branch: qualification/phase-1-7  
Base commit: 9f201f82a646da49b5bc875ba3c9331576bfc737

## Phase status

| Phase | Scope | Status |
|---|---|---|
| 1 | Repository audit, baseline, CI and source quality | Baseline audited; security and CI changes implemented on the qualification branch; final CI pending |
| 2 | Read-only hardware identification | Router HTTP/IP/port evidence refreshed; PCB, RAM/flash, Wi-Fi and modem details still incomplete |
| 3 | Stock firmware recovery and offline analysis | Blocked: only historical metadata/hash is available; actual binary and full backup are not available |
| 4 | Safe root method and recovery | Blocked: boot chain, signing, partitions, calibration preservation and recovery are unknown; no flashable image |
| 5 | Management software and USSD integration | USSD v2 integration, request boundary and mock-first API tests implemented on this branch; real serial path remains disabled pending verification |
| 6 | MTN/Airtel/Glo/T2 compatibility | Acceptance matrix defined; all live operator tests pending because modem access and recovery are not qualified |
| 7 | Engineering release and acceptance | Source-preview release preparation only; no firmware image, device installation or hardware acceptance |

## Phase 1 findings

- Latest baseline commit: 9f201f82a646da49b5bc875ba3c9331576bfc737.
- Latest baseline CI run: GitHub Actions run 49804792968, passed on Python 3.10, 3.11 and 3.12.
- Earlier initial runs failed, then later reruns passed.
- Only main existed at audit time and it was not protected. This work is isolated on qualification/phase-1-7; main is unchanged by this branch.
- Repository has no release tags/artifacts and no open-source license grant. The license decision remains with the project owner.
- Requirements are ranges, not a complete lockfile. CI is configured to generate CycloneDX environment SBOM artifacts; lockfile and license review remain open.

## Phase 2 findings

The PLM host was read-only checked while the router was connected: 192.168.1.100/24 with gateway 192.168.1.1; router HTTP GET returned 200, 7,869 bytes and title LTE Wireless Router. Port 80 was reachable; tested 443, 22, 23, 5555, 8080 and 8443 were not. See the PBF3i_N11 evidence matrix.

Previous COM5/COM6 observations are historical and are not proof of an AT interface. No AT command, backup export, firmware upload, setting change, reset or reboot was performed.

## Phase 3–4 no-go rationale

The actual stock sample was not located. A filename, size and SHA-256 in historical notes are not a substitute for the bytes or an independently verified full backup. No partition map, bootloader/signature policy or recovery method has been proven. Producing a root image now would risk permanent loss of cellular calibration, IMEI, SIM unlock or device recovery.

## Phase 5 security and software changes

- Standalone USSD v2 controller is integrated into the FastAPI API.
- Mock transport is the default and explicitly returns simulated responses only.
- Real serial mode requires explicit environment configuration and a bearer token of at least 24 characters.
- API writes require a same-origin Origin header, allowed Host, bounded request body and per-client rate limit.
- Browser session cookie is HttpOnly/SameSite Strict; an active USSD session is owned by its originating browser session.
- USSD replies are validated by the controller; arbitrary AT passthrough and automatic retries are not provided.
- Audit logs record operation outcomes only; they do not log USSD codes, responses, tokens, IMSI or IMEI.

## Phase 6–7 qualification limits

The operator matrix is deliberately pending rather than inventing success. No live USSD code was sent. The source preview is not router firmware and cannot be installed or flashed as one.

## Release acceptance criteria still outstanding

1. Confirm project source provenance and select license/contributor terms.
2. Generate and review a complete pinned dependency lockfile and SBOM.
3. Obtain and independently verify the exact stock firmware and full device backup.
4. Identify flash geometry, partition map, bootloader, signing policy and recovery.
5. Identify Wi-Fi chipset, bus, driver, firmware and calibration.
6. Identify the modem-control path without interrupting data service.
7. Complete all ten board porting gates and rehearse recovery on a separate unit.
8. Complete operator tests for MTN, Airtel, Glo and T2.
9. Build and inspect a reproducible board-specific image only after all previous gates pass.

**Current release decision: engineering source preview only; not flashable; no root claim.**
