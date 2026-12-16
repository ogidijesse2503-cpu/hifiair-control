# USSD v2 build status

Status: standalone prototype; not integrated into the main FastAPI application.

- Controller, codec and transport abstractions recovered.
- Seven unit tests passed during preparation.
- Fake transport supports deterministic tests without hardware.
- Optional pySerial transport requires an explicitly verified device path.
- No automatic retries are performed.
- Hardware compatibility and modem DCS behavior remain unverified.

Next: integrate behind an authenticated API boundary, add API lifecycle tests, and qualify on a verified interface only after hardware discovery gates pass.
