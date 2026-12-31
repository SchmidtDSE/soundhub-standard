import json
from dataclasses import fields, replace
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
    Retraction,
    TaxonomyVersion,
    find_broken_links,
    find_standing,
)
from soundhub_data_standard.links import REFERENCES

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "tests/owl-history"
SCHEMAS = ROOT / "schemas"
KINDS = {
    "datasets": Dataset,
    "recordings": Recording,
    "audio_resources": AudioResource,
    "taxonomy_versions": TaxonomyVersion,
    "model_runs": ModelRun,
    "annotations": Annotation,
    "assessments": Assessment,
    "retractions": Retraction,
}
SPOTTED_OWL = "00bb6d28-9199-4c09-97c0-a089378249fa"
GREAT_HORNED_OWL = "20cbb351-0089-4559-83ae-87ede50a7c9d"
BARRED_OWL = "f099ef01-12cf-4962-95b2-9faf8e82b225"
DISAGREE = "e1c4f580-5f15-45e5-8c35-61e401e788fe"
UNCERTAIN = "7c2f5c87-eadf-4452-8918-d5cdbc6e4668"
SECOND_RUN_OWL = "b2f9ed50-9a33-424b-a7e2-aa65c07107ff"
DATASET = "8f129c74-2b48-4319-987f-ded7c7b25a42"
RECORDING = "3a84e217-6e82-4c90-a154-99e328dc461b"
AUDIO = "c1f5e0a7-3d42-4b86-9a17-6e2d8b4f0c15"
TAXONOMY = "82479fc1-dfd7-45d5-8e56-5a19bf82775a"
FIRST_RUN = "86f099e3-a0fa-4cae-8f1b-41101d1cfc84"
# No record in the example has this identifier.
OTHER_ID = "0b9d2c4e-7a15-4f3b-8c60-5e1f9a7d3b28"


def read_json(*names):
    """Return the kind and JSON object of every record in the named files."""
    return [
        (kind, data)
        for name in names
        for kind, objects in json.loads((EXAMPLE / f"{name}.json").read_text()).items()
        for data in objects
    ]


def read_records(*names):
    return [TypeAdapter(KINDS[kind]).validate_python(data) for kind, data in read_json(*names)]


def of_kind(records, kind):
    return [record for record in records if isinstance(record, kind)]


def standing(records):
    kinds = (Annotation, Assessment, Retraction)
    return {str(identifier) for identifier in find_standing(*(of_kind(records, kind) for kind in kinds))}


@pytest.mark.parametrize(("names", "expected"), [
    (["first-review"], {SPOTTED_OWL, GREAT_HORNED_OWL, DISAGREE, BARRED_OWL}),
    (["first-review", "history-a"], {SPOTTED_OWL, GREAT_HORNED_OWL, UNCERTAIN}),
    (["first-review", "history-b"], {SPOTTED_OWL, GREAT_HORNED_OWL, DISAGREE}),
    (["first-review", "second-run"],
     {SPOTTED_OWL, GREAT_HORNED_OWL, DISAGREE, BARRED_OWL, SECOND_RUN_OWL}),
])
def test_each_history_gives_the_agreed_conclusions(names, expected):
    records = read_records(*names)
    assert standing(records) == expected
    assert find_broken_links(records) == []


def test_retracting_a_later_record_does_not_restore_the_earlier_one():
    records = read_records("first-review", "history-a")
    retraction = Retraction(id="692bf4ee-ed4f-4b88-ae81-e7cbb7f842e1", retracted_id=UNCERTAIN)
    assert standing([*records, retraction]) == {SPOTTED_OWL, GREAT_HORNED_OWL}


@pytest.mark.parametrize("name", ["first-review", "history-a", "history-b", "second-run"])
def test_every_record_survives_json_unchanged(name, validators):
    for kind, data in read_json(name):
        adapter = TypeAdapter(KINDS[kind])
        assert json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data)))) == data
        validators[kind].validate(data)


def example(kind, index=0):
    return [data for name, data in read_json("first-review") if name == kind][index]


@pytest.mark.parametrize("name", ["model_name", "model_version"])
def test_a_run_can_have_an_unknown_model(name, validators):
    data = {key: value for key, value in example("model_runs").items() if key != name}
    validators["model_runs"].validate(data)
    adapter = TypeAdapter(ModelRun)
    assert json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data)))) == data


