# Category (objects and morphisms)

Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities.

**Notation:** Hom(X,Y), 1_X, g ∘ f

**Stable ID:** `urn:csabs:concept/Category`

**Categories:** Category theory

**Kind:** Mathematical structure

**Related concepts:** [Total function](Function.md), [Monoid](Monoid.md)

**Synonyms:** Ordinary category; Category with typed arrows

## Backlinks

- [Covariant functor](Functor.md) — `requiresConcept`

## Mathematical formulation

Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities. ∀ f:X→Y, 1\_Y ∘ f = f. ∀ f:X→Y, f ∘ 1\_X = f. ∀ f:W→X, g:X→Y, h:Y→Z, h ∘ (g ∘ f) = (h ∘ g) ∘ f.

**Lean formulation** (in its source module context):

```lean
abbrev CategoryModel (C : Type u) := CategoryTheory.Category.{v} C
```

**Source:** [`Catalog.Categorical.CategoryModel`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities.

**Limits:** Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Left identity; Right identity; Associativity.

**basisKind:** defined-structure

**basisScope:** Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-Category-identity"></a>

### Identity arrow

`urn:csabs:operation/Category-identity`

**signature:** X ↦ 1_X ∈ Hom(X,X)

**description:** Return the identity for each object.

<a id="node-urn-csabs-operation-Category-compose"></a>

### Arrow composition

`urn:csabs:operation/Category-compose`

**signature:** Hom(Y,Z) × Hom(X,Y) → Hom(X,Z)

**description:** Return g ∘ f for matching middle object Y, with f first.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-Category-left-unit"></a>

### Left identity

`urn:csabs:axiom/Category-left-unit`

**description:** Postcomposition with an identity preserves the arrow.

**statement:** Postcomposition with an identity preserves the arrow.

**formalStatement:** ∀ f:X→Y, 1_Y ∘ f = f

**assumptions:** Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — Category/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Category/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-Category-right-unit"></a>

### Right identity

`urn:csabs:axiom/Category-right-unit`

**description:** Precomposition with an identity preserves the arrow.

**statement:** Precomposition with an identity preserves the arrow.

**formalStatement:** ∀ f:X→Y, f ∘ 1_X = f

**assumptions:** Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — Category/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Category/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-Category-associativity"></a>

### Associativity

`urn:csabs:axiom/Category-associativity`

**description:** Regrouping three composable arrows preserves their composite.

**statement:** Regrouping three composable arrows preserves their composite.

**formalStatement:** ∀ f:W→X, g:X→Y, h:Y→Z, h ∘ (g ∘ f) = (h ∘ g) ∘ f

**assumptions:** Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — Category/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Category/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-Category-functionCategoryLaws"></a>

### Types and total functions satisfy both identity equations and associativity.

`urn:csabs:theorem/Category-functionCategoryLaws`

**description:** Types and total functions satisfy both identity equations and associativity.

**statement:** Types and total functions satisfy both identity equations and associativity.

**formalStatement:** ∀ f:A→B, g:B→C, h:C→D, f ∘ id_A = f ∧ id_B ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f

**assumptions:** Types lie in a fixed universe and arrows are total pure functions with extensional equality.

**dependsOn:** [Left identity](Category.md#node-urn-csabs-axiom-Category-left-unit); [Right identity](Category.md#node-urn-csabs-axiom-Category-right-unit); [Associativity](Category.md#node-urn-csabs-axiom-Category-associativity)

**proofSketch:** Evaluate both sides on an input. Both unit equations reduce to f(x) and both composites reduce to h(g(f(x))).

**reviewStatus:** registered Lean witness

**source:** [Mathlib category theory — Category/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Category/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc

**sourceNote:** Instantiate the defining equations as described in the proof sketch.

**provenanceKind:** derived

#### Mathematical formulation

∀ f:A→B, g:B→C, h:C→D, f ∘ id\_A = f ∧ id\_B ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f

**Lean formulation** (in its source module context):

```lean
∀ {A B C D : Type u} (f : A → B) (g : B → C) (h : C → D), f ∘ id = f ∧ id ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f
```

**Source:** [`Catalog.Categorical.functionCategoryLaws`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** Types and total functions satisfy both identity equations and associativity.

**Limits:** Concrete model only. Types lie in a fixed universe and arrows are total pure functions with extensional equality.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/Category-associativity": "Instantiate Associativity in the concrete model described by the theorem.",
  "urn:csabs:axiom/Category-left-unit": "Instantiate Left identity in the concrete model described by the theorem.",
  "urn:csabs:axiom/Category-right-unit": "Instantiate Right identity in the concrete model described by the theorem."
}
```

## Concept provenance

- [Mathlib category theory — Category/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Category/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/Category",
    "type": "Concept",
    "shortForm": "Category",
    "fullName": "Category (objects and morphisms)",
    "synonyms": [
      "Ordinary category",
      "Category with typed arrows"
    ],
    "category": [
      "urn:csabs:category/category-theory"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "definition": "Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities.",
    "notation": "Hom(X,Y), 1_X, g ∘ f",
    "requiresConcept": [],
    "relatedConcept": [
      "urn:csabs:concept/Function",
      "urn:csabs:concept/Monoid"
    ],
    "axiomBasis": "Left identity; Right identity; Associativity.",
    "basisKind": "defined-structure",
    "basisScope": "Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.",
    "mathematicalFormulation": "Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities. ∀ f:X→Y, 1_Y ∘ f = f. ∀ f:X→Y, f ∘ 1_X = f. ∀ f:W→X, g:X→Y, h:Y→Z, h ∘ (g ∘ f) = (h ∘ g) ∘ f.",
    "coverageStatus": "basis-reviewed",
    "hasOperation": [
      "urn:csabs:operation/Category-identity",
      "urn:csabs:operation/Category-compose"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/Category-left-unit",
      "urn:csabs:axiom/Category-right-unit",
      "urn:csabs:axiom/Category-associativity"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/Category-functionCategoryLaws"
    ],
    "source": [
      "urn:csabs:source/mathlib-categorical-Category"
    ],
    "sourceLocator": "CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.CategoryModel",
    "formulationScope": "model",
    "leanModelMapping": "Objects have a hom-set for each ordered pair, an identity at each object, and associative composition of composable arrows with two-sided identities.",
    "leanModelLimitations": "Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted.",
    "leanFormulation": "abbrev CategoryModel (C : Type u) := CategoryTheory.Category.{v} C"
  },
  {
    "id": "urn:csabs:operation/Category-identity",
    "type": "Operation",
    "concept": "urn:csabs:concept/Category",
    "name": "Identity arrow",
    "signature": "X ↦ 1_X ∈ Hom(X,X)",
    "description": "Return the identity for each object."
  },
  {
    "id": "urn:csabs:operation/Category-compose",
    "type": "Operation",
    "concept": "urn:csabs:concept/Category",
    "name": "Arrow composition",
    "signature": "Hom(Y,Z) × Hom(X,Y) → Hom(X,Z)",
    "description": "Return g ∘ f for matching middle object Y, with f first."
  },
  {
    "id": "urn:csabs:axiom/Category-left-unit",
    "type": "Axiom",
    "name": "Left identity",
    "description": "Postcomposition with an identity preserves the arrow.",
    "statement": "Postcomposition with an identity preserves the arrow.",
    "formalStatement": "∀ f:X→Y, 1_Y ∘ f = f",
    "assumptions": [
      "Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted."
    ],
    "appliesTo": [
      "urn:csabs:concept/Category"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-Category"
    ],
    "sourceLocator": "CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/Category-right-unit",
    "type": "Axiom",
    "name": "Right identity",
    "description": "Precomposition with an identity preserves the arrow.",
    "statement": "Precomposition with an identity preserves the arrow.",
    "formalStatement": "∀ f:X→Y, f ∘ 1_X = f",
    "assumptions": [
      "Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted."
    ],
    "appliesTo": [
      "urn:csabs:concept/Category"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-Category"
    ],
    "sourceLocator": "CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/Category-associativity",
    "type": "Axiom",
    "name": "Associativity",
    "description": "Regrouping three composable arrows preserves their composite.",
    "statement": "Regrouping three composable arrows preserves their composite.",
    "formalStatement": "∀ f:W→X, g:X→Y, h:Y→Z, h ∘ (g ∘ f) = (h ∘ g) ∘ f",
    "assumptions": [
      "Objects and hom-types may inhabit different universes. Equality compares parallel arrows in their hom-type. Empty object or off-diagonal hom-types are permitted."
    ],
    "appliesTo": [
      "urn:csabs:concept/Category"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-Category"
    ],
    "sourceLocator": "CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/Category-functionCategoryLaws",
    "type": "Theorem",
    "name": "Types and total functions satisfy both identity equations and associativity.",
    "description": "Types and total functions satisfy both identity equations and associativity.",
    "statement": "Types and total functions satisfy both identity equations and associativity.",
    "formalStatement": "∀ f:A→B, g:B→C, h:C→D, f ∘ id_A = f ∧ id_B ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f",
    "assumptions": [
      "Types lie in a fixed universe and arrows are total pure functions with extensional equality."
    ],
    "appliesTo": [
      "urn:csabs:concept/Category"
    ],
    "dependsOn": [
      "urn:csabs:axiom/Category-left-unit",
      "urn:csabs:axiom/Category-right-unit",
      "urn:csabs:axiom/Category-associativity"
    ],
    "proofSketch": "Evaluate both sides on an input. Both unit equations reduce to f(x) and both composites reduce to h(g(f(x))).",
    "reviewStatus": "registered Lean witness",
    "mathematicalFormulation": "∀ f:A→B, g:B→C, h:C→D, f ∘ id_A = f ∧ id_B ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f",
    "source": [
      "urn:csabs:source/mathlib-categorical-Category"
    ],
    "sourceLocator": "CategoryStruct.id, CategoryStruct.comp; Category.id_comp, comp_id, assoc",
    "sourceNote": "Instantiate the defining equations as described in the proof sketch.",
    "provenanceKind": "derived",
    "leanPremiseMapping": "{\"urn:csabs:axiom/Category-associativity\": \"Instantiate Associativity in the concrete model described by the theorem.\", \"urn:csabs:axiom/Category-left-unit\": \"Instantiate Left identity in the concrete model described by the theorem.\", \"urn:csabs:axiom/Category-right-unit\": \"Instantiate Right identity in the concrete model described by the theorem.\"}",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.functionCategoryLaws",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Types and total functions satisfy both identity equations and associativity.",
    "leanModelLimitations": "Concrete model only. Types lie in a fixed universe and arrows are total pure functions with extensional equality.",
    "leanFormulation": "∀ {A B C D : Type u} (f : A → B) (g : B → C) (h : C → D), f ∘ id = f ∧ id ∘ f = f ∧ h ∘ (g ∘ f) = (h ∘ g) ∘ f"
  }
]
```
<!-- graph-record:end -->
