# Observation-parametric translation refinement

Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors.

**Notation:** TR_d(BS,BT,Q)

**Stable ID:** `urn:csabs:concept/TranslationRefinement`

**Categories:** Programming-language semantics → Compiler transformations

**Kind:** Relation

**Prerequisites:** [Binary relation](Relation.md), [Set](Set.md)

**Related concepts:** [Observable behavior refinement (ObservationalRefinement)](BehaviorRefinement.md), [Simulation](Simulation.md), [CFG refinement with path correspondence and progress](ControlFlowRefinement.md), [Observable state representation relation](StateRepresentation.md)

**Synonyms:** Relational behavior translation; Directional observation coverage

## Backlinks

- [Backward simulation (strong finite-final-outcome profile)](BackwardSimulation.md) — `requiresConcept`
- [Backward simulation (strong finite-final-outcome profile)](BackwardSimulation.md) — `specializationOf`
- [Forward simulation (strong finite-final-outcome profile)](ForwardSimulation.md) — `requiresConcept`
- [Forward simulation (strong finite-final-outcome profile)](ForwardSimulation.md) — `specializationOf`

## Mathematical formulation

Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors. TR\_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR\_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**Lean formulation** (in its source module context):

```lean
def TranslationRefinement {I : Type u} {OS : Type v} {OT : Type w}
    (d : Direction) (bs : I → Set OS) (bt : I → Set OT) (Q : OS → OT → Prop) : Prop :=
  match d with
  | .forward => ∀ i os, bs i os → ∃ ot, bt i ot ∧ Q os ot
  | .backward => ∀ i ot, bt i ot → ∃ os, bs i os ∧ Q os ot
```

**Source:** [`Catalog.Translation.TranslationRefinement`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** Source-first Q and explicit direction over I-indexed supplied behavior sets.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).

**basisKind:** relational-structural-definition

**basisScope:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**verificationObligation:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.; Instantiate language versions, source/target inputs and outcomes, semantic gaps, Q, and permitted behaviors before claiming a concrete translation correct. Q can relate numeric encodings, traces, heaps or exceptional outcomes only when those observations are explicitly modeled. Do not confuse source coverage with target inclusion.

**reviewStatus:** Scoped constructed profile with registered Lean models and witnesses; see individual propositions and limits.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-TranslationRefinement-holds"></a>

### holds

`urn:csabs:operation/TranslationRefinement-holds`

**signature:** holds : Direction×(I→𝒫(OS))×(I→𝒫(OT))×(OS×OT→Prop)→Prop

**description:** Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors.

**precondition:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**postcondition:** TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).

**totality:** Total mathematical predicate on supplied parameters; generally undecidable.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation

**sourceNote:** Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.

**provenanceKind:** adapted

## Axioms and defining rules

<a id="node-urn-csabs-axiom-TranslationRefinement-coverage"></a>

### directional coverage definition

`urn:csabs:axiom/TranslationRefinement-coverage`

**description:** Defining rule for the explicitly scoped profile.

**statement:** TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).

**formalStatement:** TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**ruleRole:** defining-rule

**notationLanguage:** informal mathematical Unicode

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation

**sourceNote:** Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.

**provenanceKind:** adapted

**reviewStatus:** Defining constraint; concrete model-satisfaction theorem registered separately, not a proof of the axiom as a universal assertion.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-TranslationRefinement-model-satisfaction"></a>

### model satisfaction

`urn:csabs:theorem/TranslationRefinement-model-satisfaction`

**description:** The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.

**statement:** The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.

