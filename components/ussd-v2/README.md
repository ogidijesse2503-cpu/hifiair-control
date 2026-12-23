# USSD v2 component

The USSD v2 controller and transport abstraction are integrated into the main FastAPI application through a mock-first API boundary. The component remains independently tested and has not been validated against the router's internal modem interface.

## Design constraints

- One active USSD session per controller.
- Strict USSD-code and menu-reply validation.
- No arbitrary AT command passthrough.
- Serialized transport access.
- Bounded request timeouts and no automatic retries.
- Conservative decoding: only known DCS encodings are decoded; ambiguous payloads remain unchanged.
- Serial transport opens only when explicitly configured with a verified device path.
- Mock mode remains the default and never opens a port or contacts a carrier.

## Tests

    PYTHONPATH=components/ussd-v2/src python -m unittest discover -s components/ussd-v2/tests -v

The recovered standalone suite contains seven tests. The main FastAPI API suite additionally exercises mock-mode lifecycle, same-origin protection, session ownership, request limits and rate limiting. This component must remain in mock mode until the actual modem-control path and recovery conditions are verified.
