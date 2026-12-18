# Model–view–presenter (passive-view profile)

A presenter handles input, coordinates the model and explicitly supplies display values to a passive view. This profile represents the view by input and display components I×D and performs complete display replacement.

**Notation:** present:E×I×M→M×D; view=(i,d)

**Stable ID:** `urn:csabs:concept/ModelViewPresenter`

**Categories:** Behavior and transition systems → User interface design, Programming-language semantics

**Kind:** semantic-model

**Related concepts:** [Model–view–controller (synchronous observation profile)](ModelViewController.md), [Model–view–viewmodel (one-way binding profile)](ModelViewViewModel.md), [Pure model–view–update UI kernel](ModelViewUpdate.md)

**Synonyms:** MVP passive-view architecture; Passive view presenter pattern

## Backlinks

- [Model–view–controller (synchronous observation profile)](ModelViewController.md) — `relatedConcept`
- [Model–view–viewmodel (one-way binding profile)](ModelViewViewModel.md) — `relatedConcept`

## Mathematical formulation

Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**Lean formulation** (in its source module context):

```lean
structure ModelViewPresenter (M : Type u) (E : Type v) (I : Type w) (D : Type z) where
  initial : M
  present : E → I → M → M × D
```

**Source:** [`Catalog.ModelViewPresenter`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** present:E×I×M→M×D; view=(i,d); Lean equality on carriers and total function application; initial supplies inhabited state.

**Limits:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**basisKind:** functional-role-composition

**basisScope:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.

**reviewStatus:** Sourced role adaptation; separate compiled model-satisfaction witness.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-ModelViewPresenter-initial"></a>

### initial

`urn:csabs:op/ModelViewPresenter-initial`

**signature:** 1 → M

**description:** Chosen initial domain state.

<a id="node-urn-csabs-op-ModelViewPresenter-readInput"></a>

### readInput

`urn:csabs:op/ModelViewPresenter-readInput`

**signature:** I × D → I

**description:** First projection of the view interface; presenter does not read display state.

<a id="node-urn-csabs-op-ModelViewPresenter-writeDisplay"></a>

### writeDisplay

`urn:csabs:op/ModelViewPresenter-writeDisplay`

**signature:** D × (I × D) → I × D

**description:** Replace display component while preserving the input component.

<a id="node-urn-csabs-op-ModelViewPresenter-present"></a>

### present

`urn:csabs:op/ModelViewPresenter-present`

**signature:** E × I × M → M × D

**description:** Presenter computes new domain state and complete display payload.

<a id="node-urn-csabs-op-ModelViewPresenter-step"></a>

### step

`urn:csabs:op/ModelViewPresenter-step`

**signature:** E × M × (I × D) → M × (I × D)

**description:** Read inputs, invoke presenter, and explicitly replace display.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ModelViewPresenter-basis"></a>

### Model–view–presenter (passive-view profile) defining composition

`urn:csabs:axiom/ModelViewPresenter-basis`

**statement:** Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**formalStatement:** Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**assumptions:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.

**ruleRole:** defining-constraint

**reviewStatus:** Definition of the explicitly restricted profile.

**source:** [Martin Fowler: Passive View (18 July 2006)](https://martinfowler.com/eaaDev/PassiveScreen.html); accessedOn: 2026-12-02; sourceRole: consulted-author-pattern-definition

**sourceLocator:** Passive View: How it Works; comparison with Supervising Controller

**sourceNote:** Adapts explicit presenter-mediated view updates to a product view interface; preserving input during display replacement is a chosen mathematical profile.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ModelViewPresenter-model-satisfaction"></a>

### Function-based model satisfies the selected role composition

`urn:csabs:theorem/ModelViewPresenter-model-satisfaction`

**statement:** Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**formalStatement:** Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**assumptions:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.

**dependsOn:** [Model–view–presenter (passive-view profile) defining composition](ModelViewPresenter.md#node-urn-csabs-axiom-ModelViewPresenter-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvp_basis

**sourceNote:** Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**provenanceKind:** derived

#### Mathematical formulation

Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {E : Type v} {I : Type w} {D : Type z} (ui : Catalog.ModelViewPresenter M E I D), ∀ e m i d, ui.step e m (i, d) = ((ui.present e i m).1, (i, (ui.present e i m).2))
```

**Source:** [`Catalog.mvp_basis`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** present:E×I×M→M×D; view=(i,d); Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**Limits:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewPresenter-basis": "Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields."
}
```

<a id="node-urn-csabs-theorem-ModelViewPresenter-observational-law"></a>

### Presenter display update preserves view input

`urn:csabs:theorem/ModelViewPresenter-observational-law`

**statement:** For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.

**formalStatement:** For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.

**assumptions:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.

**dependsOn:** [Model–view–presenter (passive-view profile) defining composition](ModelViewPresenter.md#node-urn-csabs-axiom-ModelViewPresenter-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvp_input_preservation

**sourceNote:** Both projections reduce from the product constructor; no external view-law assumption is required.

**provenanceKind:** derived

#### Mathematical formulation

For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {E : Type v} {I : Type w} {D : Type z} (ui : Catalog.ModelViewPresenter M E I D) (e : E) (m : M) (view : I × D), (ui.step e m view).2.1 = view.1 ∧ (ui.step e m view).2.2 = (ui.present e view.1 m).2
```

**Source:** [`Catalog.mvp_input_preservation`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** present:E×I×M→M×D; view=(i,d); Both projections reduce from the product constructor; no external view-law assumption is required.

**Limits:** Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewPresenter-basis": "Selected defining composition is discharged by actual function/product definitions; Both projections reduce from the product constructor; no external view-law assumption is required."
}
```

## Concept provenance

- [Martin Fowler: Passive View (18 July 2006)](https://martinfowler.com/eaaDev/PassiveScreen.html); accessedOn: 2026-12-02; sourceRole: consulted-author-pattern-definition

**sourceLocator:** Passive View: How it Works; comparison with Supervising Controller

**sourceNote:** Adapts explicit presenter-mediated view updates to a product view interface; preserving input during display replacement is a chosen mathematical profile.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ModelViewPresenter",
    "type": "Concept",
    "shortForm": "ModelViewPresenter",
    "fullName": "Model–view–presenter (passive-view profile)",
    "synonyms": [
      "MVP passive-view architecture",
      "Passive view presenter pattern"
    ],
    "definition": "A presenter handles input, coordinates the model and explicitly supplies display values to a passive view. This profile represents the view by input and display components I×D and performs complete display replacement.",
    "notation": "present:E×I×M→M×D; view=(i,d)",
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/programming-semantics"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "axiomBasis": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "basisKind": "functional-role-composition",
    "basisScope": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced role adaptation; separate compiled model-satisfaction witness.",
    "hasOperation": [
      "urn:csabs:op/ModelViewPresenter-initial",
      "urn:csabs:op/ModelViewPresenter-readInput",
      "urn:csabs:op/ModelViewPresenter-writeDisplay",
      "urn:csabs:op/ModelViewPresenter-present",
      "urn:csabs:op/ModelViewPresenter-step"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ModelViewPresenter-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ModelViewPresenter-model-satisfaction",
      "urn:csabs:theorem/ModelViewPresenter-observational-law"
    ],
    "relatedConcept": [
      "urn:csabs:concept/ModelViewController",
      "urn:csabs:concept/ModelViewViewModel",
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "mathematicalFormulation": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "source": [
      "urn:csabs:source/fowler-passive-view-ui"
    ],
    "sourceLocator": "Passive View: How it Works; comparison with Supervising Controller",
    "sourceNote": "Adapts explicit presenter-mediated view updates to a product view interface; preserving input during display replacement is a chosen mathematical profile.",
    "provenanceKind": "adapted",
    "leanFormulation": "structure ModelViewPresenter (M : Type u) (E : Type v) (I : Type w) (D : Type z) where\n  initial : M\n  present : E → I → M → M × D",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.ModelViewPresenter",
    "formulationScope": "model",
    "leanModelMapping": "present:E×I×M→M×D; view=(i,d); Lean equality on carriers and total function application; initial supplies inhabited state.",
    "leanModelLimitations": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved."
  },
  {
    "id": "urn:csabs:op/ModelViewPresenter-initial",
    "type": "Operation",
    "name": "initial",
    "signature": "1 → M",
    "description": "Chosen initial domain state.",
    "concept": "urn:csabs:concept/ModelViewPresenter"
  },
  {
    "id": "urn:csabs:op/ModelViewPresenter-readInput",
    "type": "Operation",
    "name": "readInput",
    "signature": "I × D → I",
    "description": "First projection of the view interface; presenter does not read display state.",
    "concept": "urn:csabs:concept/ModelViewPresenter"
  },
  {
    "id": "urn:csabs:op/ModelViewPresenter-writeDisplay",
    "type": "Operation",
    "name": "writeDisplay",
    "signature": "D × (I × D) → I × D",
    "description": "Replace display component while preserving the input component.",
    "concept": "urn:csabs:concept/ModelViewPresenter"
  },
  {
    "id": "urn:csabs:op/ModelViewPresenter-present",
    "type": "Operation",
    "name": "present",
    "signature": "E × I × M → M × D",
    "description": "Presenter computes new domain state and complete display payload.",
    "concept": "urn:csabs:concept/ModelViewPresenter"
  },
  {
    "id": "urn:csabs:op/ModelViewPresenter-step",
    "type": "Operation",
    "name": "step",
    "signature": "E × M × (I × D) → M × (I × D)",
    "description": "Read inputs, invoke presenter, and explicitly replace display.",
    "concept": "urn:csabs:concept/ModelViewPresenter"
  },
  {
    "id": "urn:csabs:axiom/ModelViewPresenter-basis",
    "type": "Axiom",
    "name": "Model–view–presenter (passive-view profile) defining composition",
    "statement": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "formalStatement": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "assumptions": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewPresenter"
    ],
    "ruleRole": "defining-constraint",
    "reviewStatus": "Definition of the explicitly restricted profile.",
    "source": [
      "urn:csabs:source/fowler-passive-view-ui"
    ],
    "sourceLocator": "Passive View: How it Works; comparison with Supervising Controller",
    "sourceNote": "Adapts explicit presenter-mediated view updates to a product view interface; preserving input during display replacement is a chosen mathematical profile.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/ModelViewPresenter-model-satisfaction",
    "type": "Theorem",
    "name": "Function-based model satisfies the selected role composition",
    "statement": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "formalStatement": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "mathematicalFormulation": "Choose initial m₀∈M and total present:E×I×M→M×D. For view (i,d), let (m′,d′)=present(e,i,m). Define step(e,m,(i,d))=(m′,(i,d′)). Input observation is first projection; display write replaces the second projection.",
    "assumptions": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewPresenter"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewPresenter-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvp_basis",
    "sourceNote": "Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {E : Type v} {I : Type w} {D : Type z} (ui : Catalog.ModelViewPresenter M E I D), ∀ e m i d, ui.step e m (i, d) = ((ui.present e i m).1, (i, (ui.present e i m).2))",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvp_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "present:E×I×M→M×D; view=(i,d); Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "leanModelLimitations": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewPresenter-basis\": \"Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.\"}"
  },
  {
    "id": "urn:csabs:theorem/ModelViewPresenter-observational-law",
    "type": "Theorem",
    "name": "Presenter display update preserves view input",
    "statement": "For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.",
    "formalStatement": "For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.",
    "mathematicalFormulation": "For r=step(e,m,v), r.view.input=v.input and r.view.display=present(e,v.input,m).display.",
    "assumptions": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewPresenter"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewPresenter-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvp_input_preservation",
    "sourceNote": "Both projections reduce from the product constructor; no external view-law assumption is required.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {E : Type v} {I : Type w} {D : Type z} (ui : Catalog.ModelViewPresenter M E I D) (e : E) (m : M) (view : I × D), (ui.step e m view).2.1 = view.1 ∧ (ui.step e m view).2.2 = (ui.present e view.1 m).2",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvp_input_preservation",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "present:E×I×M→M×D; view=(i,d); Both projections reduce from the product constructor; no external view-law assumption is required.",
    "leanModelLimitations": "Identity equality, pure total sequential calls; complete-refresh passive view only. M inhabited by initial; I or D may be empty, giving no view states. Input and display are disjoint components by construction. No automatic model-view observation, callbacks, async requests, supervising-controller variant or widget implementation. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewPresenter-basis\": \"Selected defining composition is discharged by actual function/product definitions; Both projections reduce from the product constructor; no external view-law assumption is required.\"}"
  }
]
```
<!-- graph-record:end -->
