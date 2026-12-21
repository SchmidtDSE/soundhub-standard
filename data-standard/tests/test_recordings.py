import json
from dataclasses import FrozenInstanceError, replace
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal
from uuid import UUID
from zoneinfo import ZoneInfo

import pytest
from pydantic import TypeAdapter, ValidationError

from soundhub_data_standard import Coordinates, Dataset, Recording, TimePrecision, Timestamp


def test_trace_two_recordings_after_a_correction(datasets, recordings):
    def round_trip(entity, data):
        adapter = TypeAdapter(entity)
        value = adapter.validate_json(json.dumps(data))
        assert json.loads(adapter.dump_json(value)) == data
        return value

    forest, wetland = (round_trip(Dataset, data) for data in datasets)
    first, second = (round_trip(Recording, data) for data in recordings)
    with pytest.raises(FrozenInstanceError):
        first.id = second.id
    corrected = replace(first, start_time=Timestamp(datetime="2025-06-12T06:45:00"))
    assert corrected.start_time.datetime - first.start_time.datetime == timedelta(minutes=45)
    assert corrected.contributor_reference == "001"
    assert corrected.contributed_filename == second.contributed_filename == "001.wav"
    assert first.id != second.id and forest.id != wetland.id
    assert {r.id: r.source_dataset_id for r in (corrected, second)} == {
        first.id: forest.id, second.id: wetland.id
    }


def test_datasets_can_be_validated_as_a_list(datasets):
    values = TypeAdapter(list[Dataset]).validate_python(list(datasets))
    assert [str(value.id) for value in values] == [data["id"] for data in datasets]


IDS = {
    "id": "3a84e217-6e82-4c90-a154-99e328dc461b",
    "source_dataset_id": "8f129c74-2b48-4319-987f-ded7c7b25a42",
}


def test_minimum_and_supplied_precision_survive_json_conversion():
    adapter = TypeAdapter(Recording)
    assert adapter.dump_python(Recording(**IDS), mode="json") == IDS
    data = IDS | {
        "coordinates": {"latitude": "-90.0000000", "longitude": "0.00000"},
        "duration_seconds": "30.000",
        "contributor_reference": " 001 波 ",
        "contributed_filename": "録音",
    }
    value = Recording(**data)
    assert value.id == UUID(IDS["id"])
    assert value.duration_seconds.as_tuple() == Decimal("30.000").as_tuple()
    assert value.coordinates.latitude.as_tuple() == Decimal("-90.0000000").as_tuple()
    assert adapter.dump_python(value, mode="json") == data


@pytest.mark.parametrize("changes", [
    {"duration_seconds": 1.5},
    {"duration_seconds": Decimal("1.0000000")},
    {"duration_seconds": Decimal("NaN")},
    {"coordinates": {"latitude": Decimal("90.0000001"), "longitude": "0"}},
    {"id": UUID(int=1)},
    {"weather": "rain"},
])
def test_invalid_inputs_fail_on_replacement(changes):
    with pytest.raises(ValidationError):
        replace(Recording(**IDS), **changes)


@pytest.mark.parametrize("clock", ["06:30", "06:30:00.1", "06:30:00.100000", "06:30:10.1200+05:30"])
def test_timestamp_round_trip(clock):
    data = {"datetime": f"2025-06-12T{clock}"}
    adapter = TypeAdapter(Timestamp)
    value = adapter.validate_python(data)
    assert adapter.dump_python(value, mode="json") == data


def test_offset_is_independent_of_zone():
    zone = "America/Vancouver"
    local = Timestamp(datetime="2025-06-12T06:30", time_zone=zone)
    assert local.datetime.tzinfo is None
    with pytest.warns(UserWarning):
        reported = Timestamp(datetime="2025-06-12T06:30-08:00", time_zone=zone)
    assert reported.datetime.astimezone(UTC) == datetime(2025, 6, 12, 14, 30, tzinfo=UTC)
    assert reported.time_zone == zone


def test_native_datetime_needs_matching_precision():
    value = datetime(2025, 6, 12, 6, 30, 1, 100000, tzinfo=UTC)
    with pytest.raises(ValidationError):
        Timestamp(datetime=value)
    with pytest.raises(ValidationError):
        Timestamp(datetime=value, precision=TimePrecision.SECOND)
    start = Timestamp(datetime=value, precision=TimePrecision.MILLISECOND)
    assert TypeAdapter(Timestamp).dump_python(start, mode="json") == {
        "datetime": "2025-06-12T06:30:01.100Z"
    }


@pytest.mark.parametrize("data", [
    {"datetime": "2025-02-29T06:30"}, {"datetime": "2025-06-12T06:30+00:00"},
    {"datetime": "2025-06-12T06:30", "time_zone": "Missing/Zone"},
])
def test_invalid_start(data):
    with pytest.raises(ValidationError):
        Timestamp(**data)


@pytest.mark.parametrize("data", [
    {"duration_seconds": None}, {"start_time": {"datetime": "2025-06-12T06:30", "time_zone": None}},
])
def test_json_null_is_not_an_omission(data):
    with pytest.raises(ValidationError):
        TypeAdapter(Recording).validate_json(json.dumps(IDS | data))


def test_native_values_survive_python_and_json_conversion():
    local = datetime(2025, 6, 12, 6, 30, tzinfo=ZoneInfo("America/Vancouver"))
    start = Timestamp(datetime=local, precision=TimePrecision.MINUTE)
    assert start.datetime.tzinfo == timezone(timedelta(hours=-7))
    point = Coordinates(latitude=Decimal("0.0000001"), longitude=Decimal("36.8200"))
    value = Recording(**IDS, coordinates=point, start_time=start, duration_seconds=Decimal("1E+2"))
    adapter = TypeAdapter(Recording)
    native = adapter.dump_python(value)
    assert native["coordinates"] == {"latitude": point.latitude, "longitude": point.longitude}
    copy = adapter.validate_python(native)
    assert copy.start_time.precision == TimePrecision.MINUTE
    assert adapter.dump_python(copy, mode="json") == IDS | {
        "start_time": {"datetime": "2025-06-12T06:30-07:00"},
        "coordinates": {"latitude": "0.0000001", "longitude": "36.8200"},
        "duration_seconds": "100",
    }
