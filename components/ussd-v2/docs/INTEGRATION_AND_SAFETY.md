# Integration and safety notes

The v2 controller is integrated behind the FastAPI API boundary in mock-first mode. The API enforces Host validation, same-origin Origin checks, required Content-Length, a 2 KiB request cap, rate limits, browser-session ownership and privacy-preserving audit logging.

Do not expose arbitrary AT commands. Only the controller's bounded USSD operations are in scope. Do not automatically retry a USSD request: duplicate requests can create unintended carrier-side actions or charges.

Keep mock transport as the default. Serial mode additionally requires a bearer token and an explicitly configured, independently verified AT device path. The current COM5 and COM6 interfaces have not been identified as AT ports and must not be opened or guessed. Do not disrupt the router's existing data connection.

Live hardware testing requires a separate test plan, explicit owner confirmation for each carrier-side USSD operation, a complete verified stock backup and a tested recovery path.
