from typing import Annotated, Literal, Self

from pydantic import ConfigDict, Field, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .primitives import END_OF_STRING, DecimalValue, Identifier, Score, Text, create_decimal_validator
from .taxonomies import ConceptReference
from .timestamps import Timestamp

ELAPSED_PATTERN = r"^(?:0|[1-9][0-9]*)(?:\.[0-9]{1,6})?" + END_OF_STRING
ElapsedTime = Annotated[DecimalValue, create_decimal_validator(ELAPSED_PATTERN)]
Judgement = Literal["agree", "disagree", "uncertain"]


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Segment:
    start_seconds: ElapsedTime = Field(description="Elapsed time from the start of the recording.")
    end_seconds: ElapsedTime = Field(
        description="Elapsed time from the start of the recording. It is later than the start."
    )

    @model_validator(mode="after")
    def end_after_start(self) -> Self:
        if self.end_seconds <= self.start_seconds:
            raise ValueError("A segment ends after it starts")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ProtocolReference:
    id: Identifier = Field(description="The UUID of the review protocol.")
    version: Text = Field(description="The version that the reviewer used.")
    question: OptionalValue[Text] = optional_field(
        "The key of the question in the form that this record answers."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ExaminedAudio:
    audio_resource_id: Identifier = Field(description="The UUID of the audio resource.")
    start_seconds: OptionalValue[ElapsedTime] = optional_field(
        "Elapsed time from the start of the recording."
    )
    end_seconds: OptionalValue[ElapsedTime] = optional_field(
        "Elapsed time from the start of the recording. It is later than the start."
    )
    method: OptionalValue[Literal["listening", "spectrogram"]] = optional_field(
        "How the reviewer used the audio. For `spectrogram`, it was shown to the reviewer."
    )

    @model_validator(mode="after")
    def end_after_start(self) -> Self:
        known = self.start_seconds is not None and self.end_seconds is not None
        if known and self.end_seconds <= self.start_seconds:
            raise ValueError("Examined audio ends after it starts")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class _ReviewedRecord:
    """The properties that an annotation and an assessment share."""

    id: Identifier = Field(description="The UUID of the record.")
    protocol: OptionalValue[ProtocolReference] = optional_field("The form or workflow used.")
    created_by: OptionalValue[Identifier] = optional_field("The UUID of the reviewer.")
    acting_for: OptionalValue[Identifier] = optional_field(
        "The UUID of the group that the reviewer acted for."
    )
    created_at: OptionalValue[Timestamp] = optional_field("When the reviewer submitted it.")
    audio_examined: OptionalValue[tuple[ExaminedAudio, ...]] = optional_field(
        "The audio that the reviewer is known to have inspected."
    )
    selection_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the selection that the reviewer was working through."
    )
    supersedes: OptionalValue[tuple[Identifier, ...]] = optional_field(
        "The UUIDs of earlier records of the same kind that this one replaces."
    )

    @model_validator(mode="after")
    def supersede_only_others(self) -> Self:
        if self.id in (self.supersedes or ()):
            raise ValueError("A record cannot supersede itself")
        return self


REVIEWER_PROPERTIES = (
    "protocol", "created_by", "acting_for", "created_at", "audio_examined", "selection_id",
)


@dataclass(
    frozen=True, kw_only=True,
    config=ConfigDict(**DATACLASS_CONFIG, json_schema_extra={
        "dependentRequired": {"score": ["run_id"]},
        "dependentSchemas": {
            "run_id": {"not": {"anyOf": [{"required": [name]} for name in REVIEWER_PROPERTIES]}}
        },
    }),
)
class Annotation(_ReviewedRecord):
    """A detection is an annotation that names a run."""

    recording_id: Identifier = Field(description="The UUID of the recording.")
    segment: OptionalValue[Segment] = optional_field(
        "The part of the recording. Without it, the annotation refers to the recording."
    )
    concept: ConceptReference = Field(description="The concept that was identified.")
    run_id: OptionalValue[Identifier] = optional_field("The UUID of the model run that produced it.")
    score: OptionalValue[Score] = optional_field("The model's score, as supplied.")
    in_place_of: OptionalValue[Identifier] = optional_field(
        "The UUID of the existing annotation that the reviewer offers this one in place of."
    )

    @model_validator(mode="after")
    def check_source(self) -> Self:
        reviewed = any(getattr(self, name) is not None for name in REVIEWER_PROPERTIES)
        if self.run_id is not None and reviewed:
            raise ValueError("An annotation comes from a run or a reviewer, never both")
        if self.score is not None and self.run_id is None:
            raise ValueError("Only an annotation from a run can have a score")
        return self

    @model_validator(mode="after")
    def offer_in_place_of_another(self) -> Self:
        if self.in_place_of == self.id:
            raise ValueError("An annotation cannot be offered in place of itself")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Assessment(_ReviewedRecord):
    assessed_annotation_id: Identifier = Field(
        description="The UUID of the annotation that the reviewer assessed."
    )
    judgement: Judgement = Field(
        description="Whether the reviewer considers the annotation correct."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Retraction:
    id: Identifier = Field(description="The UUID of the retraction.")
    retracted_id: Identifier = Field(
        description="The UUID of the annotation or assessment that the contributor no longer stands by."
    )
    retracted_by: OptionalValue[Identifier] = optional_field("The UUID of the person who retracted it.")
    retracted_at: OptionalValue[Timestamp] = optional_field("When the person retracted it.")
    reason: OptionalValue[Text] = optional_field("Why the person retracted it.")
