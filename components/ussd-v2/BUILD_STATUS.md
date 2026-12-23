# USSD v2 build status

Status: integrated into the main FastAPI application in mock-first mode; physical modem compatibility remains unverified.

- Controller, codec and transport abstractions are integrated behind bounded FastAPI endpoints.
- Mock transport supports a deterministic interactive menu and never contacts a carrier or router.
- API boundary enforces Host/Origin validation, required Content-Length, a 2 KiB request cap, per-client rate limiting and browser-session ownership.
- Serial mode requires explicit configuration, a bearer token of at least 24 characters and an independently verified device path.
- Standalone USSD v2 unit tests and API lifecycle/security tests run in CI on Python 3.10, 3.11 and 3.12.
- No automatic retries or arbitrary AT command passthrough.
- Hardware compatibility and modem DCS behavior remain unverified.

Next: identify the target-specific modem interface through read-only evidence and qualify it only after a complete stock backup and recovery plan exist. Do not set serial mode to COM5 or COM6 by assumption.
