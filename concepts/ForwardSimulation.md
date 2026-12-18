# Forward simulation (strong finite-final-outcome profile)

A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement.

**Notation:** FS(S,T,Q,R)

**Stable ID:** `urn:csabs:concept/ForwardSimulation`

**Categories:** Programming-language semantics → Compiler transformations

**Kind:** Relation

**Prerequisites:** [Transition System](TransitionSystem.md), [Observation-parametric translation refinement](TranslationRefinement.md)

**Specializes:** [Observation-parametric translation refinement](TranslationRefinement.md)

**Related concepts:** [Observable behavior refinement (ObservationalRefinement)](BehaviorRefinement.md), [Simulation](Simulation.md), [CFG refinement with path correspondence and progress](ControlFlowRefinement.md), [Observable state representation relation](StateRepresentation.md)

**Synonyms:** Source-step translation simulation; Strong forward translation simulation

## Mathematical formulation

A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement. Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**Lean formulation** (in its source module context):

```lean
structure ForwardSimulation {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)
    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where
  initial : ∀ i a, s.initial i a → ∃ b, t.initial i b ∧ R a b
  step : ∀ a b, R a b → ∀ a', s.step a a' → ∃ b', t.step b b' ∧ R a' b'
  final : ∀ a b, R a b → ∀ os, s.final a os → ∃ ot, t.final b ot ∧ Q os ot
```

**Source:** [`Catalog.Translation.ForwardSimulation`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** Supplied source/target transition semantics, state relation R:S×T→Prop and observation relation Q:OS×OT→Prop; initial, strong step, final clauses exactly as the selected basis.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).

**basisKind:** relational-structural-definition

**basisScope:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**specializationNote:** Project supplied semantics to B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}; fix direction forward. The initial/step/final diagram supplies a sufficient stronger predicate; the adequacy theorem establishes parent coverage under this carrier/operation mapping. No automatic axiom inheritance or claim about all behaviors.

**verificationObligation:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.; Instantiate language versions, source/target inputs and outcomes, semantic gaps, Q, and permitted behaviors before claiming a concrete translation correct. Q can relate numeric encodings, traces, heaps or exceptional outcomes only when those observations are explicitly modeled. Do not confuse source coverage with target inclusion.

**reviewStatus:** Scoped constructed profile with registered Lean models and witnesses; see individual propositions and limits.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-ForwardSimulation-holds"></a>

### holds

`urn:csabs:operation/ForwardSimulation-holds`

**signature:** holds : Semantics(I,S,OS)×Semantics(I,T,OT)×(OS×OT→Prop)×(S×T→Prop)→Prop

**description:** A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement.

**precondition:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**postcondition:** Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).

**totality:** Total mathematical predicate on supplied parameters; generally undecidable.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation

**sourceNote:** Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.

**provenanceKind:** adapted

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ForwardSimulation-diagram"></a>

### initial-step-final diagram

`urn:csabs:axiom/ForwardSimulation-diagram`

**description:** Defining rule for the explicitly scoped profile.

**statement:** Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).

**formalStatement:** Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).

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

<a id="node-urn-csabs-theorem-ForwardSimulation-model-satisfaction"></a>

### model satisfaction

`urn:csabs:theorem/ForwardSimulation-model-satisfaction`

