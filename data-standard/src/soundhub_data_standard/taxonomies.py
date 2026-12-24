from typing import Annotated, Self

from pydantic import Field, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .primitives import Identifier, Text


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Label:
    text: Text = Field(description="A name or expression that refers to the concept.")
    type: OptionalValue[Text] = optional_field("The type of label, such as scientific or common.")
    language: OptionalValue[Text] = optional_field("The language of the label.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ExternalIdentifier:
    source: Text = Field(description="The external source, such as GBIF or eBird.")
    kind: Text = Field(description="What the identifier is, such as taxon key or species code.")
    kind_definition: OptionalValue[Text] = optional_field(
        "The web address of the source's own definition of this kind."
    )
    version: OptionalValue[Text] = optional_field(
        "The list or version of the source, if it has more than one."
    )
    identifier: Text = Field(description="The identifier of the entry, as the source writes it.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Concept:
    id: Identifier = Field(description="The UUID of the concept.")
    labels: Annotated[tuple[Label, ...], Field(min_length=1)] = Field(
        description="The labels of the concept. A label alone does not identify it."
    )
    external_identifiers: OptionalValue[tuple[ExternalIdentifier, ...]] = optional_field(
        "Related entries in external sources. They do not establish equivalence."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class ConceptReference:
    taxonomy_id: Identifier = Field(description="The UUID of the taxonomy.")
    taxonomy_version: Text = Field(description="The version that gives the concept its meaning.")
    concept_id: Identifier = Field(description="The UUID of the concept in that version.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class TaxonomyVersion:
    id: Identifier = Field(description="The UUID of the taxonomy. It is the same in every version.")
    version: Text = Field(description="The version. No two versions of a taxonomy share it.")
    name: OptionalValue[Text] = optional_field("A label for the taxonomy.")
    prepared_by: OptionalValue[Text] = optional_field("Who prepared this version.")
    concepts: Annotated[tuple[Concept, ...], Field(min_length=1)] = Field(
        description="The concepts in this version. Each appears once."
    )

    @model_validator(mode="after")
    def reject_repeated_concepts(self) -> Self:
        if len({concept.id for concept in self.concepts}) < len(self.concepts):
            raise ValueError("A concept appears once in a taxonomy version")
        return self
