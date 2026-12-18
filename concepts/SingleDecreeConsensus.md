# Single-decree consensus specification

A run contract for participants that may decide one shared proposed value, with coverage for correct participants under explicit progress assumptions.

**Notation:** proposed(v), decision(p), correct(p), progress

**Stable ID:** `urn:csabs:concept/SingleDecreeConsensus`

**Categories:** Concurrency and distributed systems → Ordering and consistency

**Kind:** semantic-model

**Synonyms:** One-shot consensus specification; Single-value consensus specification

## Mathematical formulation

Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.

**Lean formulation** (in its source module context):

```lean
def SingleDecreeConsensus {P : Type u} {V : Type v} (proposed : V → Prop)
    (decision : P → Option V) (correct : P → Prop) (progress : Prop) : Prop :=
  (∀ p q x y, decision p = some x → decision q = some y → x = y) ∧
  (∀ p x, decision p = some x → proposed x) ∧
  (progress → ∀ p, correct p → ∃ x, decision p = some x)
```

**Source:** [`Catalog.SingleDecreeConsensus`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** model

**Interpretation:** P and V are participant and value types. proposed denotes input membership, decision p is the completed outcome or none, correct marks participants owed a result, and progress is the supplied run premise.

**Limits:** Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.

**basisKind:** defined-structure

**basisScope:** One non-Byzantine instance. Participant and value equality are identity equality. A total option-valued observation gives at most one decision per participant. The run is summarized by its completed decisions and an external progress premise.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-SingleDecreeConsensus-proposed"></a>

### proposal membership

`urn:csabs:operation/SingleDecreeConsensus-proposed`

**signature:** proposed : V → Prop

**description:** Total predicate indicating whether a value was supplied as a proposal. A run may have no proposals.

<a id="node-urn-csabs-operation-SingleDecreeConsensus-decision"></a>

### decision outcome

`urn:csabs:operation/SingleDecreeConsensus-decision`

**signature:** decision : P → Option(V)

**description:** Total observation returning the unique final decision, if one exists. No decision is represented by none.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-SingleDecreeConsensus-obligations"></a>

### Single-decree consensus obligations

`urn:csabs:axiom/SingleDecreeConsensus-obligations`

**description:** Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.

**statement:** Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.

**formalStatement:** (∀p,q,x,y, D(p)=some(x) ∧ D(q)=some(y) ⇒ x=y) ∧ (∀p,x, D(p)=some(x) ⇒ proposed(x)) ∧ (progress ⇒ ∀p, correct(p) ⇒ ∃x, D(p)=some(x))

**assumptions:** One non-Byzantine instance. Participant and value equality are identity equality. A total option-valued observation gives at most one decision per participant. The run is summarized by its completed decisions and an external progress premise.; Safety constrains decisions made before a crash as well as decisions by correct participants. Empty proposal input is compatible only with no decisions and, if progress holds, no correct participants.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.1, The Consensus Problem; §2.4, Progress

**sourceNote:** Adapts the safety and progress conditions to completed outcomes with an explicit progress premise.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-SingleDecreeConsensus-constant-run"></a>

### Constant decision run satisfies the consensus contract

`urn:csabs:theorem/SingleDecreeConsensus-constant-run`

**description:** Constant decision run satisfies the consensus contract

**statement:** For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.

**formalStatement:** For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.

**assumptions:** The model is an abstract completed run with an available input x.

**dependsOn:** [Single-decree consensus obligations](SingleDecreeConsensus.md#node-urn-csabs-axiom-SingleDecreeConsensus-obligations)

**proofSketch:** Every decision equals x by injectivity of some. The proposal predicate holds of x. Every participant has the witness decision x.

**ruleRole:** derived-result

**reviewStatus:** registered Lean witness

**source:** [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.1, The Consensus Problem

**sourceNote:** Constructs a simple model of the adapted obligations.

**provenanceKind:** derived

#### Mathematical formulation

For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.

**Lean formulation** (in its source module context):

```lean
∀ {P : Type u} {V : Type v} (x : V) (correct : P → Prop) (progress : Prop), Catalog.SingleDecreeConsensus (P := P) (· = x) (fun _ => some x) correct progress
```

**Source:** [`Catalog.singleDecreeConsensus_constant`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** registered-witness-type

**Interpretation:** Use the agreement, proposal-origin and progress-conditioned termination clauses with a constant decision and a singleton proposal predicate.

**Limits:** Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/SingleDecreeConsensus-obligations": "Use the agreement, proposal-origin and progress-conditioned termination clauses with a constant decision and a singleton proposal predicate."
}
```

<a id="node-urn-csabs-theorem-SingleDecreeConsensus-paxos-agreement"></a>

### Paxos P2c implies chosen-value agreement

`urn:csabs:theorem/SingleDecreeConsensus-paxos-agreement`

**description:** Paxos P2c implies chosen-value agreement

**statement:** If ballots m and n are chosen and issued with values x and y, then x=y.

**formalStatement:** If ballots m and n are chosen and issued with values x and y, then x=y.

**assumptions:** Ballot IDs are natural numbers and issued maps each ID to at most one value.; Chosen means that every acceptor in some quorum accepted that ballot. Acceptance is a relation over the complete history.; P2c: every issued ballot n has a quorum S such that either no member accepted a lower ballot or the largest lower ballot accepted by any member of S was issued with the same value as n.; The same pairwise-intersecting quorum family serves acceptance and issuance.

**dependsOn:** [Quorum family basis](QuorumSystem.md#node-urn-csabs-axiom-QuorumSystem-basis)

**proofSketch:** Fix a chosen ballot m and induct strongly over issued ballots n≥m. If n=m, uniqueness of the issued value applies. Otherwise the two quorums intersect, so an acceptor in the issuance quorum accepted m. P2c then yields a maximal lower accepted k with m≤k<n and the value of n. Apply induction at k. Total order compares any two chosen ballots.

**ruleRole:** derived-result

**reviewStatus:** registered Lean witness

**source:** [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.2, Choosing a Value, P2 through P2c

**sourceNote:** Generalizes the majority argument to an abstract intersecting family and encodes the strong induction explicitly.

**provenanceKind:** derived

#### Mathematical formulation

If ballots m and n are chosen and issued with values x and y, then x=y.

**Lean formulation** (in its source module context):

```lean
∀ {A : Type u} {V : Type v} [DecidableEq A] (U : Finset A) (Q : Finset A → Prop) (accepted : A → Nat → Prop) (issued : Nat → Option V), Catalog.QuorumSystem U Q → Catalog.paxosP2c Q accepted issued → ∀ (m n : Nat) (x y : V), Catalog.paxosChosen Q accepted m → Catalog.paxosChosen Q accepted n → issued m = some x → issued n = some y → x = y
```

**Source:** [`Catalog.paxos_chosen_agreement`](../lean/Catalog/Semantics.lean); consulted 2026-11-27.

**Scope:** registered-witness-type

**Interpretation:** Natural numbers are unique ballot identifiers. issued encodes a partial ballot-to-value function. accepted relates acceptor identities to ballots. paxosP2c states the issue condition over complete acceptance facts. paxosChosen supplies a quorum certificate.

**Limits:** Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/QuorumSystem-basis": "Use QuorumSystem U Q intersection between the lower acceptance quorum and the higher issuance quorum."
}
```

## Concept provenance

- [Lamport, Paxos Made Simple (2001)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf); accessedOn: 2026-11-27; sourceRole: primary-paper

**sourceLocator:** §2.1, The Consensus Problem; §2.4, Progress

**sourceNote:** Adapts the safety and progress conditions to completed outcomes with an explicit progress premise.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/SingleDecreeConsensus",
    "type": "Concept",
    "shortForm": "SingleDecreeConsensus",
    "fullName": "Single-decree consensus specification",
    "synonyms": [
      "One-shot consensus specification",
      "Single-value consensus specification"
    ],
    "category": [
      "urn:csabs:category/ordering-consistency"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "definition": "A run contract for participants that may decide one shared proposed value, with coverage for correct participants under explicit progress assumptions.",
    "notation": "proposed(v), decision(p), correct(p), progress",
    "requiresConcept": [],
    "axiomBasis": "Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.",
    "basisKind": "defined-structure",
    "basisScope": "One non-Byzantine instance. Participant and value equality are identity equality. A total option-valued observation gives at most one decision per participant. The run is summarized by its completed decisions and an external progress premise.",
    "coverageStatus": "basis-reviewed",
    "mathematicalFormulation": "Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.",
    "hasOperation": [
      "urn:csabs:operation/SingleDecreeConsensus-proposed",
      "urn:csabs:operation/SingleDecreeConsensus-decision"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/SingleDecreeConsensus-obligations"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/SingleDecreeConsensus-constant-run",
      "urn:csabs:theorem/SingleDecreeConsensus-paxos-agreement"
    ],
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.1, The Consensus Problem; §2.4, Progress",
    "sourceNote": "Adapts the safety and progress conditions to completed outcomes with an explicit progress premise.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-single-decree-consensus",
    "formulationLocator": "Catalog.SingleDecreeConsensus",
    "formulationScope": "model",
    "leanModelMapping": "P and V are participant and value types. proposed denotes input membership, decision p is the completed outcome or none, correct marks participants owed a result, and progress is the supplied run premise.",
    "leanModelLimitations": "Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.",
    "leanFormulation": "def SingleDecreeConsensus {P : Type u} {V : Type v} (proposed : V → Prop)\n    (decision : P → Option V) (correct : P → Prop) (progress : Prop) : Prop :=\n  (∀ p q x y, decision p = some x → decision q = some y → x = y) ∧\n  (∀ p x, decision p = some x → proposed x) ∧\n  (progress → ∀ p, correct p → ∃ x, decision p = some x)"
  },
  {
    "id": "urn:csabs:operation/SingleDecreeConsensus-proposed",
    "type": "Operation",
    "name": "proposal membership",
    "signature": "proposed : V → Prop",
    "description": "Total predicate indicating whether a value was supplied as a proposal. A run may have no proposals.",
    "concept": "urn:csabs:concept/SingleDecreeConsensus"
  },
  {
    "id": "urn:csabs:operation/SingleDecreeConsensus-decision",
    "type": "Operation",
    "name": "decision outcome",
    "signature": "decision : P → Option(V)",
    "description": "Total observation returning the unique final decision, if one exists. No decision is represented by none.",
    "concept": "urn:csabs:concept/SingleDecreeConsensus"
  },
  {
    "id": "urn:csabs:axiom/SingleDecreeConsensus-obligations",
    "type": "Axiom",
    "name": "Single-decree consensus obligations",
    "description": "Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.",
    "statement": "Every decision is a proposed value, all decisions agree, and under the run progress premise every correct participant has a decision.",
    "formalStatement": "(∀p,q,x,y, D(p)=some(x) ∧ D(q)=some(y) ⇒ x=y) ∧ (∀p,x, D(p)=some(x) ⇒ proposed(x)) ∧ (progress ⇒ ∀p, correct(p) ⇒ ∃x, D(p)=some(x))",
    "assumptions": [
      "One non-Byzantine instance. Participant and value equality are identity equality. A total option-valued observation gives at most one decision per participant. The run is summarized by its completed decisions and an external progress premise.",
      "Safety constrains decisions made before a crash as well as decisions by correct participants. Empty proposal input is compatible only with no decisions and, if progress holds, no correct participants."
    ],
    "appliesTo": [
      "urn:csabs:concept/SingleDecreeConsensus"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.1, The Consensus Problem; §2.4, Progress",
    "sourceNote": "Adapts the safety and progress conditions to completed outcomes with an explicit progress premise.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/SingleDecreeConsensus-constant-run",
    "type": "Theorem",
    "name": "Constant decision run satisfies the consensus contract",
    "description": "Constant decision run satisfies the consensus contract",
    "statement": "For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.",
    "formalStatement": "For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.",
    "mathematicalFormulation": "For any input value x, the singleton proposal set {x} and D(p)=some(x) for every participant satisfy the single-decree consensus obligations for arbitrary correctness and progress predicates.",
    "assumptions": [
      "The model is an abstract completed run with an available input x."
    ],
    "appliesTo": [
      "urn:csabs:concept/SingleDecreeConsensus"
    ],
    "dependsOn": [
      "urn:csabs:axiom/SingleDecreeConsensus-obligations"
    ],
    "proofSketch": "Every decision equals x by injectivity of some. The proposal predicate holds of x. Every participant has the witness decision x.",
    "ruleRole": "derived-result",
    "reviewStatus": "registered Lean witness",
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.1, The Consensus Problem",
    "sourceNote": "Constructs a simple model of the adapted obligations.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/lean-single-decree-consensus",
    "formulationLocator": "Catalog.singleDecreeConsensus_constant",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Use the agreement, proposal-origin and progress-conditioned termination clauses with a constant decision and a singleton proposal predicate.",
    "leanModelLimitations": "Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.",
    "leanFormulation": "∀ {P : Type u} {V : Type v} (x : V) (correct : P → Prop) (progress : Prop), Catalog.SingleDecreeConsensus (P := P) (· = x) (fun _ => some x) correct progress",
    "leanPremiseMapping": "{\"urn:csabs:axiom/SingleDecreeConsensus-obligations\": \"Use the agreement, proposal-origin and progress-conditioned termination clauses with a constant decision and a singleton proposal predicate.\"}"
  },
  {
    "id": "urn:csabs:theorem/SingleDecreeConsensus-paxos-agreement",
    "type": "Theorem",
    "name": "Paxos P2c implies chosen-value agreement",
    "description": "Paxos P2c implies chosen-value agreement",
    "statement": "If ballots m and n are chosen and issued with values x and y, then x=y.",
    "formalStatement": "If ballots m and n are chosen and issued with values x and y, then x=y.",
    "mathematicalFormulation": "If ballots m and n are chosen and issued with values x and y, then x=y.",
    "assumptions": [
      "Ballot IDs are natural numbers and issued maps each ID to at most one value.",
      "Chosen means that every acceptor in some quorum accepted that ballot. Acceptance is a relation over the complete history.",
      "P2c: every issued ballot n has a quorum S such that either no member accepted a lower ballot or the largest lower ballot accepted by any member of S was issued with the same value as n.",
      "The same pairwise-intersecting quorum family serves acceptance and issuance."
    ],
    "appliesTo": [
      "urn:csabs:concept/SingleDecreeConsensus"
    ],
    "dependsOn": [
      "urn:csabs:axiom/QuorumSystem-basis"
    ],
    "proofSketch": "Fix a chosen ballot m and induct strongly over issued ballots n≥m. If n=m, uniqueness of the issued value applies. Otherwise the two quorums intersect, so an acceptor in the issuance quorum accepted m. P2c then yields a maximal lower accepted k with m≤k<n and the value of n. Apply induction at k. Total order compares any two chosen ballots.",
    "ruleRole": "derived-result",
    "reviewStatus": "registered Lean witness",
    "source": [
      "urn:csabs:source/lamport2001-paxos-made-simple"
    ],
    "sourceLocator": "§2.2, Choosing a Value, P2 through P2c",
    "sourceNote": "Generalizes the majority argument to an abstract intersecting family and encodes the strong induction explicitly.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/lean-single-decree-consensus",
    "formulationLocator": "Catalog.paxos_chosen_agreement",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Natural numbers are unique ballot identifiers. issued encodes a partial ballot-to-value function. accepted relates acceptor identities to ballots. paxosP2c states the issue condition over complete acceptance facts. paxosChosen supplies a quorum certificate.",
    "leanModelLimitations": "Run summary only. Timing and progress-premise establishment are external. The Paxos witness assumes the P2c history invariant and covers chosen-value safety only, without a message-transition or learner model.",
    "leanFormulation": "∀ {A : Type u} {V : Type v} [DecidableEq A] (U : Finset A) (Q : Finset A → Prop) (accepted : A → Nat → Prop) (issued : Nat → Option V), Catalog.QuorumSystem U Q → Catalog.paxosP2c Q accepted issued → ∀ (m n : Nat) (x y : V), Catalog.paxosChosen Q accepted m → Catalog.paxosChosen Q accepted n → issued m = some x → issued n = some y → x = y",
    "leanPremiseMapping": "{\"urn:csabs:axiom/QuorumSystem-basis\": \"Use QuorumSystem U Q intersection between the lower acceptance quorum and the higher issuance quorum.\"}"
  }
]
```
<!-- graph-record:end -->
