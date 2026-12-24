import json
from dataclasses import fields

import pytest
from pydantic import TypeAdapter, ValidationError

from soundhub_data_standard import (
    RECORDING_FIELDS,
    Dataset,
    Deployment,
    Recording,
    find_broken_links,
    starts_outside_period,
)

DATASET = "8f129c74-2b48-4319-987f-ded7c7b25a42"
OTHER_DATASET = "6803890c-e010-4c70-a8b9-d9ae13ac9651"
IDS = {"id": "d4b8f0a6-91c3-4e57-8a2d-6f0e3c7b5a19", "source_dataset_id": DATASET}
NORTH_RIDGE = IDS | {
    "name": "Eagle nest, north ridge",
    "start_time": {"datetime": "2025-03-01T00:00-07:00"},
    "end_time": {"datetime": "2025-06-30T23:59-07:00"},
    "coordinates": {"latitude": "49.2600", "longitude": "-123.1139"},
}


def record_at(start, **changes):
    times = {} if start is None else {"start_time": {"datetime": start}}
    ids = {"id": "3a84e217-6e82-4c90-a154-99e328dc461b", "source_dataset_id": DATASET}
    return Recording(**ids | times | changes)


def deploy(start, end):
    times = {"start_time": start, "end_time": end}
    return Deployment(**IDS, **{name: {"datetime": at} for name, at in times.items() if at})


@pytest.mark.parametrize(("start", "outside"), [
    # A recorder whose clock was reset
    ("2000-01-01T00:00:00-07:00", True),
    ("2000-01-01T00:00:00", True),
    ("2025-06-12T06:00:00", False),
    # Known offsets that differ from those of the period
    ("2025-03-01T06:30Z", True),
    ("2025-03-01T07:00Z", False),
    ("2025-07-01T06:30Z", False),
    # The minute of a limit, and the next one
    ("2025-02-28T23:59-07:00", True),
    ("2025-06-30T23:59:59-07:00", False),
    ("2025-07-01T00:00-07:00", True),
    # An unknown offset can be anything from -12:00 to +14:00
    ("2025-07-01T03:00", False),
    ("2025-02-28T18:59", True),
    ("2025-02-28T19:00", False),
    ("2025-07-01T20:59", False),
    ("2025-07-01T21:00", True),
])
def test_only_a_certain_conflict_with_the_period_is_reported(start, outside):
    assert starts_outside_period(record_at(start), Deployment(**NORTH_RIDGE)) is outside


@pytest.mark.parametrize(("start", "limit", "outside"), [
    ("2025-03-01T00:00Z", "2025-03-01T00:00:30Z", False),
    ("2025-03-01T00:00:00Z", "2025-03-01T00:00:00.5Z", False),
    ("2025-03-01T00:00:29Z", "2025-03-01T00:00:30Z", True),
])
def test_a_limit_can_be_more_precise_than_the_recording(start, limit, outside):
    assert starts_outside_period(record_at(start), deploy(limit, None)) is outside


@pytest.mark.parametrize(("recorded", "start", "end", "outside"), [
    (None, "2025-03-01T00:00Z", "2025-06-30T23:59Z", False),
    ("2030-01-01T00:00Z", "2025-03-01T00:00Z", None, False),
    ("2000-01-01T00:00Z", None, "2025-06-30T23:59Z", False),
    ("2000-01-01T00:00Z", "2025-03-01T00:00Z", None, True),
    ("2030-01-01T00:00Z", None, "2025-06-30T23:59Z", True),
])
def test_a_missing_time_is_not_a_conflict(recorded, start, end, outside):
    assert starts_outside_period(record_at(recorded), deploy(start, end)) is outside


@pytest.mark.parametrize(("start", "end"), [
    ("2025-06-30T00:00-07:00", "2025-03-01T23:59-07:00"),
    ("2025-06-30T06:00Z", "2025-06-30T06:30+01:00"),
    ("2025-06-30T00:00", "2025-06-28T00:00"),
])
def test_an_end_certainly_before_the_start_is_rejected(start, end):
    with pytest.raises(ValidationError, match="ends before it starts"):
        deploy(start, end)


@pytest.mark.parametrize(("start", "end"), [
    ("2025-06-30T06:00:30Z", "2025-06-30T06:00Z"),
    ("2025-06-30T06:00", "2025-06-30T03:00"),
    # Placeholders at the limits of the calendar
    ("0001-01-01T00:00", "9999-12-31T23:59"),
])
def test_an_end_that_could_follow_the_start_is_accepted(start, end):
    deploy(start, end)


def test_every_property_is_unrestricted_or_belongs_to_one_name_for_permission():
    unrestricted = ["id", "source_dataset_id"]
    for kind in (Recording, Deployment):
        covered = [name for records in RECORDING_FIELDS.values() for name in records.get(kind, ())]
        assert sorted(unrestricted + covered) == sorted(field.name for field in fields(kind))


@pytest.mark.parametrize(("records", "problem"), [
    ([Deployment(**NORTH_RIDGE)], None),
    ([], "is absent"),
    ([Deployment(**NORTH_RIDGE | {"source_dataset_id": OTHER_DATASET})], "belongs to another dataset"),
])
def test_a_recording_links_to_a_deployment_in_its_own_dataset(records, problem):
    recording = record_at(None, deployment_id=IDS["id"])
    datasets = [Dataset(id=DATASET), Dataset(id=OTHER_DATASET)]
    links = find_broken_links([*datasets, recording, *records])
    expected = [(recording, "deployment_id", IDS["id"], problem)] if problem else []
    assert [(link.record, link.field, str(link.target), link.problem) for link in links] == expected


def test_a_deployment_keeps_its_values_through_json(validators):
    data = NORTH_RIDGE | {"end_time": {"datetime": "2025-06-30T23:59:10.120-08:00"}}
    adapter = TypeAdapter(Deployment)
    written = json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data))))
    assert written == data
    validators["deployments"].validate(written)


def test_a_deployment_needs_its_dataset(validators):
    assert not validators["deployments"].is_valid({"id": IDS["id"]})
