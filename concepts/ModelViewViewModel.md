# Model–view–viewmodel (one-way binding profile)

A viewmodel exposes commands and presentation properties over domain and presentation state. The view renders property values through an external binding map; the command handler and property projection receive no view value.

**Notation:** s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V

**Stable ID:** `urn:csabs:concept/ModelViewViewModel`

**Categories:** Behavior and transition systems → User interface design, Programming-language semantics

**Kind:** semantic-model

**Related concepts:** [Model–view–controller (synchronous observation profile)](ModelViewController.md), [Model–view–presenter (passive-view profile)](ModelViewPresenter.md), [Pure model–view–update UI kernel](ModelViewUpdate.md)

**Synonyms:** MVVM UI architecture; Model view viewmodel pattern

## Backlinks

- [Model–view–controller (synchronous observation profile)](ModelViewController.md) — `relatedConcept`
- [Model–view–presenter (passive-view profile)](ModelViewPresenter.md) — `relatedConcept`

## Mathematical formulation

Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**Lean formulation** (in its source module context):

```lean
structure ModelViewViewModel (M : Type u) (P : Type v) (C : Type w) (B : Type z) where
  initial : M × P
  command : C → (M × P) → (M × P)
  properties : (M × P) → B
```

**Source:** [`Catalog.ModelViewViewModel`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Lean equality on carriers and total function application; initial supplies inhabited state.

**Limits:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**basisKind:** functional-role-composition

**basisScope:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.

**reviewStatus:** Sourced role adaptation; separate compiled model-satisfaction witness.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-ModelViewViewModel-initial"></a>

### initial

`urn:csabs:op/ModelViewViewModel-initial`

**signature:** 1 → M × P

**description:** Chosen domain/presentation state.

<a id="node-urn-csabs-op-ModelViewViewModel-command"></a>

### command

`urn:csabs:op/ModelViewViewModel-command`

**signature:** C × (M × P) → M × P

**description:** Handle a command without a view-state argument.

<a id="node-urn-csabs-op-ModelViewViewModel-properties"></a>

### properties

`urn:csabs:op/ModelViewViewModel-properties`

**signature:** M × P → B

**description:** Project the values exposed for one-way view binding.

<a id="node-urn-csabs-op-ModelViewViewModel-render"></a>

### render

`urn:csabs:op/ModelViewViewModel-render`

**signature:** B → V

**description:** External view map; not stored in the viewmodel structure.

<a id="node-urn-csabs-op-ModelViewViewModel-step"></a>

### step

`urn:csabs:op/ModelViewViewModel-step`

**signature:** (B → V) × C × (M × P) → (M × P) × V

**description:** Run command then render the resulting properties.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ModelViewViewModel-basis"></a>

### Model–view–viewmodel (one-way binding profile) defining composition

`urn:csabs:axiom/ModelViewViewModel-basis`

**statement:** Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**formalStatement:** Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**assumptions:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.

**ruleRole:** defining-constraint

**reviewStatus:** Definition of the explicitly restricted profile.

**source:** [Microsoft .NET MAUI architecture: Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm); accessedOn: 2026-12-02; sourceRole: consulted-official-pattern-reference

**sourceLocator:** The MVVM pattern; ViewModel; Connecting view models to views; Updating views

**sourceNote:** Constructs a pure command/property kernel from the documented MVVM roles, keeping rendering outside the viewmodel. Notification delivery and two-way binding are deliberately excluded.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ModelViewViewModel-model-satisfaction"></a>

### Function-based model satisfies the selected role composition

`urn:csabs:theorem/ModelViewViewModel-model-satisfaction`

**statement:** Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**formalStatement:** Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**assumptions:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.

**dependsOn:** [Model–view–viewmodel (one-way binding profile) defining composition](ModelViewViewModel.md#node-urn-csabs-axiom-ModelViewViewModel-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvvm_basis

**sourceNote:** Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**provenanceKind:** derived

#### Mathematical formulation

Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {P : Type v} {C : Type w} {B : Type z} {V : Type _} (ui : Catalog.ModelViewViewModel M P C B) (render : B → V), ∀ c s, ui.step render c s = (ui.command c s, render (ui.properties (ui.command c s)))
```

**Source:** [`Catalog.mvvm_basis`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.

**Limits:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewViewModel-basis": "Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields."
}
```

<a id="node-urn-csabs-theorem-ModelViewViewModel-observational-law"></a>

### Equal bound properties give equal observations

`urn:csabs:theorem/ModelViewViewModel-observational-law`

**statement:** For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).

**formalStatement:** For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).

**assumptions:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.

