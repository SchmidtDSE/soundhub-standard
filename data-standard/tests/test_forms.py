import json
import re
from copy import deepcopy
from dataclasses import replace
from pathlib import Path

import pytest
from pydantic import TypeAdapter, ValidationError

from soundhub_data_standard import Annotation, Assessment, Form, TaxonomyVersion, find_broken_links

DOCUMENT = Path(__file__).resolve().parents[1] / "docs/forms.md"
(VERSION_2,) = [
    json.loads(block) for block in re.findall(r"```json\n(.*?)```", DOCUMENT.read_text(), re.S)
]
JUDGEMENT, CONCEPT = VERSION_2["questions"]
OTHER_SPECIES = {
    "key": "others",
    "text": "Which other species do you hear?",
    "records": "concept",
    "required": False,
    "taxonomy_id": "82479fc1-dfd7-45d5-8e56-5a19bf82775a",
    "taxonomy_version": "2.4",
}
FORM = TypeAdapter(Form)


def ask(*questions):
    return VERSION_2 | {"questions": list(questions)}


def without(data, name):
    return {key: value for key, value in data.items() if key != name}


@pytest.mark.parametrize("data", [
    VERSION_2,
    # Two questions of each kind, and a species question that assesses nothing.
    ask(JUDGEMENT, CONCEPT, JUDGEMENT | {"key": "clear", "text": "Is it clear?"}, OTHER_SPECIES),
])
def test_a_form_survives_json_unchanged(data, validators):
    validators["forms"].validate(data)
    assert json.loads(FORM.dump_json(FORM.validate_json(json.dumps(data)))) == data


@pytest.mark.parametrize("questions", [
    [],
    [without(JUDGEMENT, "answers"), CONCEPT],
    [JUDGEMENT | {"answers": []}],
    [JUDGEMENT | {"answers": [{"value": "incorrect", "text": "Incorrect"}]}],
    [JUDGEMENT, without(CONCEPT, "taxonomy_of")],
    [JUDGEMENT, CONCEPT | {"answers": JUDGEMENT["answers"]}],
    [without(OTHER_SPECIES, "taxonomy_version")],
    [without(OTHER_SPECIES, "taxonomy_id")],
    [OTHER_SPECIES | {"taxonomy_of": "assessed_annotation"}],
    [without(OTHER_SPECIES, "taxonomy_version") | {"taxonomy_of": "assessed_annotation"}],
    [JUDGEMENT | {"required": "true"}],
])
def test_python_and_the_schema_reject_the_same_forms(questions, validators):
    data = ask(*questions)
    assert not validators["forms"].is_valid(data)
    with pytest.raises(ValidationError):
        FORM.validate_json(json.dumps(data))


ONLY_AGREE = JUDGEMENT | {"answers": JUDGEMENT["answers"][:1]}
UNCONDITIONAL = without(CONCEPT, "ask_when")


@pytest.mark.parametrize(("questions", "problem"), [
    ([JUDGEMENT, UNCONDITIONAL | {"key": "correct"}], "different key"),
    ([JUDGEMENT | {"answers": JUDGEMENT["answers"][:1] * 2}], "offers each answer once"),
    ([CONCEPT, JUDGEMENT], "earlier question"),
    ([JUDGEMENT, CONCEPT | {"ask_when": {"question": "other", "answer": "disagree"}}],
     "earlier question"),
    ([ONLY_AGREE, CONCEPT], "does not offer"),
    # The first question has no fixed answers, so nothing can depend on one.
    ([UNCONDITIONAL, JUDGEMENT | {"ask_when": {"question": "replacement", "answer": "disagree"}}],
     "does not offer"),
])
def test_python_rejects_what_a_form_schema_cannot_express(questions, problem):
    with pytest.raises(ValidationError, match=problem):
        FORM.validate_python(ask(*questions))


def test_versions_of_one_form_are_not_conflicts():
    second = FORM.validate_python(VERSION_2)
    first = FORM.validate_python(VERSION_2 | {"version": "1"})
    assert find_broken_links([first, second]) == []
    changed = deepcopy(VERSION_2)
    changed["questions"][0]["text"] = "Is it an owl?"
    (link,) = find_broken_links([second, FORM.validate_python(changed)])
    assert (link.field, link.target) == ("id", second.id)


def test_a_fixed_taxonomy_that_is_absent_is_reported():
    form = FORM.validate_python(ask(OTHER_SPECIES))
    taxonomy = TaxonomyVersion(
        id=OTHER_SPECIES["taxonomy_id"], version="2.4", name="Owls",
        concepts=[{"id": "317392b4-74ac-40bf-a4da-d63ef43b8e47", "labels": [{"text": "Owl"}]}],
    )
    assert find_broken_links([form, taxonomy]) == []
    for others in ([], [replace(taxonomy, version="2.5")]):
        (link,) = find_broken_links([form, *others])
        assert (link.record, link.field, link.target) == (form, "taxonomy_id", taxonomy.id)


@pytest.mark.parametrize(("question", "broken"), [
    ("correct", False), (None, False), ("replacement", True), ("other", True),
])
def test_an_answer_that_does_not_fit_its_question_is_reported(question, broken):
    form = FORM.validate_python(VERSION_2)
    protocol = {"id": form.id, "version": form.version, "question": question}
    owl = Annotation(
        id="00bb6d28-9199-4c09-97c0-a089378249fa",
        recording_id="3a84e217-6e82-4c90-a154-99e328dc461b",
        concept={
            "taxonomy_id": OTHER_SPECIES["taxonomy_id"], "taxonomy_version": "2.4",
            "concept_id": "317392b4-74ac-40bf-a4da-d63ef43b8e47",
        },
    )
    answer = Assessment(
        id="e1c4f580-5f15-45e5-8c35-61e401e788fe", assessed_annotation_id=owl.id,
        judgement="disagree", protocol=protocol,
    )

    def find_protocol_problems(*records):
        links = find_broken_links([owl, answer, *records])
        return [(link.record, link.target) for link in links if link.field == "protocol"]

    assert find_protocol_problems(form) == ([(answer, form.id)] if broken else [])
    # A protocol can be a workflow, so an absent form is not a problem.
    assert find_protocol_problems(replace(form, version="3")) == []