def test_scores_and_segments_keep_their_precision():
    data = example("annotations") | {
        "score": "-0.9480", "segment": {"start_seconds": "0", "end_seconds": "15.000000"}
    }
    adapter = TypeAdapter(Annotation)
    assert json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data)))) == data


def test_an_answer_keeps_its_question_and_each_method_of_examining_audio(validators):
    protocol = example("assessments")["protocol"] | {"question": "correct"}
    data = example("assessments") | {"protocol": protocol, "audio_examined": [
        {"audio_resource_id": AUDIO, "start_seconds": "9.0", "end_seconds": "18.0",
         "method": "spectrogram"},
        {"audio_resource_id": AUDIO, "start_seconds": "12.0", "end_seconds": "15.0",
         "method": "listening"},
    ]}
    validators["assessments"].validate(data)
    adapter = TypeAdapter(Assessment)
    assert json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data)))) == data


@pytest.mark.parametrize(("kind", "changes"), [
    ("annotations", {"run_id": ...}),
    ("annotations", {"concept": ...}),
    ("annotations", {"score": 0.948}),
    ("annotations", {"score": "9.48e-1"}),
    ("annotations", {"segment": {"start_seconds": "-1", "end_seconds": "15"}}),
    ("annotations", {"segment": {"start_seconds": "12", "end_seconds": "15.0000001"}}),
    ("assessments", {"judgement": "incorrect"}),
    ("assessments", {"audio_examined": [{"audio_resource_id": AUDIO, "method": "played"}]}),
    ("model_runs", {"rule": {}}),
    ("model_runs", {"model_version": None}),
    ("model_runs", {"model_version": ""}),
    ("model_runs", {"inputs": []}),
    ("model_runs", {"settings": {"window_overlap": 0.0}}),
    ("taxonomy_versions", {"concepts": []}),
    ("taxonomy_versions", {"concepts": [{"id": OTHER_ID, "labels": []}]}),
    ("taxonomy_versions", {"concepts": [{
        "id": OTHER_ID,
        "labels": [{"text": "Barred Owl"}],
        "external_identifiers": [{"source": "GBIF", "kind": "taxon key", "identifier": 2497541}],
    }]}),
    ("taxonomy_versions", {"concepts": [{
        "id": OTHER_ID,
        "labels": [{"text": "Barred Owl"}],
        "external_identifiers": [{"source": "GBIF", "identifier": "2497541"}],
    }]}),
])
def test_python_and_the_schema_reject_the_same_records(kind, changes, validators):
    data = {name: value for name, value in (example(kind) | changes).items() if value is not ...}
    assert not validators[kind].is_valid(data)
    with pytest.raises(ValidationError):
        TypeAdapter(KINDS[kind]).validate_json(json.dumps(data))


@pytest.mark.parametrize(("kind", "changes"), [
    ("annotations", {"segment": {"start_seconds": "15.0", "end_seconds": "15"}}),
    ("annotations", {"supersedes": [SPOTTED_OWL]}),
    ("assessments", {"supersedes": [DISAGREE]}),
    ("annotations", {"in_place_of": SPOTTED_OWL}),
    ("assessments", {"audio_examined": [
        {"audio_resource_id": AUDIO, "start_seconds": "10.0", "end_seconds": "10"}
    ]}),
    ("taxonomy_versions", {"concepts": [{"id": OTHER_ID, "labels": [{"text": "Owl"}]}] * 2}),
    ("model_runs", {"inputs": [
        {"recording_id": RECORDING, "audio_resource_id": AUDIO}, {"recording_id": RECORDING}
    ]}),
])
def test_python_rejects_what_a_schema_cannot_express(kind, changes):
    with pytest.raises(ValidationError):
        TypeAdapter(KINDS[kind]).validate_python(example(kind) | changes)


@pytest.mark.parametrize("name", [
    "protocol", "created_by", "acting_for", "created_at", "audio_examined", "selection_id",
])
def test_a_detection_has_no_reviewer(name, validators):
    reviewed = example("annotations", 2) | {"selection_id": OTHER_ID}
    data = example("annotations") | {name: reviewed[name]}
    assert not validators["annotations"].is_valid(data)
    with pytest.raises(ValidationError):
        TypeAdapter(Annotation).validate_json(json.dumps(data))


