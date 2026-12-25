from collections import defaultdict
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, fields, is_dataclass
from typing import Any
from uuid import UUID

from .annotations import Annotation, Assessment
from .forms import ConceptQuestion, Form
from .models import ModelRun
from .recordings import AudioResource, Dataset, Deployment, Recording
from .taxonomies import ConceptReference, TaxonomyVersion

# The kinds of record that each field can refer to, in any record that has the field.
REFERENCES = {
    "source_dataset_id": (Dataset,),
    "deployment_id": (Deployment,),
    "recording_id": (Recording,),
    "audio_resource_id": (AudioResource,),
    "run_id": (ModelRun,),
    "in_place_of": (Annotation,),
    "assessed_annotation_id": (Annotation,),
    "retracted_id": (Annotation, Assessment),
}


@dataclass(frozen=True)
class BrokenLink:
    """A problem with an identifier in one field of a record."""

    record: Any
    field: str
    target: UUID
    problem: str

    def __str__(self) -> str:
        name = type(self.record).__name__
        return f"{name} {self.record.id}: {self.field} {self.target} {self.problem}"


def find_broken_links(records: Iterable) -> list[BrokenLink]:
    """Find references to records that are absent or of the wrong kind.

    Also find different records that share an identifier, records that supersede each other,
    annotations offered in place of one from another recording, recordings linked to a deployment of
    another dataset, detections that disagree with their run, and answers that do not fit the
    question that they name.
    """
    # Several files can repeat the same record.
    records = list(dict.fromkeys(records))
    return [
        *_find_shared_identifiers(records),
        *_find_broken_references(records),
        *_find_broken_concepts(records),
        *_find_loops(records),
        *_find_other_recordings(records),
        *_find_other_datasets(records),
        *_find_conflicts_with_runs(records),
        *_find_conflicts_with_forms(records),
    ]


def _find_shared_identifiers(records: list) -> Iterator[BrokenLink]:
    earlier = defaultdict(list)
    for record in records:
        same_id = earlier[record.id]
        if not all(_are_different_versions(record, other) for other in same_id):
            yield BrokenLink(record, "id", record.id, "also identifies a different record")
        same_id.append(record)


def _are_different_versions(record, other) -> bool:
    # Every version of a taxonomy or a form has the same identifier.
    versioned = type(record) is type(other) and isinstance(record, (TaxonomyVersion, Form))
    return versioned and record.version != other.version


def _find_broken_references(records: list) -> Iterator[BrokenLink]:
    kinds = defaultdict(set)
    for record in records:
        kinds[record.id].add(type(record))
    for record in records:
        for field, target, expected in _list_references(record):
            found = kinds.get(target, set())
            if found.isdisjoint(expected):
                names = " and ".join(sorted(kind.__name__ for kind in found))
                problem = f"identifies the wrong kind of record: {names}" if found else "is absent"
                yield BrokenLink(record, field, target, problem)


def _list_references(record) -> Iterator[tuple[str, UUID, tuple[type, ...]]]:
    """Yield the field, target and expected kinds of each reference that the record supplies."""
    for part in _list_parts(record):
        for field, expected in REFERENCES.items():
            target = getattr(part, field, None)
            if target is not None:
                yield field, target, expected
    for earlier in getattr(record, "supersedes", None) or ():
        yield "supersedes", earlier, (type(record),)


def _list_parts(value) -> Iterator:
    """Yield a record and every object nested in it."""
    if is_dataclass(value):
        yield value
        for field in fields(value):
            yield from _list_parts(getattr(value, field.name))
    elif isinstance(value, tuple):
        for item in value:
            yield from _list_parts(item)