**dependsOn:** [Model–view–viewmodel (one-way binding profile) defining composition](ModelViewViewModel.md#node-urn-csabs-axiom-ModelViewViewModel-basis)

**reviewStatus:** Expected proposition independently reviewed and actual declaration compiled/audited.

**source:** Local UI design-pattern models and proof witnesses; path: lean/Catalog/UIDesignPatterns.lean; accessedOn: 2026-12-02; sourceRole: constructed-formulation-and-proof-source

**sourceLocator:** Catalog.mvvm_binding_extensionality

**sourceNote:** Apply congruence of the renderer to the assumed property equality; this is observational equality only.

**provenanceKind:** derived

#### Mathematical formulation

For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).

**Lean formulation** (in its source module context):

```lean
∀ {M : Type u} {P : Type v} {C : Type w} {B : Type z} {V : Type _} (ui : Catalog.ModelViewViewModel M P C B) (render : B → V) (s t : M × P), ui.properties s = ui.properties t → render (ui.properties s) = render (ui.properties t)
```

**Source:** [`Catalog.mvvm_binding_extensionality`](../lean/Catalog/UIDesignPatterns.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Apply congruence of the renderer to the assumed property equality; this is observational equality only.

**Limits:** Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ModelViewViewModel-basis": "Selected defining composition is discharged by actual function/product definitions; Apply congruence of the renderer to the assumed property equality; this is observational equality only."
}
```

## Concept provenance

- [Microsoft .NET MAUI architecture: Model-View-ViewModel](https://learn.microsoft.com/en-us/dotnet/architecture/maui/mvvm); accessedOn: 2026-12-02; sourceRole: consulted-official-pattern-reference

**sourceLocator:** The MVVM pattern; ViewModel; Connecting view models to views; Updating views

**sourceNote:** Constructs a pure command/property kernel from the documented MVVM roles, keeping rendering outside the viewmodel. Notification delivery and two-way binding are deliberately excluded.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ModelViewViewModel",
    "type": "Concept",
    "shortForm": "ModelViewViewModel",
    "fullName": "Model–view–viewmodel (one-way binding profile)",
    "synonyms": [
      "MVVM UI architecture",
      "Model view viewmodel pattern"
    ],
    "definition": "A viewmodel exposes commands and presentation properties over domain and presentation state. The view renders property values through an external binding map; the command handler and property projection receive no view value.",
    "notation": "s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V",
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/programming-semantics"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "axiomBasis": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "basisKind": "functional-role-composition",
    "basisScope": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced role adaptation; separate compiled model-satisfaction witness.",
    "hasOperation": [
      "urn:csabs:op/ModelViewViewModel-initial",
      "urn:csabs:op/ModelViewViewModel-command",
      "urn:csabs:op/ModelViewViewModel-properties",
      "urn:csabs:op/ModelViewViewModel-render",
      "urn:csabs:op/ModelViewViewModel-step"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ModelViewViewModel-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ModelViewViewModel-model-satisfaction",
      "urn:csabs:theorem/ModelViewViewModel-observational-law"
    ],
    "relatedConcept": [
      "urn:csabs:concept/ModelViewController",
      "urn:csabs:concept/ModelViewPresenter",
      "urn:csabs:concept/ModelViewUpdate"
    ],
    "mathematicalFormulation": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "source": [
      "urn:csabs:source/microsoft-mvvm-ui"
    ],
    "sourceLocator": "The MVVM pattern; ViewModel; Connecting view models to views; Updating views",
    "sourceNote": "Constructs a pure command/property kernel from the documented MVVM roles, keeping rendering outside the viewmodel. Notification delivery and two-way binding are deliberately excluded.",
    "provenanceKind": "adapted",
    "leanFormulation": "structure ModelViewViewModel (M : Type u) (P : Type v) (C : Type w) (B : Type z) where\n  initial : M × P\n  command : C → (M × P) → (M × P)\n  properties : (M × P) → B",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.ModelViewViewModel",
    "formulationScope": "model",
    "leanModelMapping": "s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Lean equality on carriers and total function application; initial supplies inhabited state.",
    "leanModelLimitations": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved."
  },
  {
    "id": "urn:csabs:op/ModelViewViewModel-initial",
    "type": "Operation",
    "name": "initial",
    "signature": "1 → M × P",
    "description": "Chosen domain/presentation state.",
    "concept": "urn:csabs:concept/ModelViewViewModel"
  },
  {
    "id": "urn:csabs:op/ModelViewViewModel-command",
    "type": "Operation",
    "name": "command",
    "signature": "C × (M × P) → M × P",
    "description": "Handle a command without a view-state argument.",
    "concept": "urn:csabs:concept/ModelViewViewModel"
  },
  {
    "id": "urn:csabs:op/ModelViewViewModel-properties",
    "type": "Operation",
    "name": "properties",
    "signature": "M × P → B",
    "description": "Project the values exposed for one-way view binding.",
    "concept": "urn:csabs:concept/ModelViewViewModel"
  },
  {
    "id": "urn:csabs:op/ModelViewViewModel-render",
    "type": "Operation",
    "name": "render",
    "signature": "B → V",
    "description": "External view map; not stored in the viewmodel structure.",
    "concept": "urn:csabs:concept/ModelViewViewModel"
  },
  {
    "id": "urn:csabs:op/ModelViewViewModel-step",
    "type": "Operation",
    "name": "step",
    "signature": "(B → V) × C × (M × P) → (M × P) × V",
    "description": "Run command then render the resulting properties.",
    "concept": "urn:csabs:concept/ModelViewViewModel"
  },
  {
    "id": "urn:csabs:axiom/ModelViewViewModel-basis",
    "type": "Axiom",
    "name": "Model–view–viewmodel (one-way binding profile) defining composition",
    "statement": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "formalStatement": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "assumptions": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewViewModel"
    ],
    "ruleRole": "defining-constraint",
    "reviewStatus": "Definition of the explicitly restricted profile.",
    "source": [
      "urn:csabs:source/microsoft-mvvm-ui"
    ],
    "sourceLocator": "The MVVM pattern; ViewModel; Connecting view models to views; Updating views",
    "sourceNote": "Constructs a pure command/property kernel from the documented MVVM roles, keeping rendering outside the viewmodel. Notification delivery and two-way binding are deliberately excluded.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/ModelViewViewModel-model-satisfaction",
    "type": "Theorem",
    "name": "Function-based model satisfies the selected role composition",
    "statement": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "formalStatement": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "mathematicalFormulation": "Choose initial s₀∈M×P, total command:C×(M×P)→M×P and properties:M×P→B. For any view renderer render:B→V, step(render,c,s)=(command(c,s),render(properties(command(c,s)))).",
    "assumptions": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewViewModel"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewViewModel-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvvm_basis",
    "sourceNote": "Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {P : Type v} {C : Type w} {B : Type z} {V : Type _} (ui : Catalog.ModelViewViewModel M P C B) (render : B → V), ∀ c s, ui.step render c s = (ui.command c s, render (ui.properties (ui.command c s)))",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvvm_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.",
    "leanModelLimitations": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewViewModel-basis\": \"Selected defining composition is discharged by actual function/product definitions; Concrete structure fields are functions, and all displayed step equations hold by reduction; no target laws assumed as fields.\"}"
  },
  {
    "id": "urn:csabs:theorem/ModelViewViewModel-observational-law",
    "type": "Theorem",
    "name": "Equal bound properties give equal observations",
    "statement": "For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).",
    "formalStatement": "For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).",
    "mathematicalFormulation": "For a fixed renderer, properties(s)=properties(t) implies render(properties(s))=render(properties(t)).",
    "assumptions": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof.",
    "appliesTo": [
      "urn:csabs:concept/ModelViewViewModel"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ModelViewViewModel-basis"
    ],
    "reviewStatus": "Expected proposition independently reviewed and actual declaration compiled/audited.",
    "source": [
      "urn:csabs:source/ui-design-patterns-lean"
    ],
    "sourceLocator": "Catalog.mvvm_binding_extensionality",
    "sourceNote": "Apply congruence of the renderer to the assumed property equality; this is observational equality only.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {M : Type u} {P : Type v} {C : Type w} {B : Type z} {V : Type _} (ui : Catalog.ModelViewViewModel M P C B) (render : B → V) (s t : M × P), ui.properties s = ui.properties t → render (ui.properties s) = render (ui.properties t)",
    "formulationSource": "urn:csabs:source/ui-design-patterns-lean",
    "formulationLocator": "Catalog.mvvm_binding_extensionality",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "s∈M×P; command:C×(M×P)→M×P; properties:M×P→B; render:B→V; Apply congruence of the renderer to the assumed property equality; this is observational equality only.",
    "leanModelLimitations": "Identity equality, pure total sequential commands and synchronous settled one-way binding. M,P,B inhabited via initial and properties. C or V may be empty when the required functions admit it. No two-way binding, change-notification timing, reentrancy, observable collections, effects, lifecycle or framework implementation proof. No enforcement of architectural source-code dependency directions is proved.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ModelViewViewModel-basis\": \"Selected defining composition is discharged by actual function/product definitions; Apply congruence of the renderer to the assumed property equality; this is observational equality only.\"}"
  }
]
```
<!-- graph-record:end -->