**description:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**statement:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**formalStatement:** The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [initial-step-final diagram](ForwardSimulation.md#node-urn-csabs-axiom-ForwardSimulation-diagram)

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
Catalog.Translation.ForwardSimulation Catalog.Translation.unitSemantics Catalog.Translation.unitSemantics Eq Eq ∧ Catalog.Translation.finalBehaviors Catalog.Translation.unitSemantics () ()
```

**Source:** [`Catalog.Translation.forward_model`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** All carriers Unit, initial/step/final=True, R=Q=Eq; concrete simultaneous basis satisfaction and nonempty final behaviors, without assumed law fields.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ForwardSimulation-diagram": "Instantiate or eliminate initial/step/final clauses exactly as declared."
}
```

<a id="node-urn-csabs-theorem-ForwardSimulation-adequacy"></a>

### adequacy

`urn:csabs:theorem/ForwardSimulation-adequacy`

**description:** ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**statement:** ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**formalStatement:** ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.

**assumptions:** I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.

**dependsOn:** [initial-step-final diagram](ForwardSimulation.md#node-urn-csabs-axiom-ForwardSimulation-diagram); [directional coverage definition](TranslationRefinement.md#node-urn-csabs-axiom-TranslationRefinement-coverage)

**proofSketch:** Match an initial state; induction on finite reflexive-transitive paths lifts the step clause; use the final clause to produce a Q-related result.

**reviewStatus:** Registered Lean witness; inspect fresh compiler and axiom audit report.

**source:** [CompCert Smallstep: forward and backward simulation properties](https://compcert.org/doc/html/compcert.common.Smallstep.html); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; Pinned Mathlib relation closure definitions; path: lean/.lake/packages/mathlib/Mathlib/Logic/Relation.lean; accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization

**sourceNote:** Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.

**provenanceKind:** derived

#### Mathematical formulation

ForwardSimulation(S,T,Q,R) implies TR\_forward(B\_S,B\_T,Q) for B\_X(i)={o | ∃a,b,InitX(i,a)∧a→X\* b∧FinalX(b,o)}.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} {S : Type v} {T : Type w} {OS OT : Type x} {s : Catalog.Translation.Semantics I S OS} {t : Catalog.Translation.Semantics I T OT} {Q : OS → OT → Prop} {R : S → T → Prop}, Catalog.Translation.ForwardSimulation s t Q R → Catalog.Translation.TranslationRefinement .forward (Catalog.Translation.finalBehaviors s) (Catalog.Translation.finalBehaviors t) Q
```

**Source:** [`Catalog.Translation.forward_adequacy`](../lean/Catalog/TranslationRefinement.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** Finite designated final outcomes of supplied semantics. Expected proposition quantifies different state carriers and a common universe for potentially different OS/OT; implementation is independently universe-polymorphic. No step labels, divergence or stuck-run preservation asserted.

**Limits:** Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ForwardSimulation-diagram": "Instantiate or eliminate initial/step/final clauses exactly as declared.",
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
    "id": "urn:csabs:concept/ForwardSimulation",
    "type": "Concept",
    "shortForm": "ForwardSimulation",
    "fullName": "Forward simulation (strong finite-final-outcome profile)",
    "synonyms": [
      "Source-step translation simulation",
      "Strong forward translation simulation"
    ],
    "category": [
      "urn:csabs:category/compiler-transformations"
    ],
    "kind": "urn:csabs:kind/relation",
    "definition": "A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement.",
    "notation": "FS(S,T,Q,R)",
    "axiomBasis": "Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).",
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
    "mathematicalFormulation": "A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement. Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot). I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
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
    "specializationNote": "Project supplied semantics to B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}; fix direction forward. The initial/step/final diagram supplies a sufficient stronger predicate; the adequacy theorem establishes parent coverage under this carrier/operation mapping. No automatic axiom inheritance or claim about all behaviors.",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.ForwardSimulation",
    "formulationScope": "model",
    "leanModelMapping": "Supplied source/target transition semantics, state relation R:S×T→Prop and observation relation Q:OS×OT→Prop; initial, strong step, final clauses exactly as the selected basis.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "structure ForwardSimulation {I : Type u} {S : Type v} {T : Type w}\n    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)\n    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where\n  initial : ∀ i a, s.initial i a → ∃ b, t.initial i b ∧ R a b\n  step : ∀ a b, R a b → ∀ a', s.step a a' → ∃ b', t.step b b' ∧ R a' b'\n  final : ∀ a b, R a b → ∀ os, s.final a os → ∃ ot, t.final b ot ∧ Q os ot",
    "hasOperation": [
      "urn:csabs:operation/ForwardSimulation-holds"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ForwardSimulation-diagram"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/ForwardSimulation-model-satisfaction",
      "urn:csabs:theorem/ForwardSimulation-adequacy"
    ],
    "hasLaw": []
  },
  {
    "id": "urn:csabs:operation/ForwardSimulation-holds",
    "type": "Operation",
    "name": "holds",
    "signature": "holds : Semantics(I,S,OS)×Semantics(I,T,OT)×(OS×OT→Prop)×(S×T→Prop)→Prop",
    "description": "A source-step simulation with initial-state coverage and related final observations; its finite-outcome projection specializes forward TranslationRefinement.",
    "concept": "urn:csabs:concept/ForwardSimulation",
    "precondition": "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed.",
    "postcondition": "Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).",
    "totality": "Total mathematical predicate on supplied parameters; generally undecidable.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep"
    ],
    "sourceLocator": "Smallstep: fsim_properties and bsim_properties; strong one-step finite-final-outcome adaptation",
    "sourceNote": "Constructed observation-relational profile adapted from initial/step/final simulation diagrams. Q replaces equal results; arbitrary behavior sets and explicit coverage direction are editorial generalizations. CompCert ranked weak steps, safety, progress, events and public symbols are not claimed to be preserved by this smaller profile.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/ForwardSimulation-diagram",
    "type": "Axiom",
    "name": "initial-step-final diagram",
    "description": "Defining rule for the explicitly scoped profile.",
    "statement": "Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).",
    "formalStatement": "Initial: ∀i,s,InitS(i,s)⇒∃t,InitT(i,t)∧R(s,t). Step: R(s,t)∧s→S s′⇒∃t′,t→T t′∧R(s′,t′). Final: R(s,t)∧FinalS(s,os)⇒∃ot,FinalT(t,ot)∧Q(os,ot).",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/ForwardSimulation"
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
    "id": "urn:csabs:theorem/ForwardSimulation-model-satisfaction",
    "type": "Theorem",
    "name": "model satisfaction",
    "description": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "statement": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "formalStatement": "The Unit-state semantics with all initial, step and final predicates true and R=Q=equality satisfies the full simulation basis and has a final behavior.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/ForwardSimulation"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ForwardSimulation-diagram"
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
    "formulationLocator": "Catalog.Translation.forward_model",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "All carriers Unit, initial/step/final=True, R=Q=Eq; concrete simultaneous basis satisfaction and nonempty final behaviors, without assumed law fields.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "Catalog.Translation.ForwardSimulation Catalog.Translation.unitSemantics Catalog.Translation.unitSemantics Eq Eq ∧ Catalog.Translation.finalBehaviors Catalog.Translation.unitSemantics () ()",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ForwardSimulation-diagram\": \"Instantiate or eliminate initial/step/final clauses exactly as declared.\"}"
  },
  {
    "id": "urn:csabs:theorem/ForwardSimulation-adequacy",
    "type": "Theorem",
    "name": "adequacy",
    "description": "ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "statement": "ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "formalStatement": "ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "assumptions": [
      "I is a common admissible input carrier (encode paired input representations in I when needed); source and target observation carriers may differ. Q : OS×OT→Prop always has source first. No totality, functionality or equivalence of Q is assumed. Behavior sets are supplied; empty sets are literal absence of modeled behavior and must not silently represent UB, unsupported syntax or timeout. Parent coverage is meaningful for any supplied behavior universe; the simulation profiles and adequacy theorems below specialize it to finite final outcomes. A final predicate is designated independently of terminality; no implicit progress or terminal-state axiom. Nondeterminism is allowed."
    ],
    "appliesTo": [
      "urn:csabs:concept/ForwardSimulation"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ForwardSimulation-diagram",
      "urn:csabs:axiom/TranslationRefinement-coverage"
    ],
    "proofSketch": "Match an initial state; induction on finite reflexive-transitive paths lifts the step clause; use the final clause to produce a Q-related result.",
    "mathematicalFormulation": "ForwardSimulation(S,T,Q,R) implies TR_forward(B_S,B_T,Q) for B_X(i)={o | ∃a,b,InitX(i,a)∧a→X* b∧FinalX(b,o)}.",
    "reviewStatus": "Registered Lean witness; inspect fresh compiler and axiom audit report.",
    "source": [
      "urn:csabs:source/translation-compcert-smallstep",
      "urn:csabs:source/translation-mathlib-relation"
    ],
    "sourceLocator": "Smallstep: simulation diagram adaptation; Mathlib Logic/Relation.lean: ReflTransGen.refl and ReflTransGen.tail; explicit construction in local formalization",
    "sourceNote": "Derived within the stated model from the listed defining premises; not attributed as a verbatim CompCert theorem.",
    "provenanceKind": "derived",
    "formulationSource": "urn:csabs:source/translation-lean",
    "formulationLocator": "Catalog.Translation.forward_adequacy",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Finite designated final outcomes of supplied semantics. Expected proposition quantifies different state carriers and a common universe for potentially different OS/OT; implementation is independently universe-polymorphic. No step labels, divergence or stuck-run preservation asserted.",
    "leanModelLimitations": "Supplied mathematical semantics only; no concrete transpiler correctness. Simulations cover strong one-step matching and finite designated final outcomes only, not divergence, weak/stuttering steps, fairness, UB, exceptions or runtime adequacy unless separately encoded and proved. Equality of states is Lean equality; observation comparison is the explicit relation Q.",
    "leanFormulation": "∀ {I : Type u} {S : Type v} {T : Type w} {OS OT : Type x} {s : Catalog.Translation.Semantics I S OS} {t : Catalog.Translation.Semantics I T OT} {Q : OS → OT → Prop} {R : S → T → Prop}, Catalog.Translation.ForwardSimulation s t Q R → Catalog.Translation.TranslationRefinement .forward (Catalog.Translation.finalBehaviors s) (Catalog.Translation.finalBehaviors t) Q",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ForwardSimulation-diagram\": \"Instantiate or eliminate initial/step/final clauses exactly as declared.\", \"urn:csabs:axiom/TranslationRefinement-coverage\": \"Unfold directional coverage with Q source first.\"}"
  }
]
```
<!-- graph-record:end -->