def _find_broken_concepts(records: list) -> Iterator[BrokenLink]:
    concepts = defaultdict(set)
    for record in records:
        if isinstance(record, TaxonomyVersion):
            concepts[record.id, record.version].update(concept.id for concept in record.concepts)
    for record in records:
        for part in _list_parts(record):
            if not isinstance(part, (ModelRun, ConceptReference, ConceptQuestion)):
                continue
            # A question can use the taxonomy of the assessed annotation instead.
            if part.taxonomy_id is None:
                continue
            known = concepts.get((part.taxonomy_id, part.taxonomy_version))
            if known is None:
                problem = f"version {part.taxonomy_version} is absent"
                yield BrokenLink(record, "taxonomy_id", part.taxonomy_id, problem)
            elif isinstance(part, ConceptReference) and part.concept_id not in known:
                problem = "is absent from its taxonomy version"
                yield BrokenLink(record, "concept_id", part.concept_id, problem)


def _find_loops(records: list) -> Iterator[BrokenLink]:
    superseded = {record.id: getattr(record, "supersedes", None) or () for record in records}
    for record in records:
        for earlier in superseded[record.id]:
            if _leads_to(earlier, record.id, superseded):
                yield BrokenLink(record, "supersedes", earlier, "supersedes this record in turn")


def _leads_to(start: UUID, target: UUID, superseded: Mapping[UUID, tuple[UUID, ...]]) -> bool:
    """Say whether a chain of superseded records leads from the start to the target."""
    waiting, visited = [start], set()
    while waiting:
        current = waiting.pop()
        if current == target:
            return True
        if current not in visited:
            visited.add(current)
            waiting.extend(superseded.get(current, ()))
    return False


def _find_other_recordings(records: list) -> Iterator[BrokenLink]:
    annotations = {record.id: record for record in records if isinstance(record, Annotation)}
    for record in records:
        existing = annotations.get(getattr(record, "in_place_of", None))
        if existing is not None and existing.recording_id != record.recording_id:
            problem = "belongs to another recording"
            yield BrokenLink(record, "in_place_of", existing.id, problem)


def _find_other_datasets(records: list) -> Iterator[BrokenLink]:
    deployments = {record.id: record for record in records if isinstance(record, Deployment)}
    for record in records:
        deployment = deployments.get(getattr(record, "deployment_id", None))
        if deployment is not None and deployment.source_dataset_id != record.source_dataset_id:
            problem = "belongs to another dataset"
            yield BrokenLink(record, "deployment_id", deployment.id, problem)


def _find_conflicts_with_runs(records: list) -> Iterator[BrokenLink]:
    runs = {record.id: record for record in records if isinstance(record, ModelRun)}
    for record in records:
        run = runs.get(getattr(record, "run_id", None))
        if run is None:
            continue
        if record.recording_id not in {item.recording_id for item in run.inputs}:
            yield BrokenLink(record, "recording_id", record.recording_id, "is not listed by its run")
        concept = record.concept
        if (concept.taxonomy_id, concept.taxonomy_version) != (run.taxonomy_id, run.taxonomy_version):
            problem = f"version {concept.taxonomy_version} is not the taxonomy version of its run"
            yield BrokenLink(record, "taxonomy_id", concept.taxonomy_id, problem)


def _find_conflicts_with_forms(records: list) -> Iterator[BrokenLink]:
    # An absent form is not a problem, because a protocol can be a workflow.
    forms = {(record.id, record.version): record for record in records if isinstance(record, Form)}
    for record in records:
        protocol = getattr(record, "protocol", None)
        form = forms.get((protocol.id, protocol.version)) if protocol is not None else None
        if form is None or protocol.question is None:
            continue
        kinds = {question.key: question.records for question in form.questions}
        if protocol.question not in kinds:
            yield BrokenLink(record, "protocol", form.id, f"has no question {protocol.question}")
        elif kinds[protocol.question] != _name_kind_of_answer(record):
            problem = f"has a question {protocol.question} that creates another kind of record"
            yield BrokenLink(record, "protocol", form.id, problem)


def _name_kind_of_answer(record: Annotation | Assessment) -> str:
    return "judgement" if isinstance(record, Assessment) else "concept"
