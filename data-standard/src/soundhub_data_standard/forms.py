from typing import Annotated, Literal, Self

from pydantic import ConfigDict, Field, StrictBool, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .annotations import Judgement
from .primitives import Identifier, Text


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class AskWhen:
    question: Text = Field(description="The key of an earlier question.")
    answer: Text = Field(description="The value of the answer to it that leads to this question.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Answer:
    value: Judgement = Field(description="The judgement that the assessment records.")
    text: Text = Field(description="The exact wording that the reviewer saw.")


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class _Question:
    """The properties that every kind of question shares."""

    key: Text = Field(description="A short name, unique in the form.")
    text: Text = Field(description="The exact wording that the reviewer saw.")
    required: StrictBool = Field(description="Whether the reviewer must answer when asked.")
    ask_when: OptionalValue[AskWhen] = optional_field(
        "When to ask this question. Without it, the question is always asked."
    )


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class JudgementQuestion(_Question):
    records: Literal["judgement"] = Field(description="An answer creates an assessment.")
    answers: tuple[Answer, ...] = Field(
        min_length=1, description="The answers that the reviewer can choose, in the order shown."
    )

    @model_validator(mode="after")
    def offer_each_answer_once(self) -> Self:
        if len({answer.value for answer in self.answers}) < len(self.answers):
            raise ValueError("A question offers each answer once")
        return self


@dataclass(
    frozen=True, kw_only=True,
    config=ConfigDict(**DATACLASS_CONFIG, json_schema_extra={
        "dependentRequired": {
            "taxonomy_id": ["taxonomy_version"], "taxonomy_version": ["taxonomy_id"]
        },
        "oneOf": [{"required": ["taxonomy_of"]}, {"required": ["taxonomy_id"]}],
    }),
)
class ConceptQuestion(_Question):
    records: Literal["concept"] = Field(description="An answer creates an annotation.")
    taxonomy_of: OptionalValue[Literal["assessed_annotation"]] = optional_field(
        "The reviewer chooses from the taxonomy version of the assessed annotation."
    )
    taxonomy_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the taxonomy that the reviewer chooses from."
    )
    taxonomy_version: OptionalValue[Text] = optional_field("The version of that taxonomy.")
    offered_in_place_of: OptionalValue[Literal["assessed_annotation"]] = optional_field(
        "The reviewer offers the new annotation in place of the assessed one. "
        "Without it, the new annotation replaces nothing."
    )

    @model_validator(mode="after")
    def choose_from_one_taxonomy(self) -> Self:
        if (self.taxonomy_id is None) != (self.taxonomy_version is None):
            raise ValueError("Supply taxonomy_id and taxonomy_version together")
        if (self.taxonomy_of is None) == (self.taxonomy_id is None):
            raise ValueError("Supply either taxonomy_of or a taxonomy version")
        return self


def remove_discriminator(schema: dict) -> None:
    # This is an OpenAPI keyword. Strict JSON Schema validators refuse it.
    del schema["discriminator"]


Question = Annotated[
    JudgementQuestion | ConceptQuestion,
    Field(discriminator="records", json_schema_extra=remove_discriminator),
]


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Form:
    id: Identifier = Field(description="The UUID of the form. It is the same in every version.")
    version: Text = Field(description="The version of the form.")
    questions: tuple[Question, ...] = Field(
        min_length=1, description="The questions, in the order asked."
    )

    @model_validator(mode="after")
    def tell_questions_apart(self) -> Self:
        if len({question.key for question in self.questions}) < len(self.questions):
            raise ValueError("Each question in a form has a different key")
        return self

    @model_validator(mode="after")
    def depend_on_earlier_answers(self) -> Self:
        offered = {}
        for question in self.questions:
            condition = question.ask_when
            if condition is not None:
                if condition.question not in offered:
                    raise ValueError("ask_when names an earlier question")
                if condition.answer not in offered[condition.question]:
                    raise ValueError("ask_when names an answer that its question does not offer")
            answers = question.answers if isinstance(question, JudgementQuestion) else ()
            offered[question.key] = {answer.value for answer in answers}
        return self
