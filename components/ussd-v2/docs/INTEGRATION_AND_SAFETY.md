# Integration and safety notes

The v2 controller must remain isolated behind an authenticated API layer. The API must enforce request size limits, strict Origin/CSRF policy, rate limits, session ownership and audit logging before any real transport is enabled.

Do not expose arbitrary AT commands. Only the controller's bounded USSD operations are in scope. Do not automatically retry a USSD request: duplicate requests can create unintended carrier-side actions or charges.

Keep mock transport as the default. A serial device path must be discovered and verified read-only; never guess tty devices or disrupt the router's existing data connection. Hardware tests require a separate test plan and a verified recovery path.
