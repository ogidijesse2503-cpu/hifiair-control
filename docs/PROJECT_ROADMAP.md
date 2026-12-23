# KOGIDI RANGER RF31 project roadmap

## Track A — repository and source quality
- [x] Recover the v0.1 source prototype, USSD v2 component and hardware research scaffold.
- [x] Exclude caches and vendor/device firmware binaries from public staging.
- [x] Add project, contribution, security and hardware safety documentation.
- [x] Audit current branch, baseline commit and Actions results; retain main as the unchanged baseline.
- [x] Integrate USSD v2 behind the FastAPI request boundary; add mock-first API tests.
- [x] Add Origin/Host validation, request-size cap, rate limiting, browser-session ownership and privacy-preserving audit events.
- [x] Add Python 3.10–3.12 CI test matrix and CycloneDX environment SBOM artifact generation.
- [ ] Resolve project source provenance, license and contributor terms with the owner.
- [ ] Generate, pin, review and commit a complete dependency lockfile; review SBOM licenses and vulnerabilities.
- [ ] Configure branch protection / required checks (not available through the current integration permission).

## Track B — hardware qualification
- [x] Refresh read-only router IP, HTTP and TCP-port evidence.
- [x] Create a fact/hypothesis/unknown evidence matrix.
- [ ] Confirm exact PCB revision and component population.
- [ ] Identify RAM and flash part numbers and geometry using read-only evidence.
- [ ] Obtain and independently verify a complete stock backup.
- [ ] Establish boot chain, partition map, image format, signature policy and recovery mode.
- [ ] Identify Wi-Fi chipset, bus, driver, firmware and calibration handling.
- [ ] Map the internal modem-control channel without interrupting the current data connection.
- [x] Re-enumerate USB composite-device interfaces and record COM5/COM6 descriptors without sending commands; function mapping remains unknown.

## Track C — software integration
- [x] Integrate USSD v2 controller into FastAPI with a mock-first transport.
- [x] Add same-origin Origin policy, host allowlist, body-size limit, rate limiting, session ownership and audit events.
- [x] Add API authentication for serial mode and interactive USSD lifecycle tests.
- [ ] Verify the physical modem interface before enabling serial mode.
- [x] Add local APN reference profiles with validation; profiles never apply settings to the router.
- [x] Add manual operator diagnostic capture and CSV export for home/serving PLMN, RAT, EARFCN, band, signal and outcome evidence.
- [x] Increase USSD response timeout to a configurable 120-second default and preserve asynchronous +CUSD indications in the serial transport.
- [ ] Implement real network/Wi-Fi telemetry only after interfaces are verified.
- [ ] Implement supported APN/band controls only after read/write semantics and rollback are established.
- [ ] Build a real Buildroot br2-external tree and board support package after board evidence is complete.

## Track D — operator and production qualification
- [x] Define separate acceptance tests for MTN, Airtel, Glo and T2.
- [ ] Run SIM registration, LTE attach, APN, stability, telemetry and USSD tests for each operator.
- [ ] Reproducible offline board build and complete SBOM.
- [ ] Structural inspection of generated image and signing requirements.
- [ ] Recovery rehearsal on a separate recoverable test unit.
- [ ] Staged installation, LTE/SIM/Wi-Fi/LAN regression tests and rollback.

**No-go:** no device image may be built for use or flashed while hardware gates, a verified stock backup or recovery remain blocked.
