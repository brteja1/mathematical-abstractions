# Consistent cut

A downward-closed subset of event occurrences in the strict happens-before order of a distributed execution.

**Notation:** C ⊆ E

**Stable ID:** `urn:csabs:concept/ConsistentCut`

**Categories:** Concurrency and distributed systems → Ordering and consistency

**Kind:** Mathematical structure

**Prerequisites:** [Happens Before](HappensBefore.md)

**Synonyms:** Causally closed execution cut

## Mathematical formulation

C ⊆ E is consistent iff ∀ a,b∈E, a → b ∧ b∈C ⇒ a∈C. Equality is extensional. The empty and full cuts are allowed, including for empty E.

**Lean formulation** (in its source module context):

```lean
def ConsistentCut {E : Type u} (h : HappensBefore E) (cut : Set E) : Prop :=
  ∀ ⦃a b⦄, h.rel a b → b ∈ cut → a ∈ cut
```

**Source:** [`Catalog.ConsistentCut`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** model

**Interpretation:** E is the event-occurrence type, h.rel is strict happens-before, and Set E gives extensional event subsets.

**Limits:** Event-set model only. Channel contents, snapshot algorithms, and executable enumeration are outside this scope.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Downward closure under the strict happens-before relation.

**basisKind:** defined-structure

**basisScope:** Event subsets of a single execution, with extensional equality.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-ConsistentCut-principal"></a>

### principal cut

`urn:csabs:operation/ConsistentCut-principal`

**signature:** principalCut : Event → Set Event

**description:** For any event occurrence in this execution, return that occurrence together with all strict causal predecessors. Total on Event, including vacuously for empty Event.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ConsistentCut-downward-closure"></a>

### Downward closure

`urn:csabs:axiom/ConsistentCut-downward-closure`

**description:** A cut includes each causal predecessor of every included event.

**statement:** A cut includes all causal predecessors of its events.

**formalStatement:** ∀a,b∈E, a → b ∧ b∈C ⇒ a∈C

**assumptions:** E is a type of event occurrences in one execution and → is its strict happens-before relation.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Chandy and Lamport: Distributed Snapshots (1985)](https://lamport.azurewebsites.net/pubs/chandy.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73

**sourceNote:** Abstracts process prefixes and send-before-receive constraints as a downward-closed event subset.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ConsistentCut-principal-satisfaction"></a>

### Principal cut satisfies downward closure

`urn:csabs:theorem/ConsistentCut-principal-satisfaction`

**description:** The endpoint and its strict causal past form a consistent cut.

**statement:** Every principal cut satisfies the defining closure rule.

**formalStatement:** ∀ e∈E, consistent({e} ∪ {a∈E | a → e})

**assumptions:** E is a type of event occurrences in one execution and → is its strict happens-before relation.

**dependsOn:** [Downward closure](ConsistentCut.md#node-urn-csabs-axiom-ConsistentCut-downward-closure); [generators](HappensBefore.md#node-urn-csabs-axiom-HappensBefore-generators)

**proofSketch:** If b belongs to the principal cut and a → b, then b=e gives a → e directly. Otherwise b → e gives a → e by transitivity.

**reviewStatus:** registered Lean witness

**source:** [Chandy and Lamport: Distributed Snapshots (1985)](https://lamport.azurewebsites.net/pubs/chandy.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73

**sourceNote:** The paper motivates the causal closure requirement. The principal-cut construction and proof follow from transitivity in the graph model.

**provenanceKind:** derived

#### Mathematical formulation

For every endpoint e, the set consisting of e and its strict predecessors satisfies downward closure.

**Lean formulation** (in its source module context):

```lean
∀ {E : Type u} (h : Catalog.HappensBefore E) (e : E), Catalog.ConsistentCut h (Catalog.principalCut h e)
```

**Source:** [`Catalog.principalCut_consistent`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** registered-witness-type

**Interpretation:** Instantiate the candidate event subset as the endpoint and its strict causal predecessors.

**Limits:** Event-set model only. Channel contents, snapshot algorithms, and executable enumeration are outside this scope.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ConsistentCut-downward-closure": "Unfold ConsistentCut to obtain the closure goal.",
  "urn:csabs:axiom/HappensBefore-generators": "Use transitivity of Relation.TransGen in the predecessor case."
}
```

## Concept provenance

- [Chandy and Lamport: Distributed Snapshots (1985)](https://lamport.azurewebsites.net/pubs/chandy.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73

**sourceNote:** Abstracts process prefixes and send-before-receive constraints as a downward-closed event subset.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ConsistentCut",
    "type": "Concept",
    "shortForm": "ConsistentCut",
    "fullName": "Consistent cut",
    "synonyms": [
      "Causally closed execution cut"
    ],
    "category": [
      "urn:csabs:category/ordering-consistency"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "definition": "A downward-closed subset of event occurrences in the strict happens-before order of a distributed execution.",
    "notation": "C ⊆ E",
    "requiresConcept": [
      "urn:csabs:concept/HappensBefore"
    ],
    "axiomBasis": "Downward closure under the strict happens-before relation.",
    "basisKind": "defined-structure",
    "basisScope": "Event subsets of a single execution, with extensional equality.",
    "coverageStatus": "basis-reviewed",
    "mathematicalFormulation": "C ⊆ E is consistent iff ∀ a,b∈E, a → b ∧ b∈C ⇒ a∈C. Equality is extensional. The empty and full cuts are allowed, including for empty E.",
    "hasOperation": [
      "urn:csabs:operation/ConsistentCut-principal"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ConsistentCut-downward-closure"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ConsistentCut-principal-satisfaction"
    ],
    "source": [
      "urn:csabs:source/chandy-lamport1985-snapshots"
    ],
    "sourceLocator": "§2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73",
    "sourceNote": "Abstracts process prefixes and send-before-receive constraints as a downward-closed event subset.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-consistent-cut",
    "formulationLocator": "Catalog.ConsistentCut",
    "formulationScope": "model",
    "leanModelMapping": "E is the event-occurrence type, h.rel is strict happens-before, and Set E gives extensional event subsets.",
    "leanModelLimitations": "Event-set model only. Channel contents, snapshot algorithms, and executable enumeration are outside this scope.",
    "leanFormulation": "def ConsistentCut {E : Type u} (h : HappensBefore E) (cut : Set E) : Prop :=\n  ∀ ⦃a b⦄, h.rel a b → b ∈ cut → a ∈ cut"
  },
  {
    "id": "urn:csabs:operation/ConsistentCut-principal",
    "type": "Operation",
    "name": "principal cut",
    "signature": "principalCut : Event → Set Event",
    "description": "For any event occurrence in this execution, return that occurrence together with all strict causal predecessors. Total on Event, including vacuously for empty Event.",
    "concept": "urn:csabs:concept/ConsistentCut"
  },
  {
    "id": "urn:csabs:axiom/ConsistentCut-downward-closure",
    "type": "Axiom",
    "name": "Downward closure",
    "description": "A cut includes each causal predecessor of every included event.",
    "statement": "A cut includes all causal predecessors of its events.",
    "formalStatement": "∀a,b∈E, a → b ∧ b∈C ⇒ a∈C",
    "assumptions": [
      "E is a type of event occurrences in one execution and → is its strict happens-before relation."
    ],
    "appliesTo": [
      "urn:csabs:concept/ConsistentCut"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/chandy-lamport1985-snapshots"
    ],
    "sourceLocator": "§2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73",
    "sourceNote": "Abstracts process prefixes and send-before-receive constraints as a downward-closed event subset.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/ConsistentCut-principal-satisfaction",
    "type": "Theorem",
    "name": "Principal cut satisfies downward closure",
    "description": "The endpoint and its strict causal past form a consistent cut.",
    "statement": "Every principal cut satisfies the defining closure rule.",
    "formalStatement": "∀ e∈E, consistent({e} ∪ {a∈E | a → e})",
    "assumptions": [
      "E is a type of event occurrences in one execution and → is its strict happens-before relation."
    ],
    "appliesTo": [
      "urn:csabs:concept/ConsistentCut"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ConsistentCut-downward-closure",
      "urn:csabs:axiom/HappensBefore-generators"
    ],
    "proofSketch": "If b belongs to the principal cut and a → b, then b=e gives a → e directly. Otherwise b → e gives a → e by transitivity.",
    "reviewStatus": "registered Lean witness",
    "mathematicalFormulation": "For every endpoint e, the set consisting of e and its strict predecessors satisfies downward closure.",
    "source": [
      "urn:csabs:source/chandy-lamport1985-snapshots"
    ],
    "sourceLocator": "§2, pp. 65–66, and §4, proof of Theorem 1, pp. 72–73",
    "sourceNote": "The paper motivates the causal closure requirement. The principal-cut construction and proof follow from transitivity in the graph model.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/lean-consistent-cut",
    "formulationLocator": "Catalog.principalCut_consistent",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Instantiate the candidate event subset as the endpoint and its strict causal predecessors.",
    "leanModelLimitations": "Event-set model only. Channel contents, snapshot algorithms, and executable enumeration are outside this scope.",
    "leanFormulation": "∀ {E : Type u} (h : Catalog.HappensBefore E) (e : E), Catalog.ConsistentCut h (Catalog.principalCut h e)",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ConsistentCut-downward-closure\": \"Unfold ConsistentCut to obtain the closure goal.\", \"urn:csabs:axiom/HappensBefore-generators\": \"Use transitivity of Relation.TransGen in the predecessor case.\"}"
  }
]
```
<!-- graph-record:end -->
