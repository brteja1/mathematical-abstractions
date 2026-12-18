# Covariant functor

A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition.

**Notation:** F : C → D

**Stable ID:** `urn:csabs:concept/Functor`

**Categories:** Category theory

**Kind:** Mathematical structure

**Prerequisites:** [Category (objects and morphisms)](Category.md)

**Related concepts:** [Finite sequence (List datatype)](Sequence.md)

**Synonyms:** Covariant mapping of categories

## Backlinks

- [Natural transformation](NaturalTransformation.md) — `requiresConcept`

## Mathematical formulation

A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition. ∀ X, F(1\_X) = 1\_{FX}. ∀ f:X→Y, g:Y→Z, F(g ∘ f) = F(g) ∘ F(f).

**Lean formulation** (in its source module context):

```lean
abbrev FunctorModel (C : Type u) (D : Type w) [Category.{v} C] [Category.{x} D] :=
  CategoryTheory.Functor C D
```

**Source:** [`Catalog.Categorical.FunctorModel`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition.

**Limits:** C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Preservation of identities; Preservation of composition.

**basisKind:** defined-structure

**basisScope:** C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-Functor-object"></a>

### Object mapping

`urn:csabs:operation/Functor-object`

**signature:** Ob(C) → Ob(D)

**description:** Assign a target object to every source object.

<a id="node-urn-csabs-operation-Functor-map"></a>

### Arrow mapping

`urn:csabs:operation/Functor-map`

**signature:** Hom_C(X,Y) → Hom_D(FX,FY)

**description:** Map every source arrow between its mapped endpoints.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-Functor-identity"></a>

### Preservation of identities

`urn:csabs:axiom/Functor-identity`

**description:** The image of an identity is the identity at the mapped object.

**statement:** The image of an identity is the identity at the mapped object.

**formalStatement:** ∀ X, F(1_X) = 1_{FX}

**assumptions:** C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — Functor/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Functor/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.Functor.obj, map, map_id, map_comp

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-Functor-composition"></a>

### Preservation of composition

`urn:csabs:axiom/Functor-composition`

**description:** Mapping a composite equals composing the mapped arrows in order.

**statement:** Mapping a composite equals composing the mapped arrows in order.

**formalStatement:** ∀ f:X→Y, g:Y→Z, F(g ∘ f) = F(g) ∘ F(f)

**assumptions:** C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — Functor/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Functor/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.Functor.obj, map, map_id, map_comp

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-Functor-sequenceMapLaws"></a>

### Finite list mapping preserves identities and composition.

`urn:csabs:theorem/Functor-sequenceMapLaws`

**description:** Finite list mapping preserves identities and composition.

**statement:** Finite list mapping preserves identities and composition.

**formalStatement:** ∀ f:A→B, g:B→C, xs:List(A), map(id,xs)=xs ∧ map(g∘f,xs)=map(g,map(f,xs))

**assumptions:** Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.

**dependsOn:** [Preservation of identities](Functor.md#node-urn-csabs-axiom-Functor-identity); [Preservation of composition](Functor.md#node-urn-csabs-axiom-Functor-composition)

**proofSketch:** Use types and total functions for both categories and send A to List(A). Induction on the list gives map-id and map-composition, including the empty list.

**reviewStatus:** registered Lean witness

**source:** [Mathlib category theory — Functor/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Functor/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; [Lean core finite list lemmas](https://github.com/leanprover/lean4/blob/v4.35.0/src/lean/Init/Data/List/Lemmas.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.Functor.obj, map, map_id, map_comp; Lean Init.Data.List.Lemmas, List.map_id, List.map_map

**sourceNote:** Instantiate the defining equations as described in the proof sketch.

**provenanceKind:** derived

#### Mathematical formulation

∀ f:A→B, g:B→C, xs:List(A), map(id,xs)=xs ∧ map(g∘f,xs)=map(g,map(f,xs))

**Lean formulation** (in its source module context):

```lean
∀ {A B C : Type u} (f : A → B) (g : B → C) (xs : List A), xs.map id = xs ∧ xs.map (g ∘ f) = (xs.map f).map g
```

**Source:** [`Catalog.Categorical.sequenceMapLaws`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** Finite list mapping preserves identities and composition.

**Limits:** Concrete model only. Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/Functor-composition": "Instantiate Preservation of composition in the concrete model described by the theorem.",
  "urn:csabs:axiom/Functor-identity": "Instantiate Preservation of identities in the concrete model described by the theorem."
}
```

## Concept provenance

- [Mathlib category theory — Functor/Basic](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/Functor/Basic.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.Functor.obj, map, map_id, map_comp

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/Functor",
    "type": "Concept",
    "shortForm": "Functor",
    "fullName": "Covariant functor",
    "synonyms": [
      "Covariant mapping of categories"
    ],
    "category": [
      "urn:csabs:category/category-theory"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "definition": "A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition.",
    "notation": "F : C → D",
    "requiresConcept": [
      "urn:csabs:concept/Category"
    ],
    "relatedConcept": [
      "urn:csabs:concept/Sequence"
    ],
    "axiomBasis": "Preservation of identities; Preservation of composition.",
    "basisKind": "defined-structure",
    "basisScope": "C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.",
    "mathematicalFormulation": "A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition. ∀ X, F(1_X) = 1_{FX}. ∀ f:X→Y, g:Y→Z, F(g ∘ f) = F(g) ∘ F(f).",
    "coverageStatus": "basis-reviewed",
    "hasOperation": [
      "urn:csabs:operation/Functor-object",
      "urn:csabs:operation/Functor-map"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/Functor-identity",
      "urn:csabs:axiom/Functor-composition"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/Functor-sequenceMapLaws"
    ],
    "source": [
      "urn:csabs:source/mathlib-categorical-Functor"
    ],
    "sourceLocator": "CategoryTheory.Functor.obj, map, map_id, map_comp",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.FunctorModel",
    "formulationScope": "model",
    "leanModelMapping": "A functor sends objects and arrows of C to objects and arrows of D, preserving their endpoints, identities and composition.",
    "leanModelLimitations": "C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D.",
    "leanFormulation": "abbrev FunctorModel (C : Type u) (D : Type w) [Category.{v} C] [Category.{x} D] :=\n  CategoryTheory.Functor C D"
  },
  {
    "id": "urn:csabs:operation/Functor-object",
    "type": "Operation",
    "concept": "urn:csabs:concept/Functor",
    "name": "Object mapping",
    "signature": "Ob(C) → Ob(D)",
    "description": "Assign a target object to every source object."
  },
  {
    "id": "urn:csabs:operation/Functor-map",
    "type": "Operation",
    "concept": "urn:csabs:concept/Functor",
    "name": "Arrow mapping",
    "signature": "Hom_C(X,Y) → Hom_D(FX,FY)",
    "description": "Map every source arrow between its mapped endpoints."
  },
  {
    "id": "urn:csabs:axiom/Functor-identity",
    "type": "Axiom",
    "name": "Preservation of identities",
    "description": "The image of an identity is the identity at the mapped object.",
    "statement": "The image of an identity is the identity at the mapped object.",
    "formalStatement": "∀ X, F(1_X) = 1_{FX}",
    "assumptions": [
      "C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D."
    ],
    "appliesTo": [
      "urn:csabs:concept/Functor"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-Functor"
    ],
    "sourceLocator": "CategoryTheory.Functor.obj, map, map_id, map_comp",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/Functor-composition",
    "type": "Axiom",
    "name": "Preservation of composition",
    "description": "Mapping a composite equals composing the mapped arrows in order.",
    "statement": "Mapping a composite equals composing the mapped arrows in order.",
    "formalStatement": "∀ f:X→Y, g:Y→Z, F(g ∘ f) = F(g) ∘ F(f)",
    "assumptions": [
      "C and D are ordinary categories. Arrows keep their direction. Equations use equality of parallel arrows in D."
    ],
    "appliesTo": [
      "urn:csabs:concept/Functor"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-Functor"
    ],
    "sourceLocator": "CategoryTheory.Functor.obj, map, map_id, map_comp",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/Functor-sequenceMapLaws",
    "type": "Theorem",
    "name": "Finite list mapping preserves identities and composition.",
    "description": "Finite list mapping preserves identities and composition.",
    "statement": "Finite list mapping preserves identities and composition.",
    "formalStatement": "∀ f:A→B, g:B→C, xs:List(A), map(id,xs)=xs ∧ map(g∘f,xs)=map(g,map(f,xs))",
    "assumptions": [
      "Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity."
    ],
    "appliesTo": [
      "urn:csabs:concept/Functor"
    ],
    "dependsOn": [
      "urn:csabs:axiom/Functor-identity",
      "urn:csabs:axiom/Functor-composition"
    ],
    "proofSketch": "Use types and total functions for both categories and send A to List(A). Induction on the list gives map-id and map-composition, including the empty list.",
    "reviewStatus": "registered Lean witness",
    "mathematicalFormulation": "∀ f:A→B, g:B→C, xs:List(A), map(id,xs)=xs ∧ map(g∘f,xs)=map(g,map(f,xs))",
    "source": [
      "urn:csabs:source/mathlib-categorical-Functor",
      "urn:csabs:source/lean-core-list-mapping"
    ],
    "sourceLocator": "CategoryTheory.Functor.obj, map, map_id, map_comp; Lean Init.Data.List.Lemmas, List.map_id, List.map_map",
    "sourceNote": "Instantiate the defining equations as described in the proof sketch.",
    "provenanceKind": "derived",
    "leanPremiseMapping": "{\"urn:csabs:axiom/Functor-composition\": \"Instantiate Preservation of composition in the concrete model described by the theorem.\", \"urn:csabs:axiom/Functor-identity\": \"Instantiate Preservation of identities in the concrete model described by the theorem.\"}",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.sequenceMapLaws",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Finite list mapping preserves identities and composition.",
    "leanModelLimitations": "Concrete model only. Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.",
    "leanFormulation": "∀ {A B C : Type u} (f : A → B) (g : B → C) (xs : List A), xs.map id = xs ∧ xs.map (g ∘ f) = (xs.map f).map g"
  }
]
```
<!-- graph-record:end -->
