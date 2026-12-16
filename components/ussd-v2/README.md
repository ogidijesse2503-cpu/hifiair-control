# USSD v2 component

A separately tested USSD controller and transport abstraction for engineering integration. It is not yet integrated into the main FastAPI application and has not been validated against the router's internal modem interface.

## Design constraints

- One active USSD session per controller.
- Strict USSD-code and menu-reply validation.
- No arbitrary AT command passthrough.
- Serialized transport access.
- Bounded request timeouts and no automatic retries.
- Conservative decoding: only known DCS encodings are decoded; ambiguous payloads remain unchanged.
- Serial transport opens only when explicitly configured with a verified device path.

## Tests

```sh
PYTHONPATH=components/ussd-v2/src python -m unittest discover -s components/ussd-v2/tests -v
```

The recovered test suite contains seven tests. This component is a prototype and should be exercised against a fake transport until the actual modem-control path is verified.
