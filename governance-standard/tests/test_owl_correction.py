import json
from datetime import datetime
from pathlib import Path

import pytest

from soundhub_governance_standard import (
    ANNOTATE,
    LISTEN,
    VIEW,
    is_permitted,
    permitted_fields,
    read_agreement,
    version_in_effect,
)

EXAMPLE = Path(__file__).resolve().parents[1] / "examples/owl-correction"
DOCUMENTS = [(EXAMPLE / f"version-{number}.json").read_text() for number in (1, 2, 3, 4)]
FOREST = "urn:uuid:b7a1d3c4-91f2-4e0b-a7d8-1c2e3f4a5b01"
REGIONAL = "urn:uuid:c8b2e4d5-02a3-4f1c-b8e9-2d3f4a5b6c02"
THIRD_GROUP = "urn:uuid:11111111-1111-4111-8111-111111111111"
DATASET_A = "urn:uuid:8f129c74-2b48-4319-987f-ded7c7b25a42"
DATASET_B = "urn:uuid:6803890c-e010-4c70-a8b9-d9ae13ac9651"
DEFINITIONS = "https://github.com/SchmidtDSE/soundhub-standard/tree/data-standard-v0.1.0.dev6/data-standard"
BASIC = {"contributed_filename", "start_time", "duration_seconds", "identification"}


def read_example():
    # The order in which the caller supplies the versions must not matter.
    return [read_agreement(document) for document in reversed(DOCUMENTS)]


def changed(number, **changes):
    """Return a version of the example with other values. None leaves a name out."""
    document = json.loads(DOCUMENTS[number - 1]) | changes
    return json.dumps({name: value for name, value in document.items() if value is not None})


def number_in_effect(versions, at):
    version = version_in_effect(versions, datetime.fromisoformat(at))
    return version and int(version.uid.rpartition("#")[2])


def fields(versions, *, party=FOREST, entity=DATASET_A, definitions=DEFINITIONS, at="2026-05-10T00:00Z"):
    return permitted_fields(
        versions, party=party, entity=entity, field_definitions=definitions, at=datetime.fromisoformat(at)
    )


def may(versions, activity, *, party=FOREST, entity=DATASET_A, at="2026-05-10T00:00Z"):
    return is_permitted(versions, party=party, activity=activity, entity=entity, at=datetime.fromisoformat(at))


@pytest.mark.parametrize(("at", "number"), [
    ("2026-02-28T23:59:59Z", None),
    ("2026-02-28T16:00-08:00", 1),
    ("2026-05-15T00:00Z", 1),
    ("2026-05-20T00:00Z", 3),
    ("2026-06-15T00:00Z", 3),
    ("2026-08-15T00:00Z", 3),
    ("2026-09-15T00:00Z", 4),
])
def test_example_version_in_effect(at, number):
    assert number_in_effect(read_example(), at) == number


@pytest.mark.parametrize(("question", "answer"), [
    ({}, BASIC),
    ({"party": REGIONAL}, BASIC | {"coordinates"}),
    ({"party": REGIONAL, "at": "2026-02-01T00:00Z"}, set()),
    ({"at": "2026-06-15T00:00Z"}, BASIC),
    ({"at": "2026-09-15T00:00Z"}, {"duration_seconds"}),
    ({"party": THIRD_GROUP}, set()),
    ({"entity": DATASET_B}, set()),
    ({"definitions": DEFINITIONS.replace("dev6", "dev5")}, set()),
])
def test_example_fields_that_a_party_may_view(question, answer):
    assert fields(read_example(), **question) == answer


@pytest.mark.parametrize(("activity", "question", "answer"), [
    (LISTEN, {}, True),
    (ANNOTATE, {}, True),
    (LISTEN, {"party": REGIONAL}, False),
    ("https://example.org/soundhub/download", {}, False),
    (ANNOTATE, {"at": "2026-05-25T00:00Z"}, False),
    (LISTEN, {"at": "2026-06-15T00:00Z"}, True),
    (LISTEN, {"at": "2026-09-15T00:00Z"}, False),
])
def test_example_listening_and_annotating(activity, question, answer):
    assert may(read_example(), activity, **question) is answer


def test_asking_whether_a_party_may_view_needs_the_fields():
    with pytest.raises(ValueError, match="permitted_fields"):
        may(read_example(), VIEW)


