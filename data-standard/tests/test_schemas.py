import json
import subprocess
import sys
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
DATASET = {"id": "8f129c74-2b48-4319-987f-ded7c7b25a42"}
RECORDING = {
    "id": "3a84e217-6e82-4c90-a154-99e328dc461b",
    "source_dataset_id": DATASET["id"],
}


def test_generated_schemas_are_current():
    subprocess.run([sys.executable, "scripts/generate.py", "--check"], cwd=ROOT, check=True)


@pytest.fixture(scope="module")
def validators():
    schemas = {}
    registry = Registry()
    for name in ("common", "dataset", "recording"):
        path = ROOT / "schemas" / f"{name}.schema.json"
        schema = json.loads(path.read_text())
        Draft202012Validator.check_schema(schema)
        registry = registry.with_resource(path.name, Resource.from_contents(schema))
        schemas[name] = schema
    return {
        name: Draft202012Validator(schema, registry=registry)
        for name, schema in schemas.items()
    }


def test_partner_data_matches_schemas(validators, datasets, recordings):
    for dataset in datasets:
        validators["dataset"].validate(dataset)
    for recording in recordings:
        validators["recording"].validate(recording)


def test_independent_reader(validators):
    validators["dataset"].validate(DATASET)
    validators["recording"].validate(RECORDING)
    validators["recording"].validate(RECORDING | {
        "contributor_reference": "001",
        "contributed_filename": "001.wav",
        "coordinates": {"latitude": "-90.0000000", "longitude": "180.0"},
        "duration_seconds": "0.000001",
        "start_time": {"datetime": "2025-06-12T06:30:00.100-07:00"},
    })


@pytest.mark.parametrize("changes", [
    {"name": None}, {"name": " \n"}, {"name": "June\u0000 2025"},
    {"id": DATASET["id"].upper()},
    {"id": DATASET["id"].replace("4319", "1319")}, {"recordings": []},
])
def test_dataset_schema_rejects_invalid_data(validators, changes):
    assert not validators["dataset"].is_valid(DATASET | changes)


@pytest.mark.parametrize("changes", [
    {"contributed_filename": "dir/x.wav"}, {"contributed_filename": "dir\\x.wav"},
    {"contributed_filename": ".."}, {"contributed_filename": "  "},
    {"contributed_filename": "001\u0000.wav"},
    {"duration_seconds": 1.5}, {"duration_seconds": "0.000000"},
    {"duration_seconds": "1.1234567"}, {"duration_seconds": "1e2"},
    {"duration_seconds": "01"}, {"duration_seconds": "1\n"},
    {"coordinates": {"latitude": "0"}},
    {"coordinates": {"latitude": "90.01", "longitude": "0"}},
    {"coordinates": {"latitude": "0", "longitude": "-181"}},
    {"coordinates": {"latitude": "0", "longitude": "0.00000000"}},
    {"start_time": {"datetime": "2025-06-12T06:30:00.1234567"}},
    {"start_time": {"datetime": "2025-06-12T06:30", "precision": 1}},
    {"start_time": {"datetime": "2025-06-12T06:30", "time_zone": None}},
])
def test_recording_schema_rejects_invalid_data(validators, changes):
    assert not validators["recording"].is_valid(RECORDING | changes)


def test_identity_cannot_be_inferred_from_a_name_or_filename(validators):
    assert not validators["dataset"].is_valid({"name": "June 2025"})
    for missing in RECORDING:
        data = RECORDING | {"contributed_filename": "001.wav"}
        del data[missing]
        assert not validators["recording"].is_valid(data)
