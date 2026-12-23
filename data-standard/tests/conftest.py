import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

SCHEMAS = Path(__file__).resolve().parents[1] / "schemas"


@pytest.fixture(scope="session")
def validators():
    """Return a validator for each kind of record, by its plural name."""
    schemas = {path.name: json.loads(path.read_text()) for path in SCHEMAS.glob("*.schema.json")}
    for schema in schemas.values():
        Draft202012Validator.check_schema(schema)
    registry = Registry().with_resources(
        (name, Resource.from_contents(schema)) for name, schema in schemas.items()
    )
    return {
        name.removesuffix(".schema.json") + "s": Draft202012Validator(schema, registry=registry)
        for name, schema in schemas.items()
    }


@pytest.fixture
def datasets():
    return (
        {
            "id": "8f129c74-2b48-4319-987f-ded7c7b25a42",
            "name": "June 2025",
            "description": "Recordings from 20 forest sites",
        },
        {"id": "6803890c-e010-4c70-a8b9-d9ae13ac9651", "name": "June 2025"},
    )


@pytest.fixture
def recordings(datasets):
    forest, wetland = datasets
    return (
        {
            "id": "3a84e217-6e82-4c90-a154-99e328dc461b",
            "source_dataset_id": forest["id"],
            "contributor_reference": "001",
            "contributed_filename": "001.wav",
            "start_time": {"datetime": "2025-06-12T06:00:00"},
            "duration_seconds": "1380",
            "coordinates": {"latitude": "-1.2920659", "longitude": "36.8219462"},
        },
        {
            "id": "97d409a4-f93a-4350-bcea-4519aaaf25a6",
            "source_dataset_id": wetland["id"],
            "contributed_filename": "001.wav",
            "start_time": {"datetime": "2025-06-12T06:30:00.123456Z"},
            "duration_seconds": "1.234567",
        },
    )
