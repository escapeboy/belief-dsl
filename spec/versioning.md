# Versioning

The DSL follows **Semantic Versioning**: `MAJOR.MINOR.PATCH`.

## Rules

- **MAJOR**: breaking schema changes (renamed fields, removed fields, stricter validation that invalidates prior files).
- **MINOR**: backward-compatible additions (new optional fields, new enums that do not break validation).
- **PATCH**: clarifications, docs, or tooling changes that do not alter validation outcomes.

## Compatibility

- Implementations must declare `schema_version` and `metadata.version`.
- Validation should allow any file that conforms to its declared `schema_version`.
- Registries may specify compatible version ranges using standard semver operators (e.g., `^1.2.0`).

## Deprecation

- Deprecated fields remain valid for one **MINOR** cycle and must be documented in release notes.
- Removal of deprecated fields requires a **MAJOR** version bump.