def test_an_annotation_can_cover_a_whole_recording_from_an_unknown_source(validators):
    data = {name: example("annotations")[name] for name in ("id", "recording_id", "concept")}
    validators["annotations"].validate(data)
    adapter = TypeAdapter(Annotation)
    assert json.loads(adapter.dump_json(adapter.validate_json(json.dumps(data)))) == data


@pytest.mark.parametrize(("missing", "names"), [
    (DATASET, {"source_dataset_id"}),
    (RECORDING, {"recording_id"}),
    (AUDIO, {"audio_resource_id"}),
    (TAXONOMY, {"taxonomy_id"}),
    (FIRST_RUN, {"run_id"}),
    (SPOTTED_OWL, {"assessed_annotation_id", "in_place_of"}),
    (BARRED_OWL, {"retracted_id"}),
    (DISAGREE, {"supersedes"}),
])
def test_every_reference_to_a_missing_record_is_reported(missing, names):
    data = [data for _, data in read_json("first-review", "history-a") if data["id"] != missing]
    referring = {item["id"] for item in data if f'"{missing}"' in json.dumps(item)}
    records = [
        record for record in read_records("first-review", "history-a") if str(record.id) != missing
    ]
    links = find_broken_links(records)
    assert {(link.field, str(link.target)) for link in links} == {(name, missing) for name in names}
    assert {str(link.record.id) for link in links} == referring


@pytest.mark.parametrize(("kind", "changes", "field", "target"), [
    ("assessments", {"assessed_annotation_id": FIRST_RUN}, "assessed_annotation_id", FIRST_RUN),
    ("assessments", {"supersedes": [SPOTTED_OWL]}, "supersedes", SPOTTED_OWL),
    ("annotations", {"supersedes": [DISAGREE]}, "supersedes", DISAGREE),
    ("annotations", {"in_place_of": DISAGREE}, "in_place_of", DISAGREE),
    ("annotations", {
        "run_id": ..., "score": ...,
        "concept": example("annotations")["concept"] | {"taxonomy_version": "2.5"},
    }, "taxonomy_id", TAXONOMY),
    ("annotations", {"concept": example("annotations")["concept"] | {"concept_id": OTHER_ID}},
     "concept_id", OTHER_ID),
])
def test_a_link_to_the_wrong_record_is_reported(kind, changes, field, target):
    data = {name: value for name, value in (example(kind) | changes).items() if value is not ...}
    changed = TypeAdapter(KINDS[kind]).validate_python(data)
    others = [record for record in read_records("first-review") if record.id != changed.id]
    (link,) = find_broken_links([*others, changed])
    assert (link.record, link.field, str(link.target)) == (changed, field, target)


@pytest.mark.parametrize(("target", "broken"), [
    (SPOTTED_OWL, []), (DISAGREE, []), (FIRST_RUN, [("retracted_id", FIRST_RUN)]),
])
def test_a_retraction_can_name_only_an_annotation_or_assessment(target, broken):
    retraction = Retraction(id=OTHER_ID, retracted_id=target)
    links = find_broken_links([*read_records("first-review"), retraction])
    assert [(link.field, str(link.target)) for link in links] == broken


def test_an_annotation_offered_in_place_of_one_in_another_recording_is_reported():
    records = read_records("first-review")
    elsewhere = Recording(id=OTHER_ID, source_dataset_id=DATASET)
    moved = replace(of_kind(records, Annotation)[2], recording_id=elsewhere.id)
    others = [record for record in records if record.id != moved.id]
    (link,) = find_broken_links([*others, elsewhere, moved])
    assert (link.record, link.field, str(link.target)) == (moved, "in_place_of", SPOTTED_OWL)


def test_a_detection_on_a_recording_that_its_run_does_not_list_is_reported():
    records = read_records("first-review")
    unlisted = Recording(id=OTHER_ID, source_dataset_id=DATASET)
    # Nothing is offered in place of the Great Horned Owl, so only its run can disagree.
    moved = replace(of_kind(records, Annotation)[1], recording_id=unlisted.id)
    others = [record for record in records if record.id != moved.id]
    (link,) = find_broken_links([*others, unlisted, moved])
    assert (link.record, link.field, str(link.target)) == (moved, "recording_id", OTHER_ID)


