#!/usr/bin/env python3
import json
import sys
from pathlib import Path

try:
    import yaml
except Exception as exc:
    print("PyYAML is required: pip install pyyaml", file=sys.stderr)
    raise

try:
    from jsonschema import Draft202012Validator
except Exception as exc:
    print("jsonschema is required: pip install jsonschema", file=sys.stderr)
    raise


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate_file(schema, file_path: Path) -> bool:
    data = load_yaml(file_path)
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda e: e.path)
    if errors:
        print(f"FAIL {file_path}")
        for err in errors:
            loc = ".".join([str(p) for p in err.path]) or "<root>"
            print(f"  - {loc}: {err.message}")
        return False
    print(f"OK   {file_path}")
    return True


def main():
    if len(sys.argv) < 3:
        print("Usage: validate.py <schema.json> <file1.yaml> [file2.yaml ...]", file=sys.stderr)
        return 2

    schema_path = Path(sys.argv[1])
    schema = load_json(schema_path)

    ok = True
    for f in sys.argv[2:]:
        path = Path(f)
        if path.is_dir():
            for child in sorted(path.rglob("*.yaml")):
                ok = validate_file(schema, child) and ok
        else:
            ok = validate_file(schema, path) and ok

    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
