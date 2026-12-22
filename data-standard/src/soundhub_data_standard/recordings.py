from typing import Annotated

from pydantic import BeforeValidator, Field, StrictFloat, StrictInt, StrictStr
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .coordinates import Coordinates
from .primitives import END_OF_STRING, DecimalValue, Identifier, Text, create_decimal_validator
from .timestamps import Timestamp

FILENAME_PATTERN = r"^(?!\.{1,2}" + END_OF_STRING + r")(?=[\s\S]*\S)[^/\\\u0000]+" + END_OF_STRING
DURATION_PATTERN = r"^(?:[1-9][0-9]*(?:\.[0-9]{1,6})?|0\.(?!0+" + END_OF_STRING + r")[0-9]{1,6})" + END_OF_STRING
CHECKSUM_PATTERN = r"^[0-9a-f]{64}" + END_OF_STRING


def convert_whole_float(value):
    # JSON Schema counts 1440000.0 as an integer, and some JSON writers add the decimal point.
    # Accept it here too, so that Python and the schema agree on which objects are valid.
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


Filename = Annotated[StrictStr, Field(pattern=FILENAME_PATTERN)]
Duration = Annotated[DecimalValue, create_decimal_validator(DURATION_PATTERN)]
Checksum = Annotated[StrictStr, Field(pattern=CHECKSUM_PATTERN)]
SampleRate = Annotated[StrictFloat, Field(gt=0, allow_inf_nan=False)]
PositiveCount = Annotated[StrictInt, Field(gt=0), BeforeValidator(convert_whole_float)]


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Dataset:
    id: Identifier = Field(description="The stable, globally unique UUID of the dataset.")
    name: OptionalValue[Text] = optional_field("A label for the dataset.")
    description: OptionalValue[Text] = optional_field("Text that describes the collection.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Recording:
    id: Identifier = Field(description="The stable UUID that identifies the recording on its own.")
    source_dataset_id: Identifier = Field(description="The UUID of the dataset that supplied the recording.")
    contributor_reference: OptionalValue[Text] = optional_field(
        "The contributor's own reference for this recording."
    )
    contributed_filename: OptionalValue[Filename] = optional_field(
        "The filename supplied when the contributor first added the recording to its source dataset."
    )
    start_time: OptionalValue[Timestamp] = optional_field(
        "The best available estimate of when capture began."
    )
    duration_seconds: OptionalValue[Duration] = optional_field(
        "The best available estimate of the captured interval in seconds."
    )
    coordinates: OptionalValue[Coordinates] = optional_field(
        "Capture coordinates in WGS 84 decimal degrees."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class AudioResource:
    id: Identifier = Field(description="The stable UUID that identifies this version of the file.")
    recording_id: Identifier = Field(
        description="The UUID of the recording that the audio resource represents."
    )
    sha256: OptionalValue[Checksum] = optional_field(
        "The SHA-256 checksum of the complete file, including its header."
    )
    sample_rate: OptionalValue[SampleRate] = optional_field(
        "The number of samples per second per channel."
    )
    sample_count: OptionalValue[PositiveCount] = optional_field("The number of samples per channel.")
    channel_count: OptionalValue[PositiveCount] = optional_field("The number of audio channels.")
