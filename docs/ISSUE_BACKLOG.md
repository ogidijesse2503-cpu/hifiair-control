# Initial collaborator issue backlog

All hardware tasks are read-only until a verified backup and recovery path exist.

1. **Document the v0.1 dashboard and local mock-mode setup** — verify setup on a clean Python 3.10–3.12 environment without connecting to a real router.
2. **Integrate USSD v2 controller behind the v0.1 FastAPI API** — preserve one-session semantics, no automatic retries, strict input validation and mock-first tests.
3. **Harden the prototype API request boundary** — assess missing-Origin handling, CSRF strategy, rate limits, session ownership, error leakage and audit logging; propose tests before changing behavior.
4. **Identify the internal modem-control path using read-only evidence** — do not send AT commands to guessed interfaces or interfere with the external AT interface.
5. **Identify Wi-Fi chipset, bus and calibration dependencies** — collect board-specific evidence; do not infer from product marketing or related models.
6. **Establish RAM/flash components and read-only partition evidence** — no writes, erase, reset or flash operations.
7. **Design a proper Buildroot br2-external tree for PBF3i_N11** — scaffold only after upstream Buildroot structure and source license obligations are reviewed.
8. **Add dependency lockfile and SBOM** — pin direct/transitive dependencies and record license metadata.
9. **Add FastAPI authentication and USSD API integration tests** — cover mock mode, configured serial mode, invalid inputs and timeout behavior without hardware.
10. **Create a board evidence matrix and confidence rubric** — separate measured observations, vendor statements and unverified hypotheses.

Do not ask contributors to upload OEM firmware, full flash dumps, bootloader blobs, calibration/NVRAM, IMEI/SIM identifiers or credentials.
