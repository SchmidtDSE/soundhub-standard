# Correcting an owl identification

This synthetic example tests the [governance standard](../docs/governance.md). It sets no requirements.

A model finds a Spotted Owl in a recording. Jordan listens, disagrees and identifies a Barred Owl. The steward later withdraws permission to annotate, and Jordan retracts the identification.

## Who and what

| Name | What it is | Identifier |
| --- | --- | --- |
| Steward of Dataset A | The party that sets the terms | `2f0c6f6a-3f0e-4c55-8a1c-7f3b5e9d1a01` |
| Forest Survey | A group. Jordan is a member. | `b7a1d3c4-91f2-4e0b-a7d8-1c2e3f4a5b01` |
| Regional Mapping | A group. Jordan is a member. | `c8b2e4d5-02a3-4f1c-b8e9-2d3f4a5b6c02` |
| Dataset A | The dataset that the agreement covers | `8f129c74-2b48-4319-987f-ded7c7b25a42` |

Permission goes to a group. The group decides who its members are, so the agreement does not name them.

| Recording in Dataset A | Audio |
| --- | --- |
| A1 | One audio resource. A field worker says the name of the place at the start. The file header contains the coordinates. |
| A2 | None |

## Story

Dates are in 2026 and in UTC.

| Date | Event |
| --- | --- |
| 20 February | The steward issues version 1. |
| 1 March | Version 1 takes effect. |
| 1 May | The steward issues version 2, to take effect on 1 June. It would add coordinates for Forest Survey. |
| 9 May | A rule accepts a BirdNET score for A1. This creates a detection of a Spotted Owl. |
| 10 May | Jordan, acting for Forest Survey, views the detection and listens to A1. Jordan disagrees with the detection and identifies a Barred Owl. |
| 20 May | The steward issues version 3, which takes effect at once. It withdraws permission to annotate and cancels version 2. |
| 25 May | Jordan retracts the Barred Owl identification, but still disagrees with the detection. |
| 1 August | The steward issues version 4, to take effect on 1 September. |

## Terms

Each permission covers the whole of Dataset A. The basic fields are `contributed_filename`, `start_time`, `duration_seconds` and `identification`.

| Version | Issued | Takes effect | Forest Survey may | Regional Mapping may |
| --- | --- | --- | --- | --- |
| [1](owl-correction/version-1.json) | 20 February | 1 March | View the basic fields, listen and annotate | View the basic fields and coordinates |
| [2](owl-correction/version-2.json) | 1 May | Never. Version 3 cancels it. | View the basic fields and coordinates, listen and annotate | View the basic fields and coordinates |
| [3](owl-correction/version-3.json) | 20 May | 20 May | View the basic fields and listen | View the basic fields and coordinates |
| [4](owl-correction/version-4.json) | 1 August | 1 September | View durations | View the basic fields and coordinates |

Addresses that start with `https://example.org/` are placeholders.

## Expected answers

Any application that evaluates these terms should reach the same answers.

### Viewing and listening

These answers are for 10 May, under version 1.

