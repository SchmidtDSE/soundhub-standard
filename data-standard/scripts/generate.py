"""Generate the SoundHub JSON schemas."""

import argparse
import json
from pathlib import Path

from pydantic import TypeAdapter

from soundhub_data_standard import Dataset, Recording

ROOT = Path(__file__).resolve().parents[1]
DIALECT = "https://json-schema.org/draft/2020-12/schema"


def generate_schemas():
    dataset = TypeAdapter(Dataset).json_schema()
    recording = TypeAdapter(Recording).json_schema()
    shared = {}
    for name, definition in dataset["$defs"].items():
        if name in recording["$defs"]:
            if definition != recording["$defs"][name]:
                raise ValueError(f"Conflicting definitions for {name}")
            shared[name] = definition

    shared_refs = {f"#/$defs/{name}" for name in shared}
    for schema in (dataset, recording):
        for name in shared:
            del schema["$defs"][name]
        if not schema["$defs"]:
            del schema["$defs"]
        for field in schema["properties"].values():
            if field.get("$ref") in shared_refs:
                field["$ref"] = "common.schema.json" + field["$ref"]

    return {"common": {"$defs": shared}, "dataset": dataset, "recording": recording}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report stale schemas without writing")
    args = parser.parse_args()
    for name, schema in generate_schemas().items():
        path = ROOT / "schemas" / f"{name}.schema.json"
        content = json.dumps({"$schema": DIALECT, **schema}, indent=2) + "\n"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Regenerate {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
