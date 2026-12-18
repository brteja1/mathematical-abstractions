# Backward simulation (strong finite-final-outcome profile)

A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement.

**Notation:** BS(S,T,Q,R)

**Stable ID:** `urn:csabs:concept/BackwardSimulation`

**Categories:** Programming-language semantics → Compiler transformations

**Kind:** Relation

**Prerequisites:** [Transition System](TransitionSystem.md), [Observation-parametric translation refinement](TranslationRefinement.md)

**Specializes:** [Observation-parametric translation refinement](TranslationRefinement.md)

**Related concepts:** [Observable behavior refinement (ObservationalRefinement)](BehaviorRefinement.md), [Simulation](Simulation.md), [CFG refinement with path correspondence and progress](ControlFlowRefinement.md), [Observable state representation relation](StateRepresentation.md)

**Synonyms:** Target-step translation simulation; Strong backward translation simulation

## Mathematical formulation

A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement. Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**Lean formulation** (in its source module context):

```lean
structure BackwardSimulation {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)
    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where
  initial : ∀ i b, t.initial i b → ∃ a, s.initial i a ∧ R a b
  step : ∀ a b, R a b → ∀ b', t.step b b' → ∃ a', s.step a a' ∧ R a' b'
  final : ∀ a b, R a b → ∀ ot, t.final b ot → ∃ os, s.final a os ∧ Q os ot
```

**Source:** [`Catalog.Translation.BackwardSimulation`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** Supplied source/target transition semantics, state relation R:S×T→Prop and observation relation Q:OS×OT→Prop; initial, strong step, final clauses exactly as the selected basis.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).

**basisKind:** relational-structural-definition

**basisScope:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**specializationNote:** Project supplied semantics to B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}; fix direction backward. The initial/step/final diagram supplies a sufficient stronger predicate; the adequacy theorem establishes parent coverage under this carrier/operation mapping. No automatic axiom inheritance or claim about all behaviors.

**verificationObligation:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.; Instantiate language versions, source/target inputs and outcomes, semantic gaps, Q, and permitted behaviors before claiming a concrete translation correct. Q can relate numeric encodings, traces, heaps or exceptional outcomes only when those observations are explicitly modeled. Do not confuse source coverage with target inclusion.

**reviewStatus:** Scoped constructed profile with registered Lean models and witnesses; see individual propositions and limits.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-BackwardSimulation-holds"></a>

### holds

`urn:csabs:operation/BackwardSimulation-holds`

**signature:** holds : Semantics(I,S,OS)×Semantics(I,T,OT)×(OS×OT→Prop)×(S×T→Prop)→Prop

**description:** A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement.

**precondition:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**postcondition:** Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).

**totality:** Total mathematical predicate on supplied parameters; generally undecidable.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation

**sourceNote:** Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.

**provenanceKind:** adapted

## Axioms and defining rules

<a id="node-urn-csabs-axiom-BackwardSimulation-diagram"></a>

### initial-step-final diagram

`urn:csabs:axiom/BackwardSimulation-diagram`

**description:** Defining rule for the explicitly scoped profile.

**statement:** Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).

**formalStatement:** Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).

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

<a id="node-urn-csabs-theorem-BackwardSimulation-model-satisfaction"></a>

### model satisfaction

`urn:csabs:theorem/BackwardSimulation-model-satisfaction`

