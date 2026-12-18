# Pure model–view–update UI kernel

A UI state machine with an initial state, a total message-driven update function and a pure state-to-view observation. Finite message lists run in order.

**Notation:** (S,M,V,s₀,update,view)

**Stable ID:** `urn:csabs:concept/ModelViewUpdate`

**Categories:** Behavior and transition systems → User interface design, Behavior and transition systems, Programming-language semantics

**Kind:** semantic-model

**Specializes:** [Action-labelled transition system with initial states](LabelledTransitionSystem.md)

**Related concepts:** [Finite ordered widget composition tree](WidgetTree.md)

**Synonyms:** MVU UI kernel; Pure Elm architecture kernel

## Backlinks

- [Model–view–controller (synchronous observation profile)](ModelViewController.md) — `relatedConcept`
- [Model–view–presenter (passive-view profile)](ModelViewPresenter.md) — `relatedConcept`
- [Model–view–viewmodel (one-way binding profile)](ModelViewViewModel.md) — `relatedConcept`
- [Finite ordered widget composition tree](WidgetTree.md) — `relatedConcept`

## Mathematical formulation

Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.

**Lean formulation** (in its source module context):

```lean
structure ModelViewUpdate (S : Type u) (Msg : Type v) (V : Type w) where
  initial : S
  update : Msg → S → S
  view : S → V
```

**Source:** [`Catalog.ModelViewUpdate`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** S is state, Msg message, V view observation; initial, update and view are actual total functions with Lean equality.

**Limits:** Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.

**basisKind:** extensional-structural-definition

**basisScope:** Pure sequential total functions with identity equality. No asynchronous effects, commands, subscriptions, event delivery, fairness or rendering guarantees. Empty message set allowed; S and V must admit the initial state and its view.

**specializationNote:** Instantiate parent states=S, labels=M, initial set={s₀}, and s —m→ t iff t=update(m,s). This deterministic total-action subclass additionally carries view:S→V; no parent laws transfer implicitly.

**reviewStatus:** Sourced profile reviewed; concrete model-satisfaction witness registered separately.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-ModelViewUpdate-initial"></a>

### initial

`urn:csabs:op/ModelViewUpdate-initial`

**signature:** 1 → S

**description:** Chosen initial model; initial rendered observation is view(s₀).

<a id="node-urn-csabs-op-ModelViewUpdate-update"></a>

### update

`urn:csabs:op/ModelViewUpdate-update`

**signature:** M × S → S

**description:** Total pure message handler.

<a id="node-urn-csabs-op-ModelViewUpdate-view"></a>

### view

`urn:csabs:op/ModelViewUpdate-view`

**signature:** S → V

**description:** Pure total observation; V may be a widget tree but is not required to be.

<a id="node-urn-csabs-op-ModelViewUpdate-step"></a>

### step

`urn:csabs:op/ModelViewUpdate-step`

**signature:** S × M × S → Prop

**description:** t=update(m,s); no hidden labels or effects.

<a id="node-urn-csabs-op-ModelViewUpdate-run"></a>

### run

`urn:csabs:op/ModelViewUpdate-run`

**signature:** S × List(M) → S

**description:** Left-to-right finite message execution; empty list returns the input state.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ModelViewUpdate-basis"></a>

### Pure transition and finite-word rules

`urn:csabs:axiom/ModelViewUpdate-basis`

**statement:** Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.

**formalStatement:** Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.

**assumptions:** Selected pure-total profile, with s₀∈S and the stated actual functions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Elm Guide: Buttons and the Elm Architecture](https://guide.elm-lang.org/architecture/buttons.html); accessedOn: 2026-12-02; sourceRole: consulted-pure-ui-kernel-reference

**sourceLocator:** Main, Model, View, Update and Overview

**sourceNote:** Abstracts the sandbox kernel to arbitrary state, message and observation sets; adds finite-word semantics.

**provenanceKind:** adapted

**ruleRole:** defining-constraint

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ModelViewUpdate-model-satisfaction"></a>

### Pure kernel satisfies transition basis

`urn:csabs:theorem/ModelViewUpdate-model-satisfaction`

**statement:** The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).

