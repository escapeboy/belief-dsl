# Module Registry Format

A registry file is a YAML document that lists reusable modules with metadata and compatibility.

## Required Fields

- `registry_version`: semantic version of the registry format
- `modules`: array of module entries

## Module Entry Fields

- `id`: stable snake_case identifier
- `name`: human-readable name
- `type`: ethics | rituals | narratives | community | governance | psychology
- `version`: semantic version of the module
- `path`: relative path to the module file
- `compatibility`: semver range for schema compatibility
- `tags`: list of search tags

## Example

```yaml
registry_version: "1.0.0"
modules:
  - id: consent_ethics
    name: Consent-Forward Ethics
    type: ethics
    version: "1.0.0"
    path: templates/module.ethics.yaml
    compatibility: "^1.0.0"
    tags: ["ethics", "consent", "safety"]
```
