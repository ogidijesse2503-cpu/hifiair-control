# License and provenance status

**Status: unresolved — no license granted by this repository at this time.**

The recovered v0.1 engineering archive, USSD v2 archive, and hardware research scaffold did not contain a top-level LICENSE, COPYING, NOTICE, or SPDX license declaration. The requirements file declares FastAPI, Uvicorn and pySerial version ranges but does not include a lockfile or complete software bill of materials.

The recovered code appears to be project-specific prototype code, but this audit does not independently establish authorship/ownership for every line or the licensing/provenance of every transitive dependency. Hardware research documents link to upstream projects and vendor information; those projects' code and vendor firmware are not copied into this repository.

## Publication decision

- Publish project-specific text/source files for public inspection after excluding compiled caches and device/vendor binaries.
- Do not add a permissive or copyleft license until the project owner confirms the intended license and source provenance is checked.
- Do not upload unofficial firmware samples, OEM firmware, bootloaders, calibration data, flash dumps, modem blobs or stock backups.
- Do not represent the repository as OSI-licensed open source until a license is added.
- Pull requests may be discussed and reviewed, but maintainers should not merge third-party code until the project license and contribution terms are finalized.

## Initial dependency inventory

| Dependency | Declared range | Role | Follow-up |
|---|---|---|---|
| FastAPI | `>=0.110,<1` | HTTP API | Resolve exact version and review license in SBOM |
| Uvicorn | `>=0.27,<1` | ASGI server | Resolve exact version and review transitive dependencies |
| pySerial | `>=3.5,<4` | Optional serial transport | Resolve exact version and review license |

## Required before first licensed release

1. Confirm ownership and provenance of each project source file.
2. Generate a dependency lockfile and SBOM, including transitive dependencies.
3. Review upstream license obligations and preserve required notices.
4. Select a project license with the owner.
5. Add the license text, SPDX headers where appropriate, and contributor terms.
