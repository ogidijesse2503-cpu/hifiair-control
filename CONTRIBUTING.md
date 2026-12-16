# Contributing to HiFiAir Control

Thank you for helping qualify and improve this experimental router project. The most useful early contributions are reproducible hardware observations, documentation, mock-mode tests and safe tooling.

## Before starting

- Read README.md, LICENSE-STATUS.md, SECURITY.md and hardware/qualification/board/pbf3i_n11/PORTING_GATES.md.
- Search existing issues before opening a new one.
- For hardware work, identify the exact board revision and explain the evidence and method.
- Never attach a complete firmware dump, bootloader, calibration/NVRAM, SIM/IMEI identifiers, Wi-Fi credentials, API tokens or private router logs. Redact sensitive values.

## Contribution workflow

1. Open or comment on an issue describing the problem, evidence and proposed scope.
2. Fork the repository and create a focused branch (docs/..., fix/..., test/..., or hardware/...).
3. Keep changes small and independently reviewable. Include tests or a repeatable verification procedure.
4. Open a pull request against main, link the issue and describe safety implications.
5. Wait for review; do not merge your own pull request.

## Coding expectations

- Python: type hints where practical, clear errors, no arbitrary AT passthrough, no shell execution.
- Mock mode must remain safe and non-networked.
- No automatic retries for USSD requests.
- Do not introduce destructive or hardware-write operations without a reviewed design and explicit test plan.
- Keep secrets out of source, test fixtures, screenshots and logs.
- Document assumptions and distinguish measured facts from inference.

## Tests

Run from the repository root:

```sh
PYTHONPATH=src/hifiair_control python -m unittest discover -s tests/v0_1 -v
PYTHONPATH=components/ussd-v2/src python -m unittest discover -s components/ussd-v2/tests -v
```

## License and contribution terms

The project license is currently unresolved. Issues and pull requests may be opened for discussion, but maintainers will not merge third-party code until the project license and contribution terms have been selected. By submitting a pull request, contributors confirm they have the right to share the proposed material for review; this does not grant a broader license.
