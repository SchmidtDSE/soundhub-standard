# Example: training a wolf classifier

Draft. This synthetic example tests the [specification](../docs/governance.md) and the [later topics](../docs/later-topics.md). It sets no requirements. The names of activities and roles are placeholders. No real community, dataset or agreement is described.

## Story

Dates are in 2026 and in UTC.

| Date | Event |
| --- | --- |
| 1 February | The community claims authority over Dataset W and lets its steward set the terms. |
| 1 March | The steward, acting for the community, lets a lab view, listen to, annotate, run models on and train with Dataset W, for wolf monitoring only. The lab must credit the community. Another partner lets the lab run models on Dataset B and export the results. |
| 1 April | The lab scores recordings W1 and W2 with an existing model, M1. |
| 10 April | Sam, a member of the lab, views the detection in W1, listens to the recording and confirms the detection. |
| 1 May | The lab fine-tunes M1 with W1 and Sam's annotation. The result is M2. W2 is not used. |
| 1 June | The lab runs M2 on B1, a recording in Dataset B. |
| 10 June | The lab exports the detection from B1, with a stamp. |
| 20 June | The community withdraws permission to train, and to run models trained with W, from 1 July. |

The agreement for W also covers models trained with W, including models that do not exist yet:

| Version | Keep the model | Run the model |
| --- | --- | --- |
| 1 | Permitted | Permitted for wolf monitoring, with credit to the community |
| 2, after the withdrawal | Permitted | Not permitted |

## Record

