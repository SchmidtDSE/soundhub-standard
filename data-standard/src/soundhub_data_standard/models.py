from typing import Annotated, Self

from pydantic import ConfigDict, Field, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, Frozen, OptionalValue, optional_field
from .primitives import Identifier, PositiveCount, Score, Text
from .timestamps import Timestamp


@dataclass(
    frozen=True, kw_only=True,
    config=ConfigDict(**DATACLASS_CONFIG, json_schema_extra={"minProperties": 1}),
)
class DetectionRule:
    """A score must meet every limit given."""

    minimum_score: OptionalValue[Score] = optional_field("The lowest score that the run accepted.")
    highest_scores_per_window: OptionalValue[PositiveCount] = optional_field(
        "How many of the highest scores in each window the run considered."
    )

    @model_validator(mode="after")
    def require_a_limit(self) -> Self:
        if self.minimum_score is None and self.highest_scores_per_window is None:
            raise ValueError("Supply a limit, or omit the rule")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class RunInput:
    recording_id: Identifier = Field(description="The UUID of a recording that the model processed.")
    audio_resource_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the audio resource that the model processed."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ModelRun:
    id: Identifier = Field(description="The UUID of the run.")
    model_name: OptionalValue[Text] = optional_field("The name of the model, such as BirdNET.")
    model_version: OptionalValue[Text] = optional_field("The version of the model, such as 2.4.")
    settings: OptionalValue[Frozen[Text, Text]] = optional_field(
        "The known settings that can change the scores or segments, by the names that the software uses."
    )
    taxonomy_id: Identifier = Field(
        description="The UUID of the taxonomy that defines the model's output classes."
    )
    taxonomy_version: Text = Field(description="The version of that taxonomy.")
    rule: OptionalValue[DetectionRule] = optional_field(
        "How the run selected detections from the scores."
    )
    started_at: OptionalValue[Timestamp] = optional_field("When the run started.")
    inputs: Annotated[tuple[RunInput, ...], Field(min_length=1)] = Field(
        description="Recordings that the model finished processing. Each appears once. "
        "The list can be partial."
    )

    @model_validator(mode="after")
    def reject_repeated_recordings(self) -> Self:
        if len({item.recording_id for item in self.inputs}) < len(self.inputs):
            raise ValueError("A recording appears once in a run")
        return self