**description:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**statement:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**formalStatement:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [initial-step-final diagram](BackwardSimulation.md#node-urn-csabs-axiom-BackwardSimulation-diagram)

**proofSketch:** Choose the matching Unit state/observation for every clause; zero steps gives a final behavior.

**reviewStatus:** Registered Lean witness; inspect fresh compiler and axiom audit report.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; Pinned Mathlib relation closure definitions; path: lean/.lake/packages/mathlib/Mathlib/Logic/Relation.lean; accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization

**sourceNote:** Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.

**provenanceKind:** derived

#### Mathematical formulation

The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**Lean formulation** (in its source module context):

```lean
Catalog.Translation.BackwardSimulation Catalog.Translation.unitSemantics Catalog.Translation.unitSemantics Eq Eq ∧ Catalog.Translation.finalBehaviors Catalog.Translation.unitSemantics () ()
```

**Source:** [`Catalog.Translation.backward_model`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** All carriers Unit, initial/step/final=True, R=Q=Eq; concrete simultaneous basis satisfaction and nonempty final behaviors, without assumed law fields.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/BackwardSimulation-diagram": "Instantiate or eliminate initial/step/final clauses exactly as declared."
}
```

<a id="node-urn-csabs-theorem-BackwardSimulation-adequacy"></a>

### adequacy

`urn:csabs:theorem/BackwardSimulation-adequacy`

**description:** BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**statement:** BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**formalStatement:** BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [initial-step-final diagram](BackwardSimulation.md#node-urn-csabs-axiom-BackwardSimulation-diagram); [directional coverage definition](TranslationRefinement.md#node-urn-csabs-axiom-TranslationRefinement-coverage)

**proofSketch:** Match an initial state; induction on finite reflexive-transitive paths lifts the step clause; use the final clause to produce a Q-related result.

**reviewStatus:** Registered Lean witness; inspect fresh compiler and axiom audit report.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; Pinned Mathlib relation closure definitions; path: lean/.lake/packages/mathlib/Mathlib/Logic/Relation.lean; accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization

**sourceNote:** Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.

**provenanceKind:** derived

#### Mathematical formulation

BackwardSimulation(S,T,Q,R) implies TR\_backward(B\_S,B\_T,Q) for B\_X(i)={o | ∃a,b,InitX(i,a)∧a→X\* b∧FinalX(b,o)}.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} {S : Type v} {T : Type w} {OS OT : Type x} {s : Catalog.Translation.Semantics I S OS} {t : Catalog.Translation.Semantics I T OT} {Q : OS → OT → Prop} {R : S → T → Prop}, Catalog.Translation.BackwardSimulation s t Q R → Catalog.Translation.TranslationRefinement .backward (Catalog.Translation.finalBehaviors s) (Catalog.Translation.finalBehaviors t) Q
```

**Source:** [`Catalog.Translation.backward_adequacy`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** Finite designated final outcomes of supplied semantics. Expected proposition quantifies different state carriers and a common universe for potentially different OS/OT; implementation is independently universe-polymorphic. No step labels, divergence or stuck-run preservation asserted.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/BackwardSimulation-diagram": "Instantiate or eliminate initial/step/final clauses exactly as declared.",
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
    "id": "urn:csabs:concept/BackwardSimulation",
    "type": "Concept",
    "shortForm": "BackwardSimulation",
    "fullName": "Backward simulation (strong finite-final-outcome profile)",
    "synonyms": [
      "Target-step translation simulation",
      "Strong backward translation simulation"
    ],
    "category": [
      "urn:csabs:category/compiler-transformations"
    ],
    "kind": "urn:csabs:kind/relation",
    "definition": "A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement.",
    "notation": "BS(S,T,Q,R)",
    "axiomBasis": "Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).",
    "basisKind": "relational-structural-definition",
    "basisScope": "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Scoped constructed profile with registered Lean models and witnesses; see individual propositions and limits.",
    "requiresConcept": [
      "urn:csabs:concept/TransitionSystem",
      "urn:csabs:concept/TranslationRefinement"
    ],
    "relatedConcept": [
      "urn:csabs:concept/BehaviorRefinement",
      "urn:csabs:concept/Simulation",
      "urn:csabs:concept/ControlFlowRefinement",
      "urn:csabs:concept/StateRepresentation"
    ],
    "mathematicalFormulation": "A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement. Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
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
    "specializationOf": [
      "urn:csabs:concept/TranslationRefinement"
    ],
    "specializationNote": "Project supplied semantics to B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}; fix direction backward. The initial/step/final diagram supplies a sufficient stronger predicate; the adequacy theorem establishes parent coverage under this carrier/operation mapping. No automatic axiom inheritance or claim about all behaviors.",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.BackwardSimulation",
    "formulationScope": "model",
    "leanModelMapping": "Supplied source/target transition semantics, state relation R:S×T→Prop and observation relation Q:OS×OT→Prop; initial, strong step, final clauses exactly as the selected basis.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "structure BackwardSimulation {I : Type u} {S : Type v} {T : Type w}\n    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)\n    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where\n  initial : ∀ i b, t.initial i b → ∃ a, s.initial i a ∧ R a b\n  step : ∀ a b, R a b → ∀ b', t.step b b' → ∃ a', s.step a a' ∧ R a' b'\n  final : ∀ a b, R a b → ∀ ot, t.final b ot → ∃ os, s.final a os ∧ Q os ot",
    "hasOperation": [
      "urn:csabs:operation/BackwardSimulation-holds"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/BackwardSimulation-diagram"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/BackwardSimulation-model-satisfaction",
      "urn:csabs:theorem/BackwardSimulation-adequacy"
    ],
    "hasLaw": []
  },
  {
    "id": "urn:csabs:operation/BackwardSimulation-holds",
    "type": "Operation",
    "name": "holds",
    "signature": "holds : Semantics(I,S,OS)×Semantics(I,T,OT)×(OS×OT→Prop)×(S×T→Prop)→Prop",
    "description": "A target-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes backward TranslationRefinement.",
    "concept": "urn:csabs:concept/BackwardSimulation",
    "precondition": "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "postcondition": "Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).",
    "totality": "Total mathematical predicate on supplied parameters; generally undecidable.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep"
    ],
    "sourceLocator": "Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation",
    "sourceNote": "Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/BackwardSimulation-diagram",
    "type": "Axiom",
    "name": "initial-step-final diagram",
    "description": "Defining rule for the explicitly scoped profile.",
    "statement": "Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).",
    "formalStatement": "Initial: ∀i,t,InitT(i,t)⇒∃s,InitS(i,s)∧R(s,t). Step: R(s,t)∧t→T t′⇒∃s′,s→S s′∧R(s′,t′). Final: R(s,t)∧FinalT(t,ot)⇒∃os,FinalS(s,os)∧Q(os,ot).",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/BackwardSimulation"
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
    "id": "urn:csabs:theorem/BackwardSimulation-model-satisfaction",
    "type": "Theorem",
    "name": "model satisfaction",
    "description": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "statement": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "formalStatement": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/BackwardSimulation"
    ],
    "dependsOn": [
      "urn:csabs:axiom/BackwardSimulation-diagram"
    ],
    "proofSketch": "Choose the matching Unit state/observation for every clause; zero steps gives a final behavior.",
    "mathematicalFormulation": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "reviewStatus": "Registered Lean witness; inspect fresh compiler and axiom audit report.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep",
      "urn:csabs:source/translation-mathlib-relation"
    ],
    "sourceLocator": "Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization",
    "sourceNote": "Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.backward_model",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "All carriers Unit, initial/step/final=True, R=Q=Eq; concrete simultaneous basis satisfaction and nonempty final behaviors, without assumed law fields.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "Catalog.Translation.BackwardSimulation Catalog.Translation.unitSemantics Catalog.Translation.unitSemantics Eq Eq ∧ Catalog.Translation.finalBehaviors Catalog.Translation.unitSemantics () ()",
    "leanPremiseMapping": "{\"urn:csabs:axiom/BackwardSimulation-diagram\": \"Instantiate or eliminate initial/step/final clauses exactly as declared.\"}"
  },
  {
    "id": "urn:csabs:theorem/BackwardSimulation-adequacy",
    "type": "Theorem",
    "name": "adequacy",
    "description": "BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "statement": "BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "formalStatement": "BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/BackwardSimulation"
    ],
    "dependsOn": [
      "urn:csabs:axiom/BackwardSimulation-diagram",
      "urn:csabs:axiom/TranslationRefinement-coverage"
    ],
    "proofSketch": "Match an initial state; induction on finite reflexive-transitive paths lifts the step clause; use the final clause to produce a Q-related result.",
    "mathematicalFormulation": "BackwardSimulation(S,T,Q,R) implies TR_backward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "reviewStatus": "Registered Lean witness; inspect fresh compiler and axiom audit report.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep",
      "urn:csabs:source/translation-mathlib-relation"
    ],
    "sourceLocator": "Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization",
    "sourceNote": "Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.backward_adequacy",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Finite designated final outcomes of supplied semantics. Expected proposition quantifies different state carriers and a common universe for potentially different OS/OT; implementation is independently universe-polymorphic. No step labels, divergence or stuck-run preservation asserted.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "∀ {I : Type u} {S : Type v} {T : Type w} {OS OT : Type x} {s : Catalog.Translation.Semantics I S OS} {t : Catalog.Translation.Semantics I T OT} {Q : OS → OT → Prop} {R : S → T → Prop}, Catalog.Translation.BackwardSimulation s t Q R → Catalog.Translation.TranslationRefinement .backward (Catalog.Translation.finalBehaviors s) (Catalog.Translation.finalBehaviors t) Q",
    "leanPremiseMapping": "{\"urn:csabs:axiom/BackwardSimulation-diagram\": \"Instantiate or eliminate initial/step/final clauses exactly as declared.\", \"urn:csabs:axiom/TranslationRefinement-coverage\": \"Unfold directional coverage with Q source first.\"}"
  }
]
```
<!-- graph-record:end -->
