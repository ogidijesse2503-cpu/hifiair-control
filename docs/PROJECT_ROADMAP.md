# Project roadmap

## Track A — repository and source quality
- [x] Recover v0.1, USSD v2 and hardware research archives.
- [x] Exclude compiled caches and firmware/device binaries from publication staging.
- [x] Add project, contribution, security and hardware safety documentation.
- [ ] Resolve project license and contributor terms.
- [ ] Generate dependency lockfile and SBOM.
- [ ] Establish required CI checks and protected main branch.

## Track B — hardware qualification
- [ ] Confirm exact PCB revision and component population.
- [ ] Identify RAM and flash part numbers and geometry using read-only evidence.
- [ ] Obtain and independently verify a complete stock backup.
- [ ] Establish boot chain, partition map, image format and recovery mode.
- [ ] Identify Wi-Fi chipset, bus, driver, firmware and calibration handling.
- [ ] Map internal modem-control channel and verify AT+CUSD support.

## Track C — software integration
- [ ] Integrate USSD v2 controller into the FastAPI API with a verified modem adapter.
- [ ] Add CSRF protection, robust Origin policy, rate limits, session ownership and audit events.
- [ ] Add integration tests for API authentication and USSD session lifecycle.
- [ ] Implement real network/Wi-Fi telemetry only after hardware interfaces are verified.
- [ ] Build a real Buildroot br2-external tree and board support package.

## Track D — production qualification
- [ ] Reproducible offline build and SBOM.
- [ ] Structural inspection of generated image and signing requirements.
- [ ] Recovery rehearsal on a separate recoverable test unit.
- [ ] Staged installation, LTE/SIM/Wi-Fi/LAN regression tests and rollback.

**No-go:** Do not create or flash a device image while hardware gates, verified backup or recovery remain blocked.
