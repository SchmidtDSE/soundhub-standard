# Governance

[SoundHub governance standard](../../README.md) · Draft for partner review

The governance standard defines how parties describe and exchange the terms that govern resources and their use. Partners can use it independently of the data standard. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check which activities the terms permit and what changes when a party withdraws permission. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise how agreements, resources and terms relate. The dashed arrow shows an optional link.

```mermaid
flowchart TD
    P[Party] -.->|may recognise or establish| A[Governance agreement]
    A -->|covers| R[Resource or collection]
    T[Governance term] -->|belongs to| A
    C[Condition] -->|specifies when a term applies| T
    T -->|permits, prohibits or requires| U[Activity]
```

| Review question | Where to find the rule |
| --- | --- |
| Who can make a decision? | [Rights and responsibilities](#rights-and-responsibilities) |
| Which terms apply to a derived resource? | [Derived resources](#derived-resources) |
| When may a party proceed? | [Permission by explicit grant](#permission-by-explicit-grant) |
| What changes when permission ends? | [Withdrawal and restoration](#withdrawal-and-restoration) |
| What accompanies an export? | [Export](#export) |

## Decision notes

### Concept specifications

#### Purpose

The governance standard helps people, communities and organisations preserve their governance arrangements throughout the life of the data. It lets them exchange the information they need to exercise their rights and authority, understand their responsibilities and fulfil their commitments.

The standard supports Indigenous data sovereignty and the CARE Principles for Indigenous Data Governance. It also supports arrangements such as data sharing agreements between the US Forest Service and California State Parks.

#### Resources

A **resource** is anything to which governance terms apply. An agreement can cover one resource or a collection of resources.

**GOV-01 — Resource types.** One agreement can cover all recordings from a survey or all images from a camera trap project. Each project decides how to identify and organise its resources. The governance standard does not prescribe resource types.

**GOV-02 — Scope of terms.** Governance terms can apply to a whole resource or to selected parts of it, including its metadata.

**GOV-03 — Constituent parts.** By default, a resource's governance agreement covers its constituent parts. A part can have its own agreement. That agreement must respect the restrictions and obligations of the original agreement that apply to the part.

**GOV-04 — Reports.** Using results from a dataset in a report does not make the report part of the dataset.

##### Level of disclosure

**DISC-01 — Recipients and detail.** Governance terms can specify who may receive information and how much detail each recipient may receive.

**DISC-02 — Location information.** When known, preserve the distinction between an unknown location, a location the project withheld and a location it shared at reduced precision.

**DISC-03 — Protected information.** A disclosure restriction applies wherever the protected information occurs, including in related resources and derived products.

##### Derived resources

**GOV-05 — Terms for derived resources.** The source agreement specifies which restrictions and obligations extend to derived resources. Derivation alone does not make every source term apply. The dataset agreement still covers layers within the dataset by default.

#### Parties

A **party** is a person, organisation, community or other group involved in a governance arrangement. A party can hold rights, authority or responsibilities without participating in an agreement.

**PARTY-01 — Identity.** A party needs a distinct identity only when a decision or relationship depends on it. A name may suffice for credit. Matching names alone do not establish identity.

#### Rights and responsibilities

| Concept | Meaning |
| --- | --- |
| Ownership | Who owns a resource under the applicable governance arrangements. The standard does not prescribe which rights ownership confers. |
| Authority | The right to make decisions about a resource within a particular scope. A party can hold authority without owning the resource. |
| Responsibility | What a party is accountable for in relation to a resource or its use. |
| Stewardship | Responsibility for the care and management of a resource. Stewardship alone does not establish authority. |
| Attribution | Who receives credit for a contribution and what they contributed. Credit alone establishes neither ownership nor authority. |

**PARTY-02 — Credit.** Parties can give credit even when the agreement requires no acknowledgement.

##### Delegation

**PARTY-03 — Delegated authority.** Delegation occurs when a party grants another party authority to make specified decisions on its behalf. A party can delegate only authority it holds. Delegation does not transfer ownership.

#### Governance terms and agreements

A **governance agreement** describes the rights, authority, responsibilities and commitments that one or more parties recognise or establish in relation to resources and their use.

**AGR-01 — Establishing an agreement.** A single party can establish an agreement, including a public licence. Publication alone does not establish acceptance.

**AGR-02 — Form of agreement.** A governance agreement can take different forms. The parties determine how they establish and document their agreement. The standard does not require a signed document.

**AGR-03 — Consent.** An agreement can describe what each party consents to, for how long and under which conditions. The parties determine how they obtain and document consent. The standard does not require a separate consent record.

##### Terms

A **governance term** specifies what a party may do, must not do or must do, and under which conditions. Each term belongs to a governance agreement.

| Type of term | Meaning |
| --- | --- |
| Permission | What a party may do |
| Prohibition | What a party must not do |
| Obligation | What a party must do |

##### Conditions

A **condition** specifies when a permission, prohibition or obligation applies.

**AGR-04 — Purposes.** An agreement can restrict an activity to specified purposes. The parties define those purposes in the agreement. The standard does not prescribe a vocabulary of purposes.

##### Obligations and benefit sharing

**OBL-01 — Commitments.** Agreements can require parties to report uses, return results, acknowledge contributions and share benefits. The parties determine what benefits they expect and how to fulfil these obligations.

**OBL-02 — Receipt of results.** Producing results alone does not establish that the intended recipient received them.

**OBL-03 — Duration.** An obligation can continue after permission expires, a party withdraws permission or a project ends. The applicable governance terms determine when the obligation ends.

##### Agreement versions

**AGR-05 — Identity and changes.**

- Each governance agreement has its own identity.
- Each version is immutable.
- A change to the terms creates a new version of the same agreement.
- Agreement versions are independent of versions of the governance standard.

**AGR-06 — Effective dates.** An agreement version can specify when its terms take effect and when they expire. An expiry date is optional. If a date is unknown, leave it unknown.

### Rules across concepts

#### Withdrawal and restoration

**WITH-01 — Withdrawal.**

- Withdrawal ends the specified permission when the withdrawal takes effect.
- It does not change whether earlier activities were authorised.
- The applicable governance terms determine what happens to existing copies, derived resources and outstanding obligations.

**WITH-02 — Restoration.** A new agreement version can restore permission under the same or revised terms. Restoration does not authorise activities during the gap in permission.

**WITH-03 — Scientific retraction.** Withdrawal and [scientific retraction](../../data-standard/docs/annotations.md#retraction) are independent. Withdrawing permission to use a recording does not retract a finding about it.

#### Permission by explicit grant

**PERM-01 — Establishing permission.** A party may proceed only when the applicable governance terms establish permission for the proposed use. If the available information is insufficient, the party must resolve the uncertainty before proceeding.

**PERM-02 — Broad permission.** A broad permission can cover uses it does not name individually.

**PERM-03 — Missing terms.** The absence of a prohibition does not establish permission. The absence of permission does not establish an explicit prohibition.

**PERM-04 — Restrictions.** A proposed use must respect all applicable restrictions.

##### Automatic evaluation

**EVAL-01 — Scope.** The standard defines governance terms that independent applications can evaluate automatically and consistently. Partners can use these terms to establish new agreements or describe existing ones. Provisions that the standard cannot express fall outside its scope.

**EVAL-02 — Decisions by parties.** A term can require a decision by a person, organisation or community.

**EVAL-03 — Condition outcomes.** An application can reach three conclusions about a condition.

| Outcome | What the available information establishes |
| --- | --- |
| Satisfied | The condition holds. |
| Not satisfied | The condition does not hold. |
| Unknown | There is too little information to tell whether the condition holds. |

**EVAL-04 — Declared purpose.** The application can evaluate a declared purpose without independently verifying the declaration.

**EVAL-05 — Compliance.** Governance terms remain in effect even when an application cannot evaluate them, verify compliance or enforce them. Parties remain responsible for complying with the terms that apply to them.

##### Completeness

**EVAL-06 — Issuing authority.** The issuing authority determines whether the description includes all applicable permissions, restrictions and obligations that fall within the scope of the standard.

**EVAL-07 — Incomplete descriptions.** Applications must distinguish a complete description, a partial description and a description whose completeness is unknown. If an omitted provision could affect a proposed use, the description alone cannot establish permission for that use.

##### Reference implementation

The planned Python package is `soundhub-governance-standard`. Its import name is `soundhub_governance_standard`. Governance fields, file formats, libraries and implementation details remain open.

**EVAL-08 — Published specification.**

- Each published version of the governance standard will include a reference implementation for evaluating governance terms.
- Applications can use it or implement the specification independently.
- If the reference implementation and the published specification disagree, the specification takes precedence.

#### Export

**EXP-01 — Permission to export.** Permission to use a resource does not by itself grant permission to export it. The applicable governance terms continue to apply after export.

**EXP-02 — Export contents.** An export under the governance standard includes the applicable terms and identifies the resources they govern. It identifies the version of each standard used.

**EXP-03 — Independent interpretation.** Recipients must be able to interpret the governance information using only the export and the published standards. When partners use both standards, this also applies to the data.

**EXP-04 — Changes after export.** The export alone cannot establish whether the terms have changed since export.

**EXP-05 — Confirmation of permission.** An agreement can specify when and how a recipient must confirm that permission remains current.

##### Onward sharing

**EXP-06 — Limits on onward sharing.** When the terms permit onward sharing, a recipient can grant only permissions it holds and may pass on.

#### Activities and provenance

**ACT-01 — Shared vocabulary.** An extension of [W3C PROV](https://www.w3.org/TR/prov-o/) will define a shared vocabulary of activities. Governance uses this vocabulary to describe which activities are authorised. Provenance uses it to describe which activities occurred.

**ACT-02 — Reporting and tracking.**

- Agreements can require recipients to record and report how they use resources.
- The standards define how to describe and exchange that history.
- Applications track activities.
- They can trace results back to their sources and sources forward to the results they helped produce.

**ACT-03 — Agreement in effect.**

- For each resource used in an activity, provenance identifies the agreement and version that applied at the time, when known.
- Later changes to the agreement leave that reference unchanged.
- The standard does not require a separate record of the authorisation decision for each activity.

## Related material

- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
- [Scientific retraction](../../data-standard/docs/annotations.md#retraction) · [SoundHub standards](../../README.md)
