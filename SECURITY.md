# Security policy

## Project status

HiFiAir Control is experimental and is not approved for installation on a production router. Do not expose its prototype API to the public internet or cellular WAN.

## Reporting a vulnerability

Please do not disclose exploitable vulnerabilities in public issues. Use GitHub's **Report a vulnerability** / private vulnerability reporting feature if enabled for this repository. If that feature is unavailable, contact the repository owner privately through GitHub and include a minimal reproduction. Do not include SIM identifiers, IMEI, credentials, tokens, full router backups or personal data.

## Supported scope

The project currently covers the dashboard/API prototype, constrained USSD controller and development tooling. OEM firmware, bootloader, modem firmware, carrier systems and router cloud services are outside this repository's control.

## Safety expectations

- No arbitrary AT command endpoint or remote shell.
- No unauthenticated mutating API.
- No secrets committed to the repository.
- No device-write or flashing test without a verified recovery path and explicit review.
