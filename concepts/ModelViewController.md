# Model–view–controller (synchronous observation profile)

Roles separate model state, input interpretation and model observation. A controller selects a domain action; the model applies it; a view observes the updated model. This profile describes settled synchronous steps.

**Notation:** control:E×M→A; change:A×M→M; observe:M→V

**Stable ID:** `urn:csabs:concept/ModelViewController`

**Categories:** Behavior and transition systems → User interface design, Programming-language semantics

**Kind:** semantic-model

**Related concepts:** [Model–view–presenter (passive-view profile)](ModelViewPresenter.md), [Model–view–viewmodel (one-way binding profile)](ModelViewViewModel.md), [Pure model–view–update UI kernel](ModelViewUpdate.md)

**Synonyms:** MVC UI architecture; Model view controller pattern

## Backlinks

- [Model–view–presenter (passive-view profile)](ModelViewPresenter.md) — `relatedConcept`
- [Model–view–viewmodel (one-way binding profile)](ModelViewViewModel.md) — `relatedConcept`

## Mathematical formulation

Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**Lean formulation** (in its source module context):

```lean
structure ModelViewController (M : Type u) (E : Type v) (A : Type w) (V : Type z) where
  initial : M
  control : E → M → A
  change : A → M → M
  observe : M → V
```

**Source:** [`Catalog.ModelViewController`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** control:E×M→A; change:A×M→M; observe:M→V; Lean equality on carriers and total function application; initial supplies inhabited state.

**Limits:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**basisKind:** functional-role-composition

**basisScope:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.

**reviewStatus:** Sourced role adaptation; separate compiled model-satisfaction witness.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-ModelViewController-initial"></a>

### initial

`urn:csabs:op/ModelViewController-initial`

**signature:** 1 → M

**description:** Chosen initial domain state.

<a id="node-urn-csabs-op-ModelViewController-control"></a>

### control

`urn:csabs:op/ModelViewController-control`

**signature:** E × M → A

**description:** Controller interprets an input using current domain state; no view argument.

<a id="node-urn-csabs-op-ModelViewController-change"></a>

### change

`urn:csabs:op/ModelViewController-change`

**signature:** A × M → M

**description:** Domain model applies the selected action independently of the observer.

<a id="node-urn-csabs-op-ModelViewController-observe"></a>

### observe

`urn:csabs:op/ModelViewController-observe`

**signature:** M → V

**description:** View reads model state as a pure observation.

<a id="node-urn-csabs-op-ModelViewController-next"></a>

### next

`urn:csabs:op/ModelViewController-next`

**signature:** E × M → M

**description:** Compose controller selection with domain change.

<a id="node-urn-csabs-op-ModelViewController-step"></a>

### step

`urn:csabs:op/ModelViewController-step`

**signature:** E × M → M × V

**description:** Return updated model and its settled observation.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ModelViewController-basis"></a>

### Model–view–controller (synchronous observation profile) defining composition

`urn:csabs:axiom/ModelViewController-basis`

**statement:** Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**formalStatement:** Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**assumptions:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.

**ruleRole:** defining-constraint

**reviewStatus:** Definition of the explicitly restricted profile.

**source:** [Martin Fowler: GUI Architectures (draft, 18 July 2006)](https://martinfowler.com/eaaDev/uiArchs.html); accessedOn: 2026-12-02; sourceRole: consulted-author-ui-pattern-analysis

**sourceLocator:** GUI Architectures: Model View Controller

**sourceNote:** Constructs a synchronous functional interpretation of the documented controller/model/view roles; source does not state these equations.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ModelViewController-model-satisfaction"></a>

### Function-based model satisfies the selected role composition

`urn:csabs:theorem/ModelViewController-model-satisfaction`

**statement:** Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**formalStatement:** Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**assumptions:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.

**dependsOn:** [Model–view–controller (synchronous observation profile) defining composition](ModelViewController.md#node-urn-csabs-axiom-ModelViewController-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvc_basis

**sourceNote:** Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**provenanceKind:** derived

#### Mathematical formulation

Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {E : Type v} {A : Type w} {V : Type z} (ui : Catalog.ModelViewController M E A V), (∀ e m, ui.next e m = ui.change (ui.control e m) m) ∧ (∀ e m, ui.step e m = (ui.next e m, ui.observe (ui.next e m)))
```

**Source:** [`Catalog.mvc_basis`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** control:E×M→A; change:A×M→M; observe:M→V; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**Limits:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewController-basis": "Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields."
}
```

<a id="node-urn-csabs-theorem-ModelViewController-observational-law"></a>

### Equal selected actions give equal steps

`urn:csabs:theorem/ModelViewController-observational-law`

**statement:** For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).

**formalStatement:** For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).

**assumptions:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.

**dependsOn:** [Model–view–controller (synchronous observation profile) defining composition](ModelViewController.md#node-urn-csabs-axiom-ModelViewController-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvc_action_equivalence

**sourceNote:** Substitute equal actions into change, then into observe and the output pair.

**provenanceKind:** derived

#### Mathematical formulation

For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {E : Type v} {A : Type w} {V : Type z} (ui : Catalog.ModelViewController M E A V) (e f : E) (m : M), ui.control e m = ui.control f m → ui.step e m = ui.step f m
```

**Source:** [`Catalog.mvc_action_equivalence`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** control:E×M→A; change:A×M→M; observe:M→V; Substitute equal actions into change, then into observe and the output pair.

**Limits:** Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewController-basis": "Selected defining composition is discharged by actual function/product definitions; Substitute equal actions into change, then into observe and the output pair."
}
```

## Concept provenance

- [Martin Fowler: GUI Architectures (draft, 18 July 2006)](https://martinfowler.com/eaaDev/uiArchs.html); accessedOn: 2026-12-02; sourceRole: consulted-author-ui-pattern-analysis

**sourceLocator:** GUI Architectures: Model View Controller

**sourceNote:** Constructs a synchronous functional interpretation of the documented controller/model/view roles; source does not state these equations.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ModelViewController",
    "type": "Concept",
    "shortForm": "ModelViewController",
    "fullName": "Model–view–controller (synchronous observation profile)",
    "synonyms": [
      "MVC UI architecture",
      "Model view controller pattern"
    ],
    "definition": "Roles separate model state, input interpretation and model observation. A controller selects a domain action; the model applies it; a view observes the updated model. This profile describes settled synchronous steps.",
    "notation": "control:E×M→A; change:A×M→M; observe:M→V",
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/programming-semantics"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "axiomBasis": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "basisKind": "functional-role-composition",
    "basisScope": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced role adaptation; separate compiled model-satisfaction witness.",
    "hasOperation": [
      "urn:csabs:op/ModelViewController-initial",
      "urn:csabs:op/ModelViewController-control",
      "urn:csabs:op/ModelViewController-change",
      "urn:csabs:op/ModelViewController-observe",
      "urn:csabs:op/ModelViewController-next",
      "urn:csabs:op/ModelViewController-step"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ModelViewController-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ModelViewController-model-satisfaction",
      "urn:csabs:theorem/ModelViewController-observational-law"
    ],
    "relatedConcept": [
      "urn:csabs:concept/ModelViewPresenter",
      "urn:csabs:concept/ModelViewViewModel",
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "mathematicalFormulation": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "source": [
      "urn:csabs:source/fowler-gui-architectures-ui"
    ],
    "sourceLocator": "GUI Architectures: Model View Controller",
    "sourceNote": "Constructs a synchronous functional interpretation of the documented controller/model/view roles; source does not state these equations.",
    "provenanceKind": "adapted",
    "leanFormulation": "structure ModelViewController (M : Type u) (E : Type v) (A : Type w) (V : Type z) where\n  initial : M\n  control : E → M → A\n  change : A → M → M\n  observe : M → V",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.ModelViewController",
    "formulationScope": "model",
    "leanModelMapping": "control:E×M→A; change:A×M→M; observe:M→V; Lean equality on carriers and total function application; initial supplies inhabited state.",
    "leanModelLimitations": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved."
  },
  {
    "id": "urn:csabs:op/ModelViewController-initial",
    "type": "Operation",
    "name": "initial",
    "signature": "1 → M",
    "description": "Chosen initial domain state.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:op/ModelViewController-control",
    "type": "Operation",
    "name": "control",
    "signature": "E × M → A",
    "description": "Controller interprets an input using current domain state; no view argument.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:op/ModelViewController-change",
    "type": "Operation",
    "name": "change",
    "signature": "A × M → M",
    "description": "Domain model applies the selected action independently of the observer.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:op/ModelViewController-observe",
    "type": "Operation",
    "name": "observe",
    "signature": "M → V",
    "description": "View reads model state as a pure observation.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:op/ModelViewController-next",
    "type": "Operation",
    "name": "next",
    "signature": "E × M → M",
    "description": "Compose controller selection with domain change.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:op/ModelViewController-step",
    "type": "Operation",
    "name": "step",
    "signature": "E × M → M × V",
    "description": "Return updated model and its settled observation.",
    "concept": "urn:csabs:concept/ModelViewController"
  },
  {
    "id": "urn:csabs:axiom/ModelViewController-basis",
    "type": "Axiom",
    "name": "Model–view–controller (synchronous observation profile) defining composition",
    "statement": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "formalStatement": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "assumptions": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewController"
    ],
    "ruleRole": "defining-constraint",
    "reviewStatus": "Definition of the explicitly restricted profile.",
    "source": [
      "urn:csabs:source/fowler-gui-architectures-ui"
    ],
    "sourceLocator": "GUI Architectures: Model View Controller",
    "sourceNote": "Constructs a synchronous functional interpretation of the documented controller/model/view roles; source does not state these equations.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/ModelViewController-model-satisfaction",
    "type": "Theorem",
    "name": "Function-based model satisfies the selected role composition",
    "statement": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "formalStatement": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "mathematicalFormulation": "Choose initial m₀∈M and total control:E×M→A, change:A×M→M, observe:M→V. next(e,m)=change(control(e,m),m); step(e,m)=(next(e,m),observe(next(e,m))).",
    "assumptions": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewController"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewController-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvc_basis",
    "sourceNote": "Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {E : Type v} {A : Type w} {V : Type z} (ui : Catalog.ModelViewController M E A V), (∀ e m, ui.next e m = ui.change (ui.control e m) m) ∧ (∀ e m, ui.step e m = (ui.next e m, ui.observe (ui.next e m)))",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvc_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "control:E×M→A; change:A×M→M; observe:M→V; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "leanModelLimitations": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewController-basis\": \"Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.\"}"
  },
  {
    "id": "urn:csabs:theorem/ModelViewController-observational-law",
    "type": "Theorem",
    "name": "Equal selected actions give equal steps",
    "statement": "For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).",
    "formalStatement": "For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).",
    "mathematicalFormulation": "For fixed m, control(e,m)=control(f,m) implies step(e,m)=step(f,m).",
    "assumptions": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewController"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewController-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvc_action_equivalence",
    "sourceNote": "Substitute equal actions into change, then into observe and the output pair.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {E : Type v} {A : Type w} {V : Type z} (ui : Catalog.ModelViewController M E A V) (e f : E) (m : M), ui.control e m = ui.control f m → ui.step e m = ui.step f m",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvc_action_equivalence",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "control:E×M→A; change:A×M→M; observe:M→V; Substitute equal actions into change, then into observe and the output pair.",
    "leanModelLimitations": "Identity equality and pure total functions. M and V inhabited via initial and observe; E or A can be empty only when function types admit it. Arbitrary sequential events; no observer delivery, threads, widget mutation, HTTP MVC routing or framework refinement. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewController-basis\": \"Selected defining composition is discharged by actual function/product definitions; Substitute equal actions into change, then into observe and the output pair.\"}"
  }
]
```
<!-- graph-record:end -->