def test_an_agreement_cannot_answer_who_may_retract():
    with pytest.raises(ValueError, match="Only the person who contributed an annotation"):
        may(read_example(), "https://example.org/soundhub/retract")


@pytest.mark.parametrize(("issued", "number"), [
    ("2026-05-20T00:00:00Z", 1),
    ("2026-06-01T00:00:00Z", 2),
])
def test_a_new_version_cancels_only_versions_that_have_not_taken_effect(issued, number):
    third = changed(3, issued=issued, effective="2026-07-01T00:00:00Z")
    versions = [read_agreement(document) for document in (*DOCUMENTS[:2], third)]
    assert number_in_effect(versions, "2026-06-15T00:00Z") == number
    assert number_in_effect(versions, "2026-07-01T00:00Z") == 3


@pytest.mark.parametrize("effective", ["2026-02-01T00:00:00Z", "2026-03-01T00:00:00Z"])
def test_a_backdated_withdrawal_applies_from_the_time_of_issue(effective):
    withdrawal = changed(3, effective=effective, permission=[])
    versions = [read_agreement(DOCUMENTS[0]), read_agreement(withdrawal)]
    assert may(versions, LISTEN, at="2026-05-19T23:59:59Z")
    assert not may(versions, LISTEN, at="2026-05-20T00:00Z")
    assert fields(versions, party=REGIONAL, at="2026-05-20T00:00Z") == set()


def test_an_unknown_effective_date_gives_no_permission_until_a_later_version_takes_effect():
    undated = changed(3, effective=None)
    versions = [read_agreement(document) for document in (*DOCUMENTS[:2], undated, DOCUMENTS[3])]
    assert may(versions, LISTEN, at="2026-05-19T23:59:59Z")
    for at in ("2026-05-20T00:00Z", "2026-06-15T00:00Z", "2026-08-15T00:00Z"):
        assert number_in_effect(versions, at) is None
        assert not may(versions, LISTEN, at=at)
        assert fields(versions, at=at) == set()
    assert fields(versions, at="2026-09-01T00:00Z") == {"duration_seconds"}


def with_action(**changes):
    """Return version 1 with changes to the action of its first permission, which is to view."""
    document = json.loads(DOCUMENTS[0])
    action = document["permission"][0]["action"][0] | changes
    document["permission"][0]["action"][0] = {name: value for name, value in action.items() if value is not None}
    return json.dumps(document)


FIELD_LIST = json.loads(DOCUMENTS[0])["permission"][0]["action"][0]["refinement"][0]
FIRST_PERMISSION = json.loads(DOCUMENTS[0])["permission"][0]


@pytest.mark.parametrize("document", [
    changed(1, prohibition=[]),
    changed(1, permission=[FIRST_PERMISSION | {"constraint": []}]),
    with_action(refinement=[FIELD_LIST | {"operator": "isNoneOf"}]),
    with_action(refinement=None),
    with_action(**{"rdf:value": {"@id": LISTEN}}),
    with_action(**{"rdf:value": {"@id": ANNOTATE}}),
    with_action(**{"rdf:value": {"@id": "https://example.org/soundhub/download"}, "refinement": None}),
    changed(1, completeness="complete"),
    changed(1, issued=None),
    changed(1, issued="2026-02-20T00:00:00"),
    changed(1, effective="20260301"),
    DOCUMENTS[0].replace('"effective": "2026-03-01T00:00:00Z"', '"effective": null'),
    changed(1, profile="https://example.org/governance/0.1.0.dev1"),
    DOCUMENTS[0].replace('"permission"', '"permission": [], "permission"', 1),
])
def test_unsupported_documents_are_rejected(document):
    assert document != DOCUMENTS[0]
    with pytest.raises(ValueError):
        read_agreement(document)


@pytest.mark.parametrize("change", [
    {"isVersionOf": "urn:uuid:11111111-1111-4111-8111-111111111111"},
    {"issued": "2026-05-01T00:00:00Z"},
    {"uid": json.loads(DOCUMENTS[1])["uid"]},
])
def test_an_unclear_history_is_rejected(change):
    versions = [read_agreement(changed(1, **change)), read_agreement(DOCUMENTS[1])]
    with pytest.raises(ValueError):
        number_in_effect(versions, "2026-05-10T00:00Z")


def test_a_time_without_a_utc_offset_is_rejected():
    with pytest.raises(ValueError, match="UTC offset"):
        number_in_effect(read_example(), "2026-05-10T00:00")