**formalStatement:** The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Elm Guide: Buttons and the Elm Architecture](https://guide.elm-lang.org/architecture/buttons.html); accessedOn: 2026-12-02; sourceRole: consulted-pure-ui-kernel-reference; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Elm Overview; Catalog.mvu_basis, Catalog.mvu_run_append

**sourceNote:** Derives finite-word and transition properties for the abstract pure kernel.

**provenanceKind:** derived

**dependsOn:** [Pure transition and finite-word rules](ModelViewUpdate.md#node-urn-csabs-axiom-ModelViewUpdate-basis)

#### Mathematical formulation

The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).

**Lean formulation** (in its source module context):

```lean
∀ {S : Type u} {Msg : Type v} {V : Type w} (ui : Catalog.ModelViewUpdate S Msg V), (∀ s, ui.run s [] = s) ∧
    (∀ s m ms, ui.run s (m :: ms) = ui.run (ui.update m s) ms) ∧
    (∀ s m, ∃! t, ui.step s m t)
```

**Source:** [`Catalog.mvu_basis`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** run recursively consumes List Msg; step s m t is equality to update m s, proving totality and determinism.

**Limits:** Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewUpdate-basis": "Run equations and unique successor are proved for function-based fields without assuming any target law."
}
```

<a id="node-urn-csabs-theorem-ModelViewUpdate-run-append"></a>

### Finite input concatenation law

`urn:csabs:theorem/ModelViewUpdate-run-append`

**statement:** run(s,xs++ys)=run(run(s,xs),ys).

**formalStatement:** run(s,xs++ys)=run(run(s,xs),ys).

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Elm Guide: Buttons and the Elm Architecture](https://guide.elm-lang.org/architecture/buttons.html); accessedOn: 2026-12-02; sourceRole: consulted-pure-ui-kernel-reference; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Elm Overview; Catalog.mvu_basis, Catalog.mvu_run_append

**sourceNote:** Derives finite-word and transition properties for the abstract pure kernel.

**provenanceKind:** derived

**dependsOn:** [Pure transition and finite-word rules](ModelViewUpdate.md#node-urn-csabs-axiom-ModelViewUpdate-basis)

#### Mathematical formulation

run(s,xs++ys)=run(run(s,xs),ys).

**Lean formulation** (in its source module context):

```lean
∀ {S : Type u} {Msg : Type v} {V : Type w} (ui : Catalog.ModelViewUpdate S Msg V) (s : S) (xs ys : List Msg), ui.run s (xs ++ ys) = ui.run (ui.run s xs) ys
```

**Source:** [`Catalog.mvu_run_append`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** Finite list concatenation corresponds to executing the first list then the second; structural induction on xs.

**Limits:** Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewUpdate-basis": "Use the nil/cons recursive definitions; generalize the intermediate state in list induction."
}
```

## Concept provenance

- [Elm Guide: Buttons and the Elm Architecture](https://guide.elm-lang.org/architecture/buttons.html); accessedOn: 2026-12-02; sourceRole: consulted-pure-ui-kernel-reference

**sourceLocator:** Main, Model, View, Update and Overview

**sourceNote:** Abstracts the sandbox kernel to arbitrary state, message and observation sets; adds finite-word semantics.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ModelViewUpdate",
    "type": "Concept",
    "shortForm": "ModelViewUpdate",
    "fullName": "Pure model–view–update UI kernel",
    "definition": "A UI state machine with an initial state, a total message-driven update function and a pure state-to-view observation. Finite message lists run in order.",
    "notation": "(S,M,V,s₀,update,view)",
    "synonyms": [
      "MVU UI kernel",
      "Pure Elm architecture kernel"
    ],
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/behavior",
      "urn:csabs:category/programming-semantics"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "axiomBasis": "Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Pure sequential total functions with identity equality. No asynchronous effects, commands, subscriptions, event delivery, fairness or rendering guarantees. Empty message set allowed; S and V must admit the initial state and its view.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced profile reviewed; concrete model-satisfaction witness registered separately.",
    "hasOperation": [
      "urn:csabs:op/ModelViewUpdate-initial",
      "urn:csabs:op/ModelViewUpdate-update",
      "urn:csabs:op/ModelViewUpdate-view",
      "urn:csabs:op/ModelViewUpdate-step",
      "urn:csabs:op/ModelViewUpdate-run"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ModelViewUpdate-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ModelViewUpdate-model-satisfaction",
      "urn:csabs:theorem/ModelViewUpdate-run-append"
    ],
    "mathematicalFormulation": "Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.",
    "source": [
      "urn:csabs:source/elm-sandbox-ui-2026-12-02"
    ],
    "sourceLocator": "Main, Model, View, Update and Overview",
    "sourceNote": "Abstracts the sandbox kernel to arbitrary state, message and observation sets; adds finite-word semantics.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/LabelledTransitionSystem"
    ],
    "specializationNote": "Instantiate parent states=S, labels=M, initial set={s₀}, and s —m→ t iff t=update(m,s). This deterministic total-action subclass additionally carries view:S→V; no parent laws transfer implicitly.",
    "relatedConcept": [
      "urn:csabs:concept/WidgetTree"
    ],
    "leanFormulation": "structure ModelViewUpdate (S : Type u) (Msg : Type v) (V : Type w) where\n  initial : S\n  update : Msg → S → S\n  view : S → V",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.ModelViewUpdate",
    "formulationScope": "model",
    "leanModelMapping": "S is state, Msg message, V view observation; initial, update and view are actual total functions with Lean equality.",
    "leanModelLimitations": "Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof."
  },
  {
    "id": "urn:csabs:op/ModelViewUpdate-initial",
    "type": "Operation",
    "name": "initial",
    "signature": "1 → S",
    "description": "Chosen initial model; initial rendered observation is view(s₀).",
    "concept": "urn:csabs:concept/ModelViewUpdate"
  },
  {
    "id": "urn:csabs:op/ModelViewUpdate-update",
    "type": "Operation",
    "name": "update",
    "signature": "M × S → S",
    "description": "Total pure message handler.",
    "concept": "urn:csabs:concept/ModelViewUpdate"
  },
  {
    "id": "urn:csabs:op/ModelViewUpdate-view",
    "type": "Operation",
    "name": "view",
    "signature": "S → V",
    "description": "Pure total observation; V may be a widget tree but is not required to be.",
    "concept": "urn:csabs:concept/ModelViewUpdate"
  },
  {
    "id": "urn:csabs:op/ModelViewUpdate-step",
    "type": "Operation",
    "name": "step",
    "signature": "S × M × S → Prop",
    "description": "t=update(m,s); no hidden labels or effects.",
    "concept": "urn:csabs:concept/ModelViewUpdate"
  },
  {
    "id": "urn:csabs:op/ModelViewUpdate-run",
    "type": "Operation",
    "name": "run",
    "signature": "S × List(M) → S",
    "description": "Left-to-right finite message execution; empty list returns the input state.",
    "concept": "urn:csabs:concept/ModelViewUpdate"
  },
  {
    "id": "urn:csabs:axiom/ModelViewUpdate-basis",
    "type": "Axiom",
    "name": "Pure transition and finite-word rules",
    "statement": "Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.",
    "formalStatement": "Choose nonempty state S with initial s₀, message set M, observation set V, and total functions update:M×S→S and view:S→V. step(s,m,t) iff t=update(m,s). run(s,[])=s; run(s,m::ms)=run(update(m,s),ms). Each s,m has exactly one successor.",
    "assumptions": "Selected pure-total profile, with s₀∈S and the stated actual functions.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/elm-sandbox-ui-2026-12-02"
    ],
    "sourceLocator": "Main, Model, View, Update and Overview",
    "sourceNote": "Abstracts the sandbox kernel to arbitrary state, message and observation sets; adds finite-word semantics.",
    "provenanceKind": "adapted",
    "ruleRole": "defining-constraint"
  },
  {
    "id": "urn:csabs:theorem/ModelViewUpdate-model-satisfaction",
    "type": "Theorem",
    "name": "Pure kernel satisfies transition basis",
    "statement": "The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).",
    "formalStatement": "The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/elm-sandbox-ui-2026-12-02",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "Elm Overview; Catalog.mvu_basis, Catalog.mvu_run_append",
    "sourceNote": "Derives finite-word and transition properties for the abstract pure kernel.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/ModelViewUpdate-basis"
    ],
    "mathematicalFormulation": "The function-based kernel satisfies both run equations and ∀s,m,∃!t,step(s,m,t).",
    "leanFormulation": "∀ {S : Type u} {Msg : Type v} {V : Type w} (ui : Catalog.ModelViewUpdate S Msg V), (∀ s, ui.run s [] = s) ∧\n    (∀ s m ms, ui.run s (m :: ms) = ui.run (ui.update m s) ms) ∧\n    (∀ s m, ∃! t, ui.step s m t)",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.mvu_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "run recursively consumes List Msg; step s m t is equality to update m s, proving totality and determinism.",
    "leanModelLimitations": "Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewUpdate-basis\": \"Run equations and unique successor are proved for function-based fields without assuming any target law.\"}"
  },
  {
    "id": "urn:csabs:theorem/ModelViewUpdate-run-append",
    "type": "Theorem",
    "name": "Finite input concatenation law",
    "statement": "run(s,xs++ys)=run(run(s,xs),ys).",
    "formalStatement": "run(s,xs++ys)=run(run(s,xs),ys).",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/elm-sandbox-ui-2026-12-02",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "Elm Overview; Catalog.mvu_basis, Catalog.mvu_run_append",
    "sourceNote": "Derives finite-word and transition properties for the abstract pure kernel.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/ModelViewUpdate-basis"
    ],
    "mathematicalFormulation": "run(s,xs++ys)=run(run(s,xs),ys).",
    "leanFormulation": "∀ {S : Type u} {Msg : Type v} {V : Type w} (ui : Catalog.ModelViewUpdate S Msg V) (s : S) (xs ys : List Msg), ui.run s (xs ++ ys) = ui.run (ui.run s xs) ys",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.mvu_run_append",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Finite list concatenation corresponds to executing the first list then the second; structural induction on xs.",
    "leanModelLimitations": "Pure deterministic kernel only; no framework runtime, view-to-DOM correspondence, effects, scheduling or event-delivery proof.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewUpdate-basis\": \"Use the nil/cons recursive definitions; generalize the intermediate state in list induction.\"}"
  }
]
```
<!-- graph-record:end -->