| Question | Answer | Rule |
| --- | --- | --- |
| May Forest Survey listen to A1? | Yes. The terms cover Dataset A. A1 is part of it, and the audio resource represents A1. | [ENT-01, ENT-02](../docs/governance.md#entities), [ACT-01](../docs/governance.md#activities) |
| May Forest Survey view the coordinates of A1? | No. The answer is the same for a recording with no known coordinates. | [PERM-01](../docs/governance.md#permission) |
| May Forest Survey filter recordings by coordinates? | No. The results would reveal information about the coordinates. | [PERM-03](../docs/governance.md#permission) |
| May an application send Forest Survey the file header of A1? | No. The header contains the coordinates. | [PERM-03, PERM-04](../docs/governance.md#permission) |
| May Forest Survey listen to A1 although it can hear the name of the place? | Yes. Permission to listen covers everything that can be heard. | [PERM-04](../docs/governance.md#permission) |
| May Forest Survey download the audio or train a model with it? | No. The terms do not permit it. | [ACT-01](../docs/governance.md#activities), [PERM-01](../docs/governance.md#permission) |
| May Regional Mapping listen to A1 or A2? | No. The answer is the same for both, although A2 has no audio. | [ACT-01](../docs/governance.md#activities), [PERM-01](../docs/governance.md#permission) |
| May Regional Mapping see the sample rate of A1's audio? | Yes. It is unrestricted, and Regional Mapping has permission to view other fields. | [PERM-08](../docs/governance.md#permission), [AV-05](../../data-standard/docs/recordings.md#availability-and-access) |
| May Regional Mapping see the sample count? | No. It is restricted, and the terms do not list it. | [PERM-03](../docs/governance.md#permission), [AV-05](../../data-standard/docs/recordings.md#availability-and-access) |
| Jordan acts for Regional Mapping. May Jordan listen to A1? | No. Permission given to Forest Survey does not carry over. | [PARTY-04](../docs/governance.md#people-and-groups) |
| The file for A1 is lost. Does Forest Survey still have permission to listen? | Yes. The terms do not depend on whether the audio is available. | [AV-03](../../data-standard/docs/recordings.md#availability-and-access) |
| May a third group view anything? | No. The terms give it no permission. | [PERM-01](../docs/governance.md#permission) |

### Annotating and retracting

| Question | Answer | Rule |
| --- | --- | --- |
| On 10 May, may Jordan annotate A1 for Forest Survey? | Yes. | [ACT-01](../docs/governance.md#activities), [PARTY-04](../docs/governance.md#people-and-groups) |
| May Regional Mapping see that Jordan identified a Barred Owl? | Yes. The annotation is part of A1, and Regional Mapping may view `identification`. | [ENT-03](../docs/governance.md#entities) |
| May Regional Mapping see that it was Jordan? | No. The terms do not list `reviewer`. | [PERM-03](../docs/governance.md#permission), [FIELD-01](../../data-standard/docs/annotations.md#metadata-fields) |
| On 25 May, may Forest Survey annotate A1? | No. Version 3 gives no permission to annotate. | [AGR-05](../docs/governance.md#agreements-and-versions), [WITH-01](../docs/governance.md#withdrawal) |
| On 25 May, may Jordan retract the Barred Owl identification? | Yes. A contributor can always retract their own annotation. | [PERM-06](../docs/governance.md#permission) |
| On 25 May, may Jordan replace it with another identification? | No. That needs permission to annotate. | [PERM-06](../docs/governance.md#permission) |
| On 25 May, may Jordan retract the Spotted Owl detection? | No. Jordan did not contribute it. | [PERM-06](../docs/governance.md#permission) |
| Does withdrawing permission to annotate retract Jordan's annotation and assessment? | No. | [WITH-03](../docs/governance.md#withdrawal) |
| Does the retraction show that no owl called? | No. | [DET-01](../../data-standard/docs/annotations.md#limits-of-non-detection) |

### Versions of the agreement

| Question | Answer | Rule |
| --- | --- | --- |
| On 1 February, may Regional Mapping view durations? | No. No version has taken effect. | [AGR-05](../docs/governance.md#agreements-and-versions), [PERM-01](../docs/governance.md#permission) |
| On 15 May, may Forest Survey view coordinates? | No. Version 2 has been issued but has not taken effect. | [AGR-05](../docs/governance.md#agreements-and-versions) |
| On 15 June, may Forest Survey view coordinates or annotate? | No. Version 3 cancelled version 2. | [AGR-05](../docs/governance.md#agreements-and-versions) |
| On 15 June, may Forest Survey still listen? | Yes. Version 3 withdrew only permission to annotate. | [WITH-01](../docs/governance.md#withdrawal) |
| After version 3 took effect, did Jordan's annotating on 10 May still count as permitted? | Yes. | [WITH-01](../docs/governance.md#withdrawal) |
| On 15 August, may Forest Survey listen? | Yes. Version 3 applies until 1 September. | [AGR-05](../docs/governance.md#agreements-and-versions) |
| On 15 September, what may Forest Survey do? | View durations and the unrestricted fields. | [AGR-05](../docs/governance.md#agreements-and-versions), [PERM-01, PERM-08](../docs/governance.md#permission) |

## Provenance record

The record uses the [relations](../docs/governance.md#provenance) in the specification. The empty prefix marks data in this example, including the names of the roles.

```turtle
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix shb:  <https://example.org/soundhub/> .
@prefix terms: <urn:uuid:2b125e8b-9579-4080-bd49-50a790b32e83#> .
@prefix :     <https://example.org/data/> .

:dataset-A a prov:Entity .
:A1        a prov:Entity ; shb:isPartOf :dataset-A .
:A1-file   a prov:Entity ; shb:represents :A1 .

:jordan        a prov:Person .
:forest-survey a prov:Agent .

:audio-heard         a prov:Role .
:annotation-assessed a prov:Role .

# A rule accepted a model's score
:run-birdnet a prov:Activity ;
    prov:startedAtTime "2026-05-09T00:00:00Z"^^xsd:dateTime ;
    prov:used :A1-file .
:spotted-owl a prov:Entity ; shb:isPartOf :A1 ;
    prov:wasGeneratedBy :run-birdnet ; prov:wasDerivedFrom :A1-file .

# Jordan listened, then annotated
:playback a shb:listen ;
    prov:startedAtTime "2026-05-10T09:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :jordan ;
    prov:used :A1-file ;
    prov:qualifiedUsage [ a prov:Usage ; prov:entity :A1-file ; shb:governedBy terms:1 ] .
:annotating a shb:annotate ;
    prov:startedAtTime "2026-05-10T09:05:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :jordan ;
    prov:used :A1-file, :spotted-owl ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :A1-file ; prov:hadRole :audio-heard ; shb:governedBy terms:1 ] ,
        [ a prov:Usage ; prov:entity :spotted-owl ; prov:hadRole :annotation-assessed ; shb:governedBy terms:1 ] .
:disagreement a prov:Entity ; shb:isPartOf :A1 ;
    prov:wasGeneratedBy :annotating ; prov:wasDerivedFrom :A1-file, :spotted-owl .
:barred-owl a prov:Entity ; shb:isPartOf :A1 ;
    prov:wasGeneratedBy :annotating ; prov:wasDerivedFrom :A1-file, :spotted-owl .

# Jordan retracted one annotation
:retraction a shb:retract ;
    prov:startedAtTime "2026-05-25T09:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :jordan ;
    prov:used :barred-owl ;
    prov:qualifiedUsage [ a prov:Usage ; prov:entity :barred-owl ; shb:governedBy terms:3 ] .

:jordan prov:qualifiedDelegation
    [ a prov:Delegation ; prov:agent :forest-survey ; prov:hadActivity :playback ] ,
    [ a prov:Delegation ; prov:agent :forest-survey ; prov:hadActivity :annotating ] .
```

| Question | Answer | Rule |
| --- | --- | --- |
| Which detection did Jordan assess? | The Spotted Owl detection, from its role in the activity. | [TRACE-02](../docs/governance.md#provenance) |
| Does Jordan still stand by the disagreement? | Yes, as far as the record shows. Jordan retracted only the Barred Owl identification. | [RET-01](../../data-standard/docs/annotations.md#retraction) |
| Which terms applied when Jordan retracted it? | Version 3. That does not mean that version 3 permitted it. Retracting needs no permission. | [TRACE-04](../docs/governance.md#provenance), [PERM-06](../docs/governance.md#permission) |
| Was Jordan a member of Forest Survey on 10 May? | The record does not say. | [TRACE-01](../docs/governance.md#provenance) |
| Did anyone outside the application use the identification before the retraction? | Unknown. | [TRACE-01](../docs/governance.md#provenance) |

## If the annotation had its own agreement

Suppose that Jordan's Barred Owl annotation also had its own agreement on 15 May. That agreement lets Forest Survey and Valley Survey, a third group, view `identification`. It does not mention Regional Mapping.

| Group | Dataset A's agreement | The annotation's agreement | May it view the identification? |
| --- | --- | --- | --- |
| Forest Survey | Permits it | Permits it | Yes |
| Regional Mapping | Permits it | Does not permit it | No |
| Valley Survey | Does not permit it | Permits it | No |

Both agreements must permit the use ([ENT-01](../docs/governance.md#entities)).

## The records in this example

The data standard defines the detection, the review, and Jordan's assessment and annotation. Its [own example](../../data-standard/examples/owl-history.md) gives their contents, such as the disagreement and the Barred Owl. It also gives the [names that an agreement can list](../../data-standard/docs/annotations.md#metadata-fields), including `identification` and `reviewer`.