```turtle
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix odrl: <http://www.w3.org/ns/odrl/2/> .
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix shb:  <https://example.org/soundhub/> .
@prefix :     <https://example.org/data/> .

# Kinds of activity
shb:view      rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:listen    rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:annotate  rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:infer     rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:train     rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:fine-tune rdfs:subClassOf shb:train     ; a odrl:Action ; odrl:includedIn shb:train .
shb:keep      rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:export    rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:set-terms rdfs:subClassOf prov:Activity ; a odrl:Action ; odrl:includedIn odrl:use .
shb:withdraw  rdfs:subClassOf shb:set-terms ; a odrl:Action ; odrl:includedIn shb:set-terms .

# Roles
shb:training-example a prov:Role .
shb:inference-input  a prov:Role .
shb:annotate-input   a prov:Role .
shb:export-input     a prov:Role .
shb:model            a prov:Role .
shb:base-model       a prov:Role .

# Agents
:community a prov:Organization .
:lab       a prov:Organization .
:partner-B a prov:Organization .
:steward   a prov:Person .
:sam       a prov:Person .
:lab-v1    a prov:Agent, prov:Entity, prov:Collection ;
    shb:isVersionOf :lab ;
    prov:generatedAtTime "2026-02-01T00:00:00Z"^^xsd:dateTime ;
    prov:hadMember :sam .

# Sources
:W  a prov:Entity .
:W1 a prov:Entity ; shb:isPartOf :W .
:W2 a prov:Entity ; shb:isPartOf :W .
:B  a prov:Entity .
:B1 a prov:Entity ; shb:isPartOf :B .
:M1 a prov:Entity .

# Who may set the terms
:claim-W a prov:Entity, shb:AuthorityClaim ;
    prov:wasAttributedTo :community ; shb:claimsAuthorityOver :W ;
    shb:statedReason "The recordings were made on our land." .
:claim-B a prov:Entity, shb:AuthorityClaim ;
    prov:wasAttributedTo :partner-B ; shb:claimsAuthorityOver :B ;
    shb:statedReason "We made and own the recordings." .
:stewardship-v1 a prov:Entity, odrl:Agreement ;
    shb:isVersionOf :stewardship ;
    shb:authorityFrom :claim-W ;
    shb:effective "2026-02-01T00:00:00Z"^^xsd:dateTime ;
    odrl:permission [ odrl:assigner :community ; odrl:assignee :steward ;
                      odrl:action shb:set-terms ; odrl:target :W ] .

# What was agreed
:first-terms a shb:set-terms ;
    prov:startedAtTime "2026-02-20T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :steward .
:terms-W-v1 a prov:Entity, odrl:Agreement ;
    prov:wasGeneratedBy :first-terms ; shb:authorityFrom :stewardship-v1 ;
    shb:isVersionOf :terms-W ;
    shb:effective "2026-03-01T00:00:00Z"^^xsd:dateTime ;
    odrl:permission
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action :view-identifications ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:listen ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:annotate ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:infer ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:train ; odrl:constraint :for-wolves ;
          odrl:duty [ odrl:action odrl:attribute ; odrl:attributedParty :community ] ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :models-from-W ;
          odrl:action shb:keep ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :models-from-W ;
          odrl:action shb:infer ; odrl:constraint :for-wolves ;
          odrl:duty [ odrl:action odrl:attribute ; odrl:attributedParty :community ] ] .
:models-from-W a odrl:AssetCollection ;
    shb:resultOf shb:train ; shb:madeWith :W .
:view-identifications rdf:value shb:view ;
    odrl:refinement [ a odrl:Constraint ; odrl:leftOperand shb:metadataField ;
        odrl:operator odrl:isAnyOf ; odrl:rightOperand "identification" ] .
:for-wolves a odrl:Constraint ;
    odrl:leftOperand odrl:purpose ; odrl:operator odrl:eq ; odrl:rightOperand :wolf-monitoring .

:terms-B-v1 a prov:Entity, odrl:Agreement ;
    shb:authorityFrom :claim-B ;
    shb:isVersionOf :terms-B ;
    shb:effective "2026-03-01T00:00:00Z"^^xsd:dateTime ;
    odrl:permission
        [ odrl:assigner :partner-B ; odrl:assignee :lab ; odrl:target :B ; odrl:action shb:infer ] ,
        [ odrl:assigner :partner-B ; odrl:assignee :lab ; odrl:target :B ; odrl:action shb:export ] .

# What happened
:score-W a shb:infer ;
    prov:startedAtTime "2026-04-01T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :lab ; shb:hasPurpose :wolf-monitoring ;
    prov:used :M1, :W1, :W2 ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :M1 ; prov:hadRole shb:model ] ,
        [ a prov:Usage ; prov:entity :W1 ; prov:hadRole shb:inference-input ; shb:governedBy :terms-W-v1 ] ,
        [ a prov:Usage ; prov:entity :W2 ; prov:hadRole shb:inference-input ; shb:governedBy :terms-W-v1 ] .
:W1-detection a prov:Entity ; shb:isPartOf :W1 ; prov:wasGeneratedBy :score-W ; prov:wasDerivedFrom :M1, :W1 .
:W2-detection a prov:Entity ; shb:isPartOf :W2 ; prov:wasGeneratedBy :score-W ; prov:wasDerivedFrom :M1, :W2 .

:listen-W1 a shb:listen ;
    prov:startedAtTime "2026-04-10T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :sam ; shb:hasPurpose :wolf-monitoring ;
    prov:used :W1 ;
    prov:qualifiedUsage [ a prov:Usage ; prov:entity :W1 ; shb:governedBy :terms-W-v1 ] .
:annotate-W1 a shb:annotate ;
    prov:startedAtTime "2026-04-10T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :sam ; shb:hasPurpose :wolf-monitoring ;
    prov:used :W1, :W1-detection ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :W1 ; prov:hadRole shb:annotate-input ; shb:governedBy :terms-W-v1 ] ,
        [ a prov:Usage ; prov:entity :W1-detection ; prov:hadRole shb:annotate-input ; shb:governedBy :terms-W-v1 ] .
:sam prov:qualifiedDelegation [ a prov:Delegation ;
    prov:agent :lab-v1 ; prov:hadActivity :annotate-W1 ] ,
    [ a prov:Delegation ; prov:agent :lab-v1 ; prov:hadActivity :listen-W1 ] .
:W1-annotation a prov:Entity ; shb:isPartOf :W1 ; prov:wasGeneratedBy :annotate-W1 ; prov:wasDerivedFrom :W1, :W1-detection .

:make-M2 a shb:fine-tune ;
    prov:startedAtTime "2026-05-01T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :lab ; shb:hasPurpose :wolf-monitoring ;
    prov:used :M1, :W1, :W1-annotation ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :M1 ; prov:hadRole shb:base-model ] ,
        [ a prov:Usage ; prov:entity :W1 ; prov:hadRole shb:training-example ; shb:governedBy :terms-W-v1 ] ,
        [ a prov:Usage ; prov:entity :W1-annotation ; prov:hadRole shb:training-example ; shb:governedBy :terms-W-v1 ] .
:M2 a prov:Entity ; prov:wasGeneratedBy :make-M2 ; prov:wasDerivedFrom :M1, :W1, :W1-annotation .

:score-B a shb:infer ;
    prov:startedAtTime "2026-06-01T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :lab ; shb:hasPurpose :wolf-monitoring ;
    prov:used :M2, :B1 ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :M2 ; prov:hadRole shb:model ; shb:governedBy :terms-W-v1 ] ,
        [ a prov:Usage ; prov:entity :B1 ; prov:hadRole shb:inference-input ; shb:governedBy :terms-B-v1 ] .
:B1-detection a prov:Entity ; shb:isPartOf :B1 ; prov:wasGeneratedBy :score-B ; prov:wasDerivedFrom :M2, :B1 .

:export-1 a shb:export ;
    prov:startedAtTime "2026-06-10T00:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :lab ;
    prov:used :B1-detection ;
    prov:qualifiedUsage
        [ a prov:Usage ; prov:entity :B1-detection ; prov:hadRole shb:export-input ; shb:governedBy :terms-B-v1 ] .
:stamp-1 a prov:Bundle, prov:Entity ; prov:wasGeneratedBy :export-1 .

# The terms changed
:withdrawal a shb:withdraw ;
    prov:startedAtTime "2026-06-20T00:00:00Z"^^xsd:dateTime ;
    prov:used :terms-W-v1 ;
    prov:wasAssociatedWith :steward .
:steward prov:qualifiedDelegation
    [ a prov:Delegation ; prov:agent :community ; prov:hadActivity :first-terms ] ,
    [ a prov:Delegation ; prov:agent :community ; prov:hadActivity :withdrawal ] .
:terms-W-v2 a prov:Entity, odrl:Agreement ;
    shb:authorityFrom :stewardship-v1 ;
    shb:isVersionOf :terms-W ;
    shb:effective "2026-07-01T00:00:00Z"^^xsd:dateTime ;
    prov:wasGeneratedBy :withdrawal ; prov:wasRevisionOf :terms-W-v1 ;
    odrl:permission
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action :view-identifications ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:listen ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:annotate ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :W ;
          odrl:action shb:infer ; odrl:constraint :for-wolves ] ,
        [ odrl:assigner :community ; odrl:assignee :lab ; odrl:target :models-from-W ;
          odrl:action shb:keep ] .
```