**formalStatement:** The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [directional coverage definition](TranslationRefinement.md#node-urn-csabs-axiom-TranslationRefinement-coverage)

**proofSketch:** Choose the same Unit observation in either direction; () witnesses nonemptiness.

**reviewStatus:** Registered Lean witness; inspect fresh compiler and axiom audit report.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; Pinned Mathlib relation closure definitions; path: lean/.lake/packages/mathlib/Mathlib/Logic/Relation.lean; accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization

**sourceNote:** Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.

**provenanceKind:** derived

#### Mathematical formulation

The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.

**Lean formulation** (in its source module context):

```lean
(∀ d, Catalog.Translation.TranslationRefinement d (fun (_ : Unit) => {o : Unit | o = ()}) (fun (_ : Unit) => {o : Unit | o = ()}) Eq) ∧ (∃ o : Unit, o = ())
```

**Source:** [`Catalog.Translation.translation_model`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** I=OS=OT=Unit, behavior sets are singleton (), Q=Eq; proves both coverage directions and a behavior witness.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/TranslationRefinement-coverage": "Unfold directional coverage with Q source first."
}
```

<a id="node-urn-csabs-theorem-TranslationRefinement-direction-separation"></a>

### direction separation

`urn:csabs:theorem/TranslationRefinement-direction-separation`

**description:** With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.

**statement:** With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.

**formalStatement:** With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [directional coverage definition](TranslationRefinement.md#node-urn-csabs-axiom-TranslationRefinement-coverage)

**proofSketch:** Forward chooses the same observation; backward would require false=true to cover true.

**reviewStatus:** Registered Lean witness; inspect fresh compiler and axiom audit report.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; Pinned Mathlib relation closure definitions; path: lean/.lake/packages/mathlib/Mathlib/Logic/Relation.lean; accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization

**sourceNote:** Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.

**provenanceKind:** derived

#### Mathematical formulation

With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.

**Lean formulation** (in its source module context):

```lean
Catalog.Translation.TranslationRefinement .forward (fun (_ : Unit) => {b : Bool | b = false}) (fun (_ : Unit) => Set.univ) Eq ∧ ¬ Catalog.Translation.TranslationRefinement .backward (fun (_ : Unit) => {b : Bool | b = false}) (fun (_ : Unit) => Set.univ) Eq
```

**Source:** [`Catalog.Translation.forward_not_backward`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** I=Unit, OS=OT=Bool, literal behavior sets; a compiled direction counterexample, not a target language semantics.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/TranslationRefinement-coverage": "Unfold directional coverage with Q source first."
}
```

## Concept provenance

- [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation

**sourceNote:** Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/TranslationRefinement",
    "type": "Concept",
    "shortForm": "TranslationRefinement",
    "fullName": "Observation-parametric translation refinement",
    "synonyms": [
      "Relational behavior translation",
      "Directional observation coverage"
    ],
    "category": [
      "urn:csabs:category/compiler-transformations"
    ],
    "kind": "urn:csabs:kind/relation",
    "definition": "Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors.",
    "notation": "TR_d(BS,BT,Q)",
    "axiomBasis": "TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).",
    "basisKind": "relational-structural-definition",
    "basisScope": "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Scoped constructed profile with registered Lean models and witnesses; see individual propositions and limits.",
    "requiresConcept": [
      "urn:csabs:concept/Relation",
      "urn:csabs:concept/Set"
    ],
    "relatedConcept": [
      "urn:csabs:concept/BehaviorRefinement",
      "urn:csabs:concept/Simulation",
      "urn:csabs:concept/ControlFlowRefinement",
      "urn:csabs:concept/StateRepresentation"
    ],
    "mathematicalFormulation": "Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors. TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "verificationObligation": [
      "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
      "Instantiate language versions, source/target inputs and outcomes, semantic gaps, Q, and permitted behaviors before claiming a concrete translation correct. Q can relate numeric encodings, traces, heaps or exceptional outcomes only when those observations are explicitly modeled. Do not confuse source coverage with target inclusion."
    ],
    "source": [
      "urn:csabs:source/translation-compcert-smallstep"
    ],
    "sourceLocator": "Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation",
    "sourceNote": "Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.TranslationRefinement",
    "formulationScope": "model",
    "leanModelMapping": "Source-first Q and explicit direction over I-indexed supplied behavior sets.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "def TranslationRefinement {I : Type u} {OS : Type v} {OT : Type w}\n    (d : Direction) (bs : I → Set OS) (bt : I → Set OT) (Q : OS → OT → Prop) : Prop :=\n  match d with\n  | .forward => ∀ i os, bs i os → ∃ ot, bt i ot ∧ Q os ot\n  | .backward => ∀ i ot, bt i ot → ∃ os, bs i os ∧ Q os ot",
    "hasOperation": [
      "urn:csabs:operation/TranslationRefinement-holds"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/TranslationRefinement-coverage"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/TranslationRefinement-model-satisfaction",
      "urn:csabs:theorem/TranslationRefinement-direction-separation"
    ],
    "hasLaw": []
  },
  {
    "id": "urn:csabs:operation/TranslationRefinement-holds",
    "type": "Operation",
    "name": "holds",
    "signature": "holds : Direction×(I→𝒫(OS))×(I→𝒫(OT))×(OS×OT→Prop)→Prop",
    "description": "Directional coverage between supplied source and target behavior semantics indexed by the same admissible inputs, using an arbitrary heterogeneous observation relation. Forward covers source behaviors; backward covers target behaviors.",
    "concept": "urn:csabs:concept/TranslationRefinement",
    "precondition": "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "postcondition": "TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).",
    "totality": "Total mathematical predicate on supplied parameters; generally undecidable.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep"
    ],
    "sourceLocator": "Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation",
    "sourceNote": "Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/TranslationRefinement-coverage",
    "type": "Axiom",
    "name": "directional coverage definition",
    "description": "Defining rule for the explicitly scoped profile.",
    "statement": "TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).",
    "formalStatement": "TR_forward ⇔ ∀i,os∈BS(i),∃ot∈BT(i),Q(os,ot); TR_backward ⇔ ∀i,ot∈BT(i),∃os∈BS(i),Q(os,ot).",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/TranslationRefinement"
    ],
    "ruleRole": "defining-rule",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep"
    ],
    "sourceLocator": "Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation",
    "sourceNote": "Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.",
    "provenanceKind": "adapted",
    "reviewStatus": "Defining constraint; concrete model-satisfaction theorem registered separately, not a proof of the axiom as a universal assertion."
  },
  {
    "id": "urn:csabs:theorem/TranslationRefinement-model-satisfaction",
    "type": "Theorem",
    "name": "model satisfaction",
    "description": "The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.",
    "statement": "The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.",
    "formalStatement": "The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/TranslationRefinement"
    ],
    "dependsOn": [
      "urn:csabs:axiom/TranslationRefinement-coverage"
    ],
    "proofSketch": "Choose the same Unit observation in either direction; () witnesses nonemptiness.",
    "mathematicalFormulation": "The nonempty singleton behavior semantics with Q equality satisfies both directional coverage definitions.",
    "reviewStatus": "Registered Lean witness; inspect fresh compiler and axiom audit report.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep",
      "urn:csabs:source/translation-mathlib-relation"
    ],
    "sourceLocator": "Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization",
    "sourceNote": "Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.translation_model",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "I=OS=OT=Unit, behavior sets are singleton (), Q=Eq; proves both coverage directions and a behavior witness.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "(∀ d, Catalog.Translation.TranslationRefinement d (fun (_ : Unit) => {o : Unit | o = ()}) (fun (_ : Unit) => {o : Unit | o = ()}) Eq) ∧ (∃ o : Unit, o = ())",
    "leanPremiseMapping": "{\"urn:csabs:axiom/TranslationRefinement-coverage\": \"Unfold directional coverage with Q source first.\"}"
  },
  {
    "id": "urn:csabs:theorem/TranslationRefinement-direction-separation",
    "type": "Theorem",
    "name": "direction separation",
    "description": "With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.",
    "statement": "With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.",
    "formalStatement": "With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/TranslationRefinement"
    ],
    "dependsOn": [
      "urn:csabs:axiom/TranslationRefinement-coverage"
    ],
    "proofSketch": "Forward chooses the same observation; backward would require false=true to cover true.",
    "mathematicalFormulation": "With BS={false}, BT={false,true}, and Q equality, forward coverage holds and backward coverage fails.",
    "reviewStatus": "Registered Lean witness; inspect fresh compiler and axiom audit report.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep",
      "urn:csabs:source/translation-mathlib-relation"
    ],
    "sourceLocator": "Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization",
    "sourceNote": "Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.forward_not_backward",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "I=Unit, OS=OT=Bool, literal behavior sets; a compiled direction counterexample, not a target language semantics.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "Catalog.Translation.TranslationRefinement .forward (fun (_ : Unit) => {b : Bool | b = false}) (fun (_ : Unit) => Set.univ) Eq ∧ ¬ Catalog.Translation.TranslationRefinement .backward (fun (_ : Unit) => {b : Bool | b = false}) (fun (_ : Unit) => Set.univ) Eq",
    "leanPremiseMapping": "{\"urn:csabs:axiom/TranslationRefinement-coverage\": \"Unfold directional coverage with Q source first.\"}"
  }
]
```
<!-- graph-record:end -->
