from typing import Annotated, Literal, Self

from pydantic import ConfigDict, Field, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .primitives import END_OF_STRING, DecimalValue, Identifier, Score, Text, create_decimal_validator
from .taxonomies import ConceptReference
from .timestamps import Timestamp

ELAPSED_PATTERN = r"^(?:0|[1-9][0-9]*)(?:\.[0-9]{1,6})?" + END_OF_STRING
ElapsedTime = Annotated[DecimalValue, create_decimal_validator(ELAPSED_PATTERN)]


def check_supersedes(record: "Annotation | Assessment") -> None:
    if record.id in (record.supersedes or ()):
        raise ValueError("A record cannot supersede itself")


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


@dataclass(
    frozen=True, kw_only=True,
    config=ConfigDict(**DATACLASS_CONFIG, json_schema_extra={
        "not": {"required": ["run_id", "review_id"]},
        "dependentRequired": {"score": ["run_id"]},
    }),
)
class Annotation:
    """A detection is an annotation that names a run."""

    id: Identifier = Field(description="The UUID of the annotation.")
    recording_id: Identifier = Field(description="The UUID of the recording.")
    segment: OptionalValue[Segment] = optional_field(
        "The part of the recording. Without it, the annotation refers to the recording."
    )
    concept: ConceptReference = Field(description="The concept that was identified.")
    run_id: OptionalValue[Identifier] = optional_field("The UUID of the model run that produced it.")
    review_id: OptionalValue[Identifier] = optional_field("The UUID of the review that produced it.")
    score: OptionalValue[Score] = optional_field("The model's score, as supplied.")
    supersedes: OptionalValue[tuple[Identifier, ...]] = optional_field(
        "The UUIDs of earlier annotations that this one replaces."
    )

    @model_validator(mode="after")
    def check_source(self) -> Self:
        if self.run_id is not None and self.review_id is not None:
            raise ValueError("An annotation names a run or a review, never both")
        if self.score is not None and self.run_id is None:
            raise ValueError("Only an annotation from a run can have a score")
        return self

    @model_validator(mode="after")
    def supersede_only_others(self) -> Self:
        check_supersedes(self)
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ProtocolReference:
    id: Identifier = Field(description="The UUID of the review protocol.")
    version: Text = Field(description="The version that the reviewer used.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ExaminedAudio:
    audio_resource_id: Identifier = Field(description="The UUID of the audio resource.")
    start_seconds: OptionalValue[ElapsedTime] = optional_field(
        "Elapsed time from the start of the recording."
    )
    end_seconds: OptionalValue[ElapsedTime] = optional_field(
        "Elapsed time from the start of the recording. It is later than the start."
    )

    @model_validator(mode="after")
    def end_after_start(self) -> Self:
        known = self.start_seconds is not None and self.end_seconds is not None
        if known and self.end_seconds <= self.start_seconds:
            raise ValueError("Examined audio ends after it starts")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Review:
    id: Identifier = Field(description="The UUID of the review.")
    protocol: OptionalValue[ProtocolReference] = optional_field("The form or workflow used.")
    reviewer_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the person who reviewed the audio."
    )
    acting_for: OptionalValue[Identifier] = optional_field(
        "The UUID of the group that the person acted for."
    )
    reviewed_at: OptionalValue[Timestamp] = optional_field("When the reviewer submitted the answers.")
    audio_examined: OptionalValue[tuple[ExaminedAudio, ...]] = optional_field(
        "The audio that the reviewer is known to have inspected."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Assessment:
    id: Identifier = Field(description="The UUID of the assessment.")
    assessed_annotation_id: Identifier = Field(
        description="The UUID of the annotation that the reviewer assessed."
    )
    judgement: Literal["agree", "disagree", "uncertain"] = Field(
        description="Whether the reviewer considers the annotation correct."
    )
    review_id: OptionalValue[Identifier] = optional_field("The UUID of the review that produced it.")
    supersedes: OptionalValue[tuple[Identifier, ...]] = optional_field(
        "The UUIDs of earlier assessments that this one replaces."
    )

    @model_validator(mode="after")
    def supersede_only_others(self) -> Self:
        check_supersedes(self)
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Retraction:
    id: Identifier = Field(description="The UUID of the retraction.")
    retracted_id: Identifier = Field(
        description="The UUID of the annotation or assessment that the contributor no longer stands by."
    )
    retracted_by: OptionalValue[Identifier] = optional_field("The UUID of the person who retracted it.")
    retracted_at: OptionalValue[Timestamp] = optional_field("When the person retracted it.")
    reason: OptionalValue[Text] = optional_field("Why the person retracted it.")
