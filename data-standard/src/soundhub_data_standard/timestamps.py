import re
import warnings
from datetime import datetime as DateTime, timedelta, timezone
from enum import IntEnum
from typing import Annotated, Self
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import (
    Field,
    StrictStr,
    WithJsonSchema,
    field_validator,
    model_serializer,
    model_validator,
)
from pydantic.dataclasses import dataclass
from pydantic.json_schema import SkipJsonSchema
from pydantic_core import ArgsKwargs

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .primitives import END_OF_STRING

TIMESTAMP_PATTERN = (
    r"^[0-9]{4}-[0-9]{2}-[0-9]{2}T(?:[01][0-9]|2[0-3]):[0-5][0-9]"
    r"(?::([0-5][0-9])(?:\.([0-9]{1,6}))?)?"
    r"(?:Z|[+-](?!00:00)(?:[01][0-9]|2[0-3]):[0-5][0-9])?" + END_OF_STRING
)

# An unknown UTC offset can be anything in this range.
EARLIEST_OFFSET = timedelta(hours=-12)
LATEST_OFFSET = timedelta(hours=14)


class TimePrecision(IntEnum):
    """Count fractional digits. Minute precision omits seconds entirely."""

    MINUTE = -1
    SECOND = 0
    DECISECOND = 1
    CENTISECOND = 2
    MILLISECOND = 3
    TEN_THOUSANDTH = 4
    HUNDRED_THOUSANDTH = 5
    MICROSECOND = 6


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Timestamp:
    datetime: Annotated[DateTime, WithJsonSchema({"type": "string", "pattern": TIMESTAMP_PATTERN})] = Field(
        description="Date and time with the supplied precision and UTC offset if known."
    )
    precision: SkipJsonSchema[TimePrecision] = Field(strict=True)
    time_zone: OptionalValue[StrictStr] = optional_field("IANA time zone identifier.")

    @model_validator(mode="before")
    @classmethod
    def parse_timestamp(cls, data):
        fields = data.kwargs if isinstance(data, ArgsKwargs) else data
        if not isinstance(fields, dict) or "datetime" not in fields:
            return data
        value = fields["datetime"]
        if isinstance(value, DateTime):
            return data
        match = re.fullmatch(TIMESTAMP_PATTERN, value) if isinstance(value, str) else None
        if not match or "precision" in fields:
            raise ValueError("Supply a timestamp with its own precision")
        seconds, fraction = match.groups()
        precision = TimePrecision(len(fraction or "")) if seconds else TimePrecision.MINUTE
        parsed = dict(fields, datetime=DateTime.fromisoformat(value), precision=precision)
        return ArgsKwargs(data.args, parsed) if isinstance(data, ArgsKwargs) else parsed

    @field_validator("datetime")
    @classmethod
    def preserve_utc_offset(cls, value: DateTime) -> DateTime:
        offset = value.utcoffset()
        if offset is not None and offset % timedelta(minutes=1):
            raise ValueError("UTC offset must use whole minutes")
        return value.replace(tzinfo=timezone(offset) if offset is not None else None)

    @model_validator(mode="after")
    def validate_precision(self) -> Self:
        value = self.datetime
        if self.precision == TimePrecision.MINUTE and value.second:
            raise ValueError("Minute precision excludes seconds")
        if value.microsecond % 10 ** (6 - max(self.precision, 0)):
            raise ValueError("Time exceeds the supplied precision")
        return self

    @model_validator(mode="after")
    def validate_time_zone(self) -> Self:
        if self.time_zone is not None:
            value = self.datetime
            offset = value.utcoffset()
            try:
                zone = ZoneInfo(self.time_zone)
            except (ZoneInfoNotFoundError, ValueError) as error:
                raise ValueError("Unknown IANA time zone") from error
            if offset is not None and value.astimezone(zone).utcoffset() != offset:
                warnings.warn("The reported UTC offset differs from the named zone", stacklevel=2)
        return self

    @model_serializer(mode="wrap", when_used="json")
    def serialize_timestamp(self, handler):
        fields = handler(self)
        fields.pop("precision", None)
        if "datetime" not in fields:
            return fields
        value = self.datetime
        result = value.isoformat(timespec="minutes" if self.precision < 0 else "seconds")
        if self.precision > 0:
            fraction = f"{value.microsecond:06d}"[:self.precision]
            result = f"{result[:19]}.{fraction}{result[19:]}"
        fields["datetime"] = result.replace("+00:00", "Z")
        return fields


def is_certainly_before(first: Timestamp, second: Timestamp) -> bool:
    """Say whether the first time is earlier, whatever its unknown offset or omitted digits are."""
    _, first_end = _find_possible_range(first)
    second_start, _ = _find_possible_range(second)
    return first_end <= second_start


def _find_possible_range(value: Timestamp) -> tuple[timedelta, timedelta]:
    """Return the earliest possible UTC time and the end of the latest possible one."""
    # Count from the first datetime, because a datetime near year 1 or 9999 cannot be shifted.
    local = value.datetime.replace(tzinfo=None) - DateTime.min
    offset = value.datetime.utcoffset()
    earliest_offset, latest_offset = (
        (EARLIEST_OFFSET, LATEST_OFFSET) if offset is None else (offset, offset)
    )
    return local - latest_offset, local - earliest_offset + _get_unit(value.precision)


def _get_unit(precision: TimePrecision) -> timedelta:
    if precision == TimePrecision.MINUTE:
        return timedelta(minutes=1)
    return timedelta(microseconds=10 ** (6 - precision))
