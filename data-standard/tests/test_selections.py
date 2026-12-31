import json
import re
from dataclasses import replace
from pathlib import Path

import pytest
from pydantic import TypeAdapter, ValidationError

from soundhub_data_standard import (
    ANNOTATION_FIELDS,
    Annotation,
    Assessment,
    AudioResource,
    Dataset,
    ModelRun,
    Recording,
    Selection,
    SelectionItem,
    TaxonomyVersion,
    find_broken_links,
)

DOCUMENT = Path(__file__).resolve().parents[1] / "docs/selections.md"
FROGS, POND = [
    json.loads(block) for block in re.findall(r"```json\n(.*?)```", DOCUMENT.read_text(), re.S)
]
FROG = FROGS["items"][0]
(WINDOW,) = POND["items"]
SELECTION = TypeAdapter(Selection)


@pytest.mark.parametrize("data", [FROGS, POND])
def test_a_selection_survives_json_unchanged(data, validators):
    validators["selections"].validate(data)
    assert json.loads(SELECTION.dump_json(SELECTION.validate_json(json.dumps(data)))) == data


@pytest.mark.parametrize("items", [
    [],
    [{}],
    [FROG | {"recording_id": WINDOW["recording_id"]}],
    [FROG | {"segment": WINDOW["segment"]}],
])
def test_python_and_the_schema_reject_the_same_selections(items, validators):
    data = FROGS | {"items": items}
    assert not validators["selections"].is_valid(data)
    with pytest.raises(ValidationError):
        SELECTION.validate_json(json.dumps(data))


@pytest.mark.parametrize("item", [FROG, WINDOW])
def test_an_item_appears_once(item):
    # Otherwise nobody could tell which of the two an answer is about.
    with pytest.raises(ValidationError, match="appears once"):
        SELECTION.validate_python(FROGS | {"items": [item, item]})


OWLS = json.loads((Path(__file__).parent / "owl-history/first-review.json").read_text())
KINDS = {
    "datasets": Dataset,
    "recordings": Recording,
    "audio_resources": AudioResource,
    "taxonomy_versions": TaxonomyVersion,
    "model_runs": ModelRun,
}
OTHERS = [TypeAdapter(kind).validate_python(data) for name, kind in KINDS.items() for data in OWLS[name]]
SPOTTED, GREAT_HORNED, BARRED = [
    TypeAdapter(Annotation).validate_python(data) for data in OWLS["annotations"]
]
(DISAGREE,) = [TypeAdapter(Assessment).validate_python(data) for data in OWLS["assessments"]]
ABSENT = "0b9d2c4e-7a15-4f3b-8c60-5e1f9a7d3b28"
REVIEW_ID = "134909a5-9644-441b-b9e4-1e106fdeb24e"
SPOTTED_ITEM = SelectionItem(annotation_id=SPOTTED.id)
WINDOW_ITEM = SelectionItem(recording_id=SPOTTED.recording_id)
ELSEWHERE = Recording(
    id="4e8223db-f03f-45c6-9391-af6b333e6571", source_dataset_id=OWLS["datasets"][0]["id"]
)
MOVED = replace(GREAT_HORNED, run_id=None, score=None, recording_id=ELSEWHERE.id)
FURTHER_SPECIES = replace(BARRED, id="5b7d9f1a-3c5e-4a7b-8d9f-1b3c5d7e9f14", in_place_of=None)


def find_problems(item, answer):
    """Return the broken links after the answer is given in a review of one item."""
    review = Selection(id=REVIEW_ID, items=(item,))
    answer = replace(answer, selection_id=review.id)
    others = [record for record in (SPOTTED, BARRED, MOVED) if record.id != answer.id]
    links = find_broken_links([*OTHERS, ELSEWHERE, *others, review, answer])
    assert all(link.record in (review, answer) for link in links)
    return [(link.field, str(link.target)) for link in links]


@pytest.mark.parametrize(("item", "answer"), [
    (SPOTTED_ITEM, DISAGREE),
    (SPOTTED_ITEM, BARRED),
    (SPOTTED_ITEM, FURTHER_SPECIES),
    (WINDOW_ITEM, DISAGREE),
    (WINDOW_ITEM, FURTHER_SPECIES),
    # A second review corrects Barred Owl, which was offered in place of Spotted Owl.
    (SelectionItem(annotation_id=BARRED.id),
     replace(FURTHER_SPECIES, in_place_of=SPOTTED.id, supersedes=(BARRED.id,))),
])
def test_an_answer_about_an_item_of_its_selection_is_not_reported(item, answer):
    assert find_problems(item, answer) == []


@pytest.mark.parametrize(("item", "answer"), [
    (SelectionItem(annotation_id=MOVED.id), DISAGREE),
    (SelectionItem(annotation_id=MOVED.id), BARRED),
    (SPOTTED_ITEM, replace(FURTHER_SPECIES, recording_id=ELSEWHERE.id)),
    (WINDOW_ITEM, replace(FURTHER_SPECIES, recording_id=ELSEWHERE.id)),
    (WINDOW_ITEM, replace(DISAGREE, assessed_annotation_id=MOVED.id)),
])
def test_an_answer_about_nothing_in_its_selection_is_reported(item, answer):
    assert find_problems(item, answer) == [("selection_id", REVIEW_ID)]


def test_an_absent_selection_or_annotation_is_reported():
    review = Selection(id=REVIEW_ID, items=(SelectionItem(annotation_id=ABSENT),))
    (link,) = find_broken_links([review])
    assert (link.field, str(link.target)) == ("annotation_id", ABSENT)
    answer = replace(DISAGREE, selection_id=REVIEW_ID)
    (link,) = find_broken_links([*OTHERS, SPOTTED, answer])
    assert (link.field, str(link.target)) == ("selection_id", REVIEW_ID)


def test_the_selection_of_an_answer_needs_its_own_permission():
    names = {name for name, kinds in ANNOTATION_FIELDS.items() for properties in kinds.values()
             if "selection_id" in properties}
    assert names == {"selection"}
