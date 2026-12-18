# Finite intersecting quorum system

A nonempty family of pairwise-intersecting subsets of a finite set of participants.

**Notation:** Q ⊆ 𝒫(U)

**Stable ID:** `urn:csabs:concept/QuorumSystem`

**Categories:** Concurrency and distributed systems → Ordering and consistency

**Kind:** Mathematical structure

**Prerequisites:** [Finite set collection](FiniteSet.md)

**Synonyms:** Pairwise-intersecting quorum family

## Mathematical formulation

Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.

**Lean formulation** (in its source module context):

```lean
def QuorumSystem {A : Type u} [DecidableEq A] (U : Finset A)
    (Q : Finset A → Prop) : Prop :=
  (∃ q, Q q) ∧ (∀ q, Q q → q ⊆ U) ∧
    ∀ q r, Q q → Q r → (q ∩ r).Nonempty
```

**Source:** [`Catalog.QuorumSystem`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** model

**Interpretation:** U is a Finset of participant identities. Q is a predicate on Finset A. Finset operations use decidable identity equality.

**Limits:** Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.

**basisKind:** defined-structure

**basisScope:** Single fixed participant set. Subsets and families have extensional equality. The empty participant set admits no quorum system.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-QuorumSystem-membership"></a>

### is quorum

`urn:csabs:operation/QuorumSystem-membership`

**signature:** isQuorum : FinSet(A) → Prop

**description:** Return the family membership predicate Q(q). It is defined for every finite candidate, with false for the empty set and for candidates containing external participants. A decision procedure depends on the chosen family.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-QuorumSystem-basis"></a>

### Quorum family basis

`urn:csabs:axiom/QuorumSystem-basis`

**description:** Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.

**statement:** Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.

**formalStatement:** Q ≠ ∅ ∧ (∀q∈Q, q ⊆ U) ∧ (∀q,r∈Q, q∩r ≠ ∅)

**assumptions:** U is finite and participant identity has extensional set semantics.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.2, Choosing a Value, discussion of majority intersection

**sourceNote:** Abstracts the majority example to a nonempty intersecting family on finite membership.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-QuorumSystem-majority-model"></a>

### Strict majorities form a quorum system

`urn:csabs:theorem/QuorumSystem-majority-model`

**description:** Strict majorities form a quorum system

**statement:** If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.

**formalStatement:** If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.

**assumptions:** U is a nonempty finite set.

**dependsOn:** [Quorum family basis](QuorumSystem.md#node-urn-csabs-axiom-QuorumSystem-basis); [Explicit utility operation definitions](FiniteSet.md#node-urn-csabs-axiom-FiniteSet-utility-profile)

**proofSketch:** U is itself a majority and each selected set is a subset. If two majorities were disjoint, their union would have cardinality |q|+|r|>|U|, impossible for a subset of U.

**ruleRole:** derived-result

**reviewStatus:** registered Lean witness

**source:** [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper; [Mathlib finite collection, relation, order and graph sources, pinned revision 56a005855ea17e0b0958f73ec801ae140b0a1679](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib); path: lean/.lake/packages/mathlib/Mathlib; accessedOn: 2026-11-20; sourceRole: Consulted primary library definitions and proofs for the primitive operations and constructed utility profiles.

**sourceLocator:** §2.2, Choosing a Value, discussion of majority intersection; Mathlib/Data/Finset/Card.lean, card_union_add_card_inter, card_le_card

**sourceNote:** Lamport states majority intersection. The finite-set argument constructs and checks the complete family basis.

**provenanceKind:** derived

#### Mathematical formulation

If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.

**Lean formulation** (in its source module context):

```lean
∀ {A : Type u} [DecidableEq A] (U : Finset A), U.Nonempty → Catalog.QuorumSystem U (Catalog.majorityQuorum U)
```

**Source:** [`Catalog.majorityQuorum_system`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** registered-witness-type

**Interpretation:** The family contains precisely the subsets with twice their cardinality greater than the participant count.

**Limits:** Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/FiniteSet-utility-profile": "Finset union, intersection, subset and cardinality model the corresponding finite-set operations.",
  "urn:csabs:axiom/QuorumSystem-basis": "Construct the three defining obligations of QuorumSystem."
}
```

<a id="node-urn-csabs-theorem-QuorumSystem-honest-intersection"></a>

### Byzantine threshold quorums share a nonfaulty participant

`urn:csabs:theorem/QuorumSystem-honest-intersection`

**description:** Byzantine threshold quorums share a nonfaulty participant

**statement:** If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.

**formalStatement:** If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.

**assumptions:** f is a natural number and F is a finite set of faulty identities.

**dependsOn:** [Explicit utility operation definitions](FiniteSet.md#node-urn-csabs-axiom-FiniteSet-utility-profile)

**proofSketch:** Inclusion-exclusion gives |q∩r| ≥ |q|+|r|−|U| ≥ f+1. If all common members belonged to F then |q∩r| ≤ |F| ≤ f, a contradiction.

**ruleRole:** derived-result

**reviewStatus:** registered Lean witness

**source:** [Yin et al., HotStuff: BFT Consensus in the Lens of Blockchain (2019)](https://arxiv.org/abs/1803.05069); accessedOn: 2026-11-27; sourceRole: primary-paper; [Mathlib finite collection, relation, order and graph sources, pinned revision 56a005855ea17e0b0958f73ec801ae140b0a1679](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib); path: lean/.lake/packages/mathlib/Mathlib; accessedOn: 2026-11-20; sourceRole: Consulted primary library definitions and proofs for the primitive operations and constructed utility profiles.

**sourceLocator:** §§3 and 4.4, threshold signatures and Lemma 1; Mathlib/Data/Finset/Card.lean, card_union_add_card_inter, card_le_card

**sourceNote:** Extracts the honest overlap argument in HotStuff as a finite-set result, with exact cardinalities from Mathlib.

**provenanceKind:** derived

#### Mathematical formulation

If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.

**Lean formulation** (in its source module context):

```lean
∀ {A : Type u} [DecidableEq A] (U q r F : Finset A) (f : Nat), U.card = 3 * f + 1 → q ⊆ U → r ⊆ U → 2 * f + 1 ≤ q.card → 2 * f + 1 ≤ r.card → F.card ≤ f → ((q ∩ r) \ F).Nonempty
```

**Source:** [`Catalog.byzantineQuorum_honest_intersection`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** registered-witness-type

**Interpretation:** F lists faulty identities. A member of the set difference is a common participant outside F.

**Limits:** Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/FiniteSet-utility-profile": "Finset union, intersection, subset and cardinality model the corresponding finite-set operations. Finset difference removes faulty identities."
}
```

## Concept provenance

- [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.2, Choosing a Value, discussion of majority intersection

**sourceNote:** Abstracts the majority example to a nonempty intersecting family on finite membership.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/QuorumSystem",
    "type": "Concept",
    "shortForm": "QuorumSystem",
    "fullName": "Finite intersecting quorum system",
    "synonyms": [
      "Pairwise-intersecting quorum family"
    ],
    "category": [
      "urn:csabs:category/ordering-consistency"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "definition": "A nonempty family of pairwise-intersecting subsets of a finite set of participants.",
    "notation": "Q ⊆ 𝒫(U)",
    "requiresConcept": [
      "urn:csabs:concept/FiniteSet"
    ],
    "axiomBasis": "Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.",
    "basisKind": "defined-structure",
    "basisScope": "Single fixed participant set. Subsets and families have extensional equality. The empty participant set admits no quorum system.",
    "coverageStatus": "basis-reviewed",
    "mathematicalFormulation": "Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.",
    "hasOperation": [
      "urn:csabs:operation/QuorumSystem-membership"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/QuorumSystem-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/QuorumSystem-majority-model",
      "urn:csabs:theorem/QuorumSystem-honest-intersection"
    ],
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.2, Choosing a Value, discussion of majority intersection",
    "sourceNote": "Abstracts the majority example to a nonempty intersecting family on finite membership.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-quorum-system",
    "formulationLocator": "Catalog.QuorumSystem",
    "formulationScope": "model",
    "leanModelMapping": "U is a Finset of participant identities. Q is a predicate on Finset A. Finset operations use decidable identity equality.",
    "leanModelLimitations": "Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.",
    "leanFormulation": "def QuorumSystem {A : Type u} [DecidableEq A] (U : Finset A)\n    (Q : Finset A → Prop) : Prop :=\n  (∃ q, Q q) ∧ (∀ q, Q q → q ⊆ U) ∧\n    ∀ q r, Q q → Q r → (q ∩ r).Nonempty"
  },
  {
    "id": "urn:csabs:operation/QuorumSystem-membership",
    "type": "Operation",
    "name": "is quorum",
    "signature": "isQuorum : FinSet(A) → Prop",
    "description": "Return the family membership predicate Q(q). It is defined for every finite candidate, with false for the empty set and for candidates containing external participants. A decision procedure depends on the chosen family.",
    "concept": "urn:csabs:concept/QuorumSystem"
  },
  {
    "id": "urn:csabs:axiom/QuorumSystem-basis",
    "type": "Axiom",
    "name": "Quorum family basis",
    "description": "Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.",
    "statement": "Q is nonempty, each q ∈ Q is a subset of U, and every q,r ∈ Q satisfy q ∩ r ≠ ∅, including q = r.",
    "formalStatement": "Q ≠ ∅ ∧ (∀q∈Q, q ⊆ U) ∧ (∀q,r∈Q, q∩r ≠ ∅)",
    "assumptions": [
      "U is finite and participant identity has extensional set semantics."
    ],
    "appliesTo": [
      "urn:csabs:concept/QuorumSystem"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.2, Choosing a Value, discussion of majority intersection",
    "sourceNote": "Abstracts the majority example to a nonempty intersecting family on finite membership.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/QuorumSystem-majority-model",
    "type": "Theorem",
    "name": "Strict majorities form a quorum system",
    "description": "Strict majorities form a quorum system",
    "statement": "If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.",
    "formalStatement": "If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.",
    "mathematicalFormulation": "If U ≠ ∅, then {q ⊆ U | 2|q| > |U|} is a quorum system.",
    "assumptions": [
      "U is a nonempty finite set."
    ],
    "appliesTo": [
      "urn:csabs:concept/QuorumSystem"
    ],
    "dependsOn": [
      "urn:csabs:axiom/QuorumSystem-basis",
      "urn:csabs:axiom/FiniteSet-utility-profile"
    ],
    "proofSketch": "U is itself a majority and each selected set is a subset. If two majorities were disjoint, their union would have cardinality |q|+|r|>|U|, impossible for a subset of U.",
    "ruleRole": "derived-result",
    "reviewStatus": "registered Lean witness",
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple",
      "urn:csabs:source/utility-mathlib-pinned"
    ],
    "sourceLocator": "§2.2, Choosing a Value, discussion of majority intersection; Mathlib/Data/Finset/Card.lean, card_union_add_card_inter, card_le_card",
    "sourceNote": "Lamport states majority intersection. The finite-set argument constructs and checks the complete family basis.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/lean-quorum-system",
    "formulationLocator": "Catalog.majorityQuorum_system",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "The family contains precisely the subsets with twice their cardinality greater than the participant count.",
    "leanModelLimitations": "Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.",
    "leanFormulation": "∀ {A : Type u} [DecidableEq A] (U : Finset A), U.Nonempty → Catalog.QuorumSystem U (Catalog.majorityQuorum U)",
    "leanPremiseMapping": "{\"urn:csabs:axiom/FiniteSet-utility-profile\": \"Finset union, intersection, subset and cardinality model the corresponding finite-set operations.\", \"urn:csabs:axiom/QuorumSystem-basis\": \"Construct the three defining obligations of QuorumSystem.\"}"
  },
  {
    "id": "urn:csabs:theorem/QuorumSystem-honest-intersection",
    "type": "Theorem",
    "name": "Byzantine threshold quorums share a nonfaulty participant",
    "description": "Byzantine threshold quorums share a nonfaulty participant",
    "statement": "If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.",
    "formalStatement": "If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.",
    "mathematicalFormulation": "If |U|=3f+1, q,r ⊆ U, |q|,|r| ≥ 2f+1 and |F| ≤ f, then (q∩r)∖F ≠ ∅.",
    "assumptions": [
      "f is a natural number and F is a finite set of faulty identities."
    ],
    "appliesTo": [
      "urn:csabs:concept/QuorumSystem"
    ],
    "dependsOn": [
      "urn:csabs:axiom/FiniteSet-utility-profile"
    ],
    "proofSketch": "Inclusion-exclusion gives |q∩r| ≥ |q|+|r|−|U| ≥ f+1. If all common members belonged to F then |q∩r| ≤ |F| ≤ f, a contradiction.",
    "ruleRole": "derived-result",
    "reviewStatus": "registered Lean witness",
    "source": [
      "urn:csabs:source/yin2019-hotstuff",
      "urn:csabs:source/utility-mathlib-pinned"
    ],
    "sourceLocator": "§§3 and 4.4, threshold signatures and Lemma 1; Mathlib/Data/Finset/Card.lean, card_union_add_card_inter, card_le_card",
    "sourceNote": "Extracts the honest overlap argument in HotStuff as a finite-set result, with exact cardinalities from Mathlib.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/lean-quorum-system",
    "formulationLocator": "Catalog.byzantineQuorum_honest_intersection",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "F lists faulty identities. A member of the set difference is a common participant outside F.",
    "leanModelLimitations": "Fixed finite membership and unit weights for the threshold results. Voting, availability, protocol safety and termination are outside the model.",
    "leanFormulation": "∀ {A : Type u} [DecidableEq A] (U q r F : Finset A) (f : Nat), U.card = 3 * f + 1 → q ⊆ U → r ⊆ U → 2 * f + 1 ≤ q.card → 2 * f + 1 ≤ r.card → F.card ≤ f → ((q ∩ r) \\ F).Nonempty",
    "leanPremiseMapping": "{\"urn:csabs:axiom/FiniteSet-utility-profile\": \"Finset union, intersection, subset and cardinality model the corresponding finite-set operations. Finset difference removes faulty identities.\"}"
  }
]
```
<!-- graph-record:end -->
