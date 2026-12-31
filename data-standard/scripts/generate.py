"""Generate the SoundHub JSON schemas."""

import argparse
import json
from pathlib import Path
from typing import Union

from pydantic import TypeAdapter

from soundhub_data_standard import (
    Annotation,
    Assessment,
    AudioResource,
    Dataset,
    Deployment,
    Form,
    ModelRun,
    Recording,
    Retraction,
    Selection,
    TaxonomyVersion,
)

ROOT = Path(__file__).resolve().parents[1]
DIALECT = "https://json-schema.org/draft/2020-12/schema"
ENTITIES = {
    "dataset": Dataset,
    "recording": Recording,
    "audio_resource": AudioResource,
    "deployment": Deployment,
    "taxonomy_version": TaxonomyVersion,
    "model_run": ModelRun,
    "form": Form,
    "annotation": Annotation,
    "assessment": Assessment,
    "retraction": Retraction,
    "selection": Selection,
}


def generate_schemas():
    # One schema for all the entities lets Pydantic collect the definitions they share.
    combined = TypeAdapter(Union[*ENTITIES.values()]).json_schema(
        ref_template="common.schema.json#/$defs/{model}"
    )
    definitions = combined["$defs"]
    schemas = {name: definitions.pop(entity.__name__) for name, entity in ENTITIES.items()}
    return {"common": {"$defs": definitions}, **schemas}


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
