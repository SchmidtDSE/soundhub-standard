import json
from datetime import datetime
from pathlib import Path

import pytest

from soundhub_governance_standard import VIEW, permitted_fields, read_agreement

EXAMPLE = Path(__file__).resolve().parents[1] / "examples/project-permissions"
DOCUMENTS = [(EXAMPLE / f"version-{number}.json").read_text() for number in (1, 2, 3)]
FOREST = "urn:uuid:b7a1d3c4-91f2-4e0b-a7d8-1c2e3f4a5b01"
REGIONAL = "urn:uuid:c8b2e4d5-02a3-4f1c-b8e9-2d3f4a5b6c02"
DATASET_A = "urn:uuid:8f129c74-2b48-4319-987f-ded7c7b25a42"
DATASET_B = "urn:uuid:6803890c-e010-4c70-a8b9-d9ae13ac9651"
DEFINITIONS = "https://github.com/SchmidtDSE/soundhub-standard/tree/data-standard-v0.1.0.dev1/data-standard"
ALL = {"start_time", "duration_seconds", "coordinates"}


def ask(
    versions=None,
    *,
    party=FOREST,
    activity=VIEW,
    resource=DATASET_A,
    definitions=DEFINITIONS,
    at="2026-05-10T00:00Z",
):
    return permitted_fields(
        versions or [read_agreement(document) for document in reversed(DOCUMENTS)],
        party=party,
        activity=activity,
        resource=resource,
        field_definitions=definitions,
        at=datetime.fromisoformat(at),
    )


@pytest.mark.parametrize(("changes", "fields"), [
    ({"at": "2026-05-31T23:59:59Z"}, {"start_time", "duration_seconds"}),
    ({"at": "2026-05-31T17:00-07:00"}, set()),
    ({"at": "2026-07-01T00:00Z", "party": REGIONAL}, ALL),
    ({"at": "2026-09-10T00:00Z"}, {"duration_seconds"}),
    ({"at": "2026-02-01T00:00Z", "party": REGIONAL}, set()),
    ({"resource": DATASET_B}, set()),
    ({"activity": "https://example.org/governance/download"}, set()),
    ({"definitions": DEFINITIONS.replace("dev1", "dev2")}, set()),
])
def test_example_gives_the_expected_answers(changes, fields):
    assert ask(**changes) == fields


def test_withdrawing_every_permission_leaves_nothing():
    withdrawn = json.loads(DOCUMENTS[1]) | {"permission": []}
    versions = [read_agreement(DOCUMENTS[0]), read_agreement(json.dumps(withdrawn))]
    assert ask(versions, party=REGIONAL, at="2026-07-01T00:00Z") == set()


def changed(path, value):
    document = json.loads(DOCUMENTS[0])
    *parents, name = path
    parent = document
    for step in parents:
        parent = parent[step]
    if value is None:
        del parent[name]
    else:
        parent[name] = value
    return json.dumps(document)


@pytest.mark.parametrize("document", [
    changed(["prohibition"], []),
    changed(["permission", 0, "constraint"], [{"leftOperand": "purpose", "operator": "eq", "rightOperand": "survey"}]),
    changed(["permission", 0, "action", 0, "refinement", 0, "operator"], "isNoneOf"),
    changed(["permission", 0, "action", 0, "refinement"], None),
    changed(["completeness"], None),
    changed(["completeness"], "partial"),
    changed(["effective"], "2026-03-01T00:00:00"),
    changed(["effective"], "20260301"),
    changed(["profile"], "https://example.org/governance/0.2"),
    DOCUMENTS[0].replace('"completeness"', '"permission": [], "completeness"'),
])
def test_unsupported_documents_are_rejected(document):
    with pytest.raises(ValueError):
        read_agreement(document)


@pytest.mark.parametrize("change", [
    (["isVersionOf"], "urn:uuid:11111111-1111-4111-8111-111111111111"),
    (["effective"], "2026-06-01T00:00:00Z"),
    (["uid"], json.loads(DOCUMENTS[1])["uid"]),
])
def test_an_unclear_history_is_rejected(change):
    versions = [read_agreement(changed(*change)), read_agreement(DOCUMENTS[1])]
    with pytest.raises(ValueError):
        ask(versions)
