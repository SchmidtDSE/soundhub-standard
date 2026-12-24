from typing import Annotated, Self

from pydantic import Field, StrictFloat, StrictStr, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .coordinates import Coordinates
from .primitives import (
    END_OF_STRING,
    DecimalValue,
    Identifier,
    PositiveCount,
    Text,
    create_decimal_validator,
)
from .timestamps import Timestamp, is_certainly_before

FILENAME_PATTERN = r"^(?!\.{1,2}" + END_OF_STRING + r")(?=[\s\S]*\S)[^/\\\u0000]+" + END_OF_STRING
DURATION_PATTERN = r"^(?:[1-9][0-9]*(?:\.[0-9]{1,6})?|0\.(?!0+" + END_OF_STRING + r")[0-9]{1,6})" + END_OF_STRING
CHECKSUM_PATTERN = r"^[0-9a-f]{64}" + END_OF_STRING


Filename = Annotated[StrictStr, Field(pattern=FILENAME_PATTERN)]
Duration = Annotated[DecimalValue, create_decimal_validator(DURATION_PATTERN)]
Checksum = Annotated[StrictStr, Field(pattern=CHECKSUM_PATTERN)]
SampleRate = Annotated[StrictFloat, Field(gt=0, allow_inf_nan=False)]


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
    deployment_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the deployment that the recording comes from."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Deployment:
    id: Identifier = Field(description="The stable UUID that identifies the deployment.")
    source_dataset_id: Identifier = Field(
        description="The UUID of the dataset that the deployment belongs to."
    )
    name: OptionalValue[Text] = optional_field("A label for the deployment.")
    start_time: OptionalValue[Timestamp] = optional_field("When the deployment started.")
    end_time: OptionalValue[Timestamp] = optional_field("When the deployment ended.")
    coordinates: OptionalValue[Coordinates] = optional_field(
        "The coordinates of the recorder in WGS 84 decimal degrees."
    )

    @model_validator(mode="after")
    def validate_period(self) -> Self:
        if self.start_time and self.end_time and is_certainly_before(self.end_time, self.start_time):
            raise ValueError("The deployment ends before it starts")
        return self


def starts_outside_period(recording: Recording, deployment: Deployment) -> bool:
    """Say whether the recording certainly starts before or after the period of the deployment."""
    recorded, start, end = recording.start_time, deployment.start_time, deployment.end_time
    if recorded is None:
        return False
    too_early = start is not None and is_certainly_before(recorded, start)
    too_late = end is not None and is_certainly_before(end, recorded)
    return too_early or too_late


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