## Contents of the stamp

| Item | Value |
| --- | --- |
| Result | The detection in B1 |
| Made by | The lab, by running M2 on 1 June |
| Direct sources | B1 as the input, under version 1 of B's terms. M2 as the model, under version 1 of W's terms. |
| Earlier sources | M2 was made on 1 May from M1, W1 and Sam's annotation. W1 and the annotation were training examples, under version 1 of W's terms. |
| Credit | The community |
| Unknown | How M1 was made, and which terms cover it |
| Check for changes with | The community, for W. Partner B, for B. |

W2 does not appear, because it did not contribute to M2. If the community does not want W1 named, the stamp says that a source is withheld.

## Expected answers

| Question | Answer | Source |
| --- | --- | --- |
| Could the steward set and withdraw the terms for W? | Yes. The community let the steward set terms, and withdrawing is a kind of setting terms. | [Authority](../docs/later-topics.md#authority), [Kinds of activity](../docs/later-topics.md#kinds-of-activity) |
| Where does the community's authority come from? | Its own claim, for the reason it states. The record does not prove the claim. | [Authority](../docs/later-topics.md#authority) |
| Did permission to train cover the fine-tuning? | Yes. Fine-tuning is a kind of training, and the declared purpose matches. | [Conditions](../docs/later-topics.md#conditions), [Kinds of activity](../docs/later-topics.md#kinds-of-activity) |
| Which terms cover Sam's annotation? | W's terms. The annotation is part of W1, and it has no agreement of its own. | [ENT-03](../docs/governance.md#entities) |
| Was M1 trained with W? | The record shows only that M1 scored W1 and W2. | [TRACE-02](../docs/governance.md#provenance) |
| Does M2 depend on W2? | No. W2 was scored but not used for training. | [TRACE-03](../docs/governance.md#provenance) |
| Which terms applied when M2 ran on B1? | B's terms for the recording. W's terms for M2, because that agreement covers models trained with W. | [TRACE-04](../docs/governance.md#provenance), [Derived results](../docs/later-topics.md#derived-results) |
| Does the exported detection trace back to W? | Yes, through M2. It is no evidence of wolves at W1. | [TRACE-03](../docs/governance.md#provenance), [The stamp](../docs/later-topics.md#the-stamp) |
| Must the export credit the community? | Yes. Permission to run a model trained with W has a duty to give credit. | [Obligations](../docs/later-topics.md#obligations), [Derived results](../docs/later-topics.md#derived-results) |
| After the withdrawal took effect, did the earlier fine-tuning still count as permitted? | Yes. Version 1 applied on 1 May. | [WITH-01](../docs/governance.md#withdrawal) |
| May the lab fine-tune another model with W1 on 10 July? | No. Version 2 gives no permission to train. | [WITH-01](../docs/governance.md#withdrawal) |
| May the lab run M2 on new recordings on 10 July? | No. Version 2 gives no permission to run models trained with W. | [Derived results](../docs/later-topics.md#derived-results) |
| May the lab keep M2 on 10 July? | Yes. Version 2 permits it. | [Derived results](../docs/later-topics.md#derived-results) |
| Do these terms cover M1? | No. The record does not show that M1 was trained with W. | [Derived results](../docs/later-topics.md#derived-results) |
| Which terms cover M1? | Unknown. The lab must establish that it may use M1 before it runs or fine-tunes it. | [PERM-01](../docs/governance.md#permission) |
| What did the exported detection lead to? | Unknown. | [TRACE-01](../docs/governance.md#provenance) |

## What the example shows is missing

- **Terms for M1.** The lab used M1 before it established permission. The record shows the gap but cannot fill it.
- **One source of authority.** The steward has authority in two ways. See the open problem under [Authority](../docs/later-topics.md#authority).
- **Credit after a withdrawal.** Version 2 removes the permissions that required credit, and the duty goes with them. See the open problems under [Obligations](../docs/later-topics.md#obligations).
- **Fields for detections and annotations.** The data standard does not define them yet, so `identification` is a placeholder.
