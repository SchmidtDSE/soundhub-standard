import re
from decimal import Decimal
from typing import Annotated

from pydantic import (
    UUID4,
    BeforeValidator,
    Field,
    PlainSerializer,
    StrictInt,
    StrictStr,
    WithJsonSchema,
)

# The end assertion also rejects a final newline, which some engines allow after $.
END_OF_STRING = r"(?![\s\S])"
UUID_PATTERN = r"^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}" + END_OF_STRING
TEXT_PATTERN = r"^\s*[^\s\u0000][^\u0000]*$"
SCORE_PATTERN = r"^-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?" + END_OF_STRING


def validate_identifier(value):
    if isinstance(value, str) and not re.fullmatch(UUID_PATTERN, value):
        raise ValueError("Supply a lowercase, hyphenated UUIDv4")
    if isinstance(value, bytes):
        raise ValueError("Supply a UUID or a string")
    return value


type Identifier = Annotated[
    UUID4, BeforeValidator(validate_identifier),
    WithJsonSchema({"type": "string", "pattern": UUID_PATTERN}),
]
type Text = Annotated[StrictStr, Field(pattern=TEXT_PATTERN)]


DecimalValue = Annotated[
    Decimal, PlainSerializer(lambda value: format(value, "f"), return_type=str, when_used="json")
]


def create_decimal_validator(pattern: str) -> BeforeValidator:
    def parse_decimal(value):
        if isinstance(value, Decimal) and value.is_finite():
            value = format(value, "f")
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            raise ValueError("Invalid decimal notation, range or precision")
        return Decimal(value)

    notation = Annotated[str, Field(pattern=pattern)]
    return BeforeValidator(parse_decimal, json_schema_input_type=notation)


def convert_whole_float(value):
    # JSON Schema counts 1440000.0 as an integer, and some JSON writers add the decimal point.
    # Accept it here too, so that Python and the schema agree on which objects are valid.
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


PositiveCount = Annotated[StrictInt, Field(gt=0), BeforeValidator(convert_whole_float)]
Score = Annotated[DecimalValue, create_decimal_validator(SCORE_PATTERN)]