@pytest.mark.parametrize("changes", [{"version": "2.5"}, {"id": OTHER_ID}])
def test_a_detection_with_another_taxonomy_version_than_its_run_is_reported(changes):
    records = read_records("first-review")
    (taxonomy,) = of_kind(records, TaxonomyVersion)
    other = replace(taxonomy, **changes)
    owl = of_kind(records, Annotation)[0]
    concept = replace(owl.concept, taxonomy_id=other.id, taxonomy_version=other.version)
    changed = replace(owl, concept=concept)
    others = [record for record in records if record.id != changed.id]
    (link,) = find_broken_links([*others, other, changed])
    assert (link.record, link.field, link.target) == (changed, "taxonomy_id", other.id)


def test_different_records_with_one_identifier_are_reported_in_any_order():
    records = read_records("first-review")
    owl = of_kind(records, Annotation)[0]
    (taxonomy,) = of_kind(records, TaxonomyVersion)
    for conflicting in [
        replace(owl, score=None),
        Dataset(id=owl.id),
        replace(taxonomy, concepts=taxonomy.concepts[:1]),
        Dataset(id=taxonomy.id),
    ]:
        for combined in ([*records, conflicting], [conflicting, *records]):
            (link,) = find_broken_links(combined)
            assert (link.field, link.target) == ("id", conflicting.id)


def test_repeated_records_and_new_taxonomy_versions_are_not_conflicts():
    records = read_records("first-review")
    (taxonomy,) = of_kind(records, TaxonomyVersion)
    newer = replace(taxonomy, version="2.5", concepts=taxonomy.concepts[:1])
    assert find_broken_links([*records, *read_records("first-review"), newer]) == []


def test_a_loop_of_superseding_records_is_reported():
    records = read_records("first-review")
    first, second, third = of_kind(records, Annotation)
    others = [record for record in records if not isinstance(record, Annotation)]
    loop = [
        replace(first, supersedes=[second.id]),
        replace(second, supersedes=[third.id]),
        replace(third, supersedes=[first.id]),
    ]
    # This annotation leads to the loop but is not part of it.
    outside = replace(first, id=OTHER_ID, supersedes=[first.id])
    links = find_broken_links([*others, outside, *loop])
    assert [link.record for link in links] == loop


def test_a_record_cannot_supersede_another_kind():
    records = read_records("first-review")
    (assessment,) = of_kind(records, Assessment)
    owl = of_kind(records, Annotation)[0]
    assert owl.id in find_standing([owl], [replace(assessment, supersedes=[owl.id])], [])
    assert assessment.id in find_standing([replace(owl, supersedes=[assessment.id])], [assessment], [])


def test_the_settings_of_a_run_cannot_change():
    (run,) = of_kind(read_records("first-review"), ModelRun)
    with pytest.raises(TypeError):
        run.settings["window_overlap"] = "0.5"


def test_equal_runs_count_once_in_a_set():
    (run,) = of_kind(read_records("first-review"), ModelRun)
    changed = replace(run, settings={"window_overlap": "0.5"})
    assert len({run, replace(run), changed}) == 2


def test_every_identifier_is_checked_or_is_a_known_exception():
    schemas = [json.loads(path.read_text()) for path in SCHEMAS.glob("*.schema.json")]
    objects = [part for schema in schemas for part in (schema, *schema.get("$defs", {}).values())]
    identifiers = {
        name
        for part in objects
        for name, definition in part.get("properties", {}).items()
        if '#/$defs/Identifier"' in json.dumps(definition)
    }
    checked_separately = {"id", "supersedes", "taxonomy_id", "concept_id"}
    without_records = {"created_by", "acting_for", "retracted_by"}
    assert identifiers == REFERENCES.keys() | checked_separately | without_records


def test_every_property_belongs_to_one_name_for_permission():
    for kind in (Annotation, Assessment, Retraction, ModelRun):
        covered = [name for records in ANNOTATION_FIELDS.values() for name in records.get(kind, ())]
        assert sorted(covered) == sorted(field.name for field in fields(kind))
