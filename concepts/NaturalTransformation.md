# Natural transformation

Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square.

**Notation:** η : F ⇒ G

**Stable ID:** `urn:csabs:concept/NaturalTransformation`

**Categories:** Category theory

**Kind:** Mathematical structure

**Prerequisites:** [Covariant functor](Functor.md)

**Related concepts:** [Finite sequence (List datatype)](Sequence.md)

**Synonyms:** Natural family of morphisms

## Mathematical formulation

Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square. ∀ f:X→Y, η\_Y ∘ F(f) = G(f) ∘ η\_X.

**Lean formulation** (in its source module context):

```lean
abbrev TransformationModel {C : Type u} {D : Type w} [Category.{v} C] [Category.{x} D]
    (F G : C ⥤ D) := CategoryTheory.NatTrans F G
```

**Source:** [`Catalog.Categorical.TransformationModel`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** model

**Interpretation:** Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square.

**Limits:** F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Naturality square.

**basisKind:** defined-structure

**basisScope:** F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-NaturalTransformation-component"></a>

### Component at an object

`urn:csabs:operation/NaturalTransformation-component`

**signature:** X ↦ η_X ∈ Hom_D(FX,GX)

**description:** Return the component at each source object.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-NaturalTransformation-naturality"></a>

### Naturality square

`urn:csabs:axiom/NaturalTransformation-naturality`

**description:** Acting on a source arrow and then changing functors gives the same arrow as changing functors first.

**statement:** Acting on a source arrow and then changing functors gives the same arrow as changing functors first.

**formalStatement:** ∀ f:X→Y, η_Y ∘ F(f) = G(f) ∘ η_X

**assumptions:** F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D.

**ruleRole:** defining-rule

**reviewStatus:** editorial definition

**source:** [Mathlib category theory — NatTrans](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/NatTrans.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.NatTrans.app, naturality

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-NaturalTransformation-reverseNaturality"></a>

### List reversal is natural from the finite list functor to itself.

`urn:csabs:theorem/NaturalTransformation-reverseNaturality`

**description:** List reversal is natural from the finite list functor to itself.

**statement:** List reversal is natural from the finite list functor to itself.

**formalStatement:** ∀ f:A→B, xs:List(A), reverse(map(f,xs)) = map(f,reverse(xs))

**assumptions:** Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.

**dependsOn:** [Naturality square](NaturalTransformation.md#node-urn-csabs-axiom-NaturalTransformation-naturality)

**proofSketch:** Choose the reversal at each element type. The list map-reverse identity makes the two paths through the naturality square agree on every list.

**reviewStatus:** registered Lean witness

**source:** [Mathlib category theory — NatTrans](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/NatTrans.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library; [Lean core finite list lemmas](https://github.com/leanprover/lean4/blob/v4.35.0/src/lean/Init/Data/List/Lemmas.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.NatTrans.app, naturality; Lean Init.Data.List.Lemmas, List.map_reverse

**sourceNote:** Instantiate the defining equations as described in the proof sketch.

**provenanceKind:** derived

#### Mathematical formulation

∀ f:A→B, xs:List(A), reverse(map(f,xs)) = map(f,reverse(xs))

**Lean formulation** (in its source module context):

```lean
∀ {A B : Type u} (f : A → B) (xs : List A), (xs.map f).reverse = xs.reverse.map f
```

**Source:** [`Catalog.Categorical.reverseNaturality`](../lean/Catalog/CategoryTheory.lean); consulted 2026-11-29.

**Scope:** registered-witness-type

**Interpretation:** List reversal is natural from the finite list functor to itself.

**Limits:** Concrete model only. Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/NaturalTransformation-naturality": "Instantiate Naturality square in the concrete model described by the theorem."
}
```

## Concept provenance

- [Mathlib category theory — NatTrans](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/CategoryTheory/NatTrans.lean); accessedOn: 2026-11-29; sourceRole: consulted-primary-formal-library

**sourceLocator:** CategoryTheory.NatTrans.app, naturality

**sourceNote:** Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/NaturalTransformation",
    "type": "Concept",
    "shortForm": "NaturalTransformation",
    "fullName": "Natural transformation",
    "synonyms": [
      "Natural family of morphisms"
    ],
    "category": [
      "urn:csabs:category/category-theory"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "definition": "Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square.",
    "notation": "η : F ⇒ G",
    "requiresConcept": [
      "urn:csabs:concept/Functor"
    ],
    "relatedConcept": [
      "urn:csabs:concept/Sequence"
    ],
    "axiomBasis": "Naturality square.",
    "basisKind": "defined-structure",
    "basisScope": "F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D.",
    "mathematicalFormulation": "Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square. ∀ f:X→Y, η_Y ∘ F(f) = G(f) ∘ η_X.",
    "coverageStatus": "basis-reviewed",
    "hasOperation": [
      "urn:csabs:operation/NaturalTransformation-component"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/NaturalTransformation-naturality"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/NaturalTransformation-reverseNaturality"
    ],
    "source": [
      "urn:csabs:source/mathlib-categorical-NaturalTransformation"
    ],
    "sourceLocator": "CategoryTheory.NatTrans.app, naturality",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.TransformationModel",
    "formulationScope": "model",
    "leanModelMapping": "Between parallel functors F and G, a natural transformation assigns a component FX → GX to each object X so that every source arrow gives a commuting square.",
    "leanModelLimitations": "F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D.",
    "leanFormulation": "abbrev TransformationModel {C : Type u} {D : Type w} [Category.{v} C] [Category.{x} D]\n    (F G : C ⥤ D) := CategoryTheory.NatTrans F G"
  },
  {
    "id": "urn:csabs:operation/NaturalTransformation-component",
    "type": "Operation",
    "concept": "urn:csabs:concept/NaturalTransformation",
    "name": "Component at an object",
    "signature": "X ↦ η_X ∈ Hom_D(FX,GX)",
    "description": "Return the component at each source object."
  },
  {
    "id": "urn:csabs:axiom/NaturalTransformation-naturality",
    "type": "Axiom",
    "name": "Naturality square",
    "description": "Acting on a source arrow and then changing functors gives the same arrow as changing functors first.",
    "statement": "Acting on a source arrow and then changing functors gives the same arrow as changing functors first.",
    "formalStatement": "∀ f:X→Y, η_Y ∘ F(f) = G(f) ∘ η_X",
    "assumptions": [
      "F,G:C→D are covariant functors with the same source and target. Naturality uses equality of parallel arrows in D."
    ],
    "appliesTo": [
      "urn:csabs:concept/NaturalTransformation"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "editorial definition",
    "source": [
      "urn:csabs:source/mathlib-categorical-NaturalTransformation"
    ],
    "sourceLocator": "CategoryTheory.NatTrans.app, naturality",
    "sourceNote": "Uses the typed operations and equations of the pinned declaration. Composition is written in conventional right-to-left order.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:theorem/NaturalTransformation-reverseNaturality",
    "type": "Theorem",
    "name": "List reversal is natural from the finite list functor to itself.",
    "description": "List reversal is natural from the finite list functor to itself.",
    "statement": "List reversal is natural from the finite list functor to itself.",
    "formalStatement": "∀ f:A→B, xs:List(A), reverse(map(f,xs)) = map(f,reverse(xs))",
    "assumptions": [
      "Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity."
    ],
    "appliesTo": [
      "urn:csabs:concept/NaturalTransformation"
    ],
    "dependsOn": [
      "urn:csabs:axiom/NaturalTransformation-naturality"
    ],
    "proofSketch": "Choose the reversal at each element type. The list map-reverse identity makes the two paths through the naturality square agree on every list.",
    "reviewStatus": "registered Lean witness",
    "mathematicalFormulation": "∀ f:A→B, xs:List(A), reverse(map(f,xs)) = map(f,reverse(xs))",
    "source": [
      "urn:csabs:source/mathlib-categorical-NaturalTransformation",
      "urn:csabs:source/lean-core-list-mapping"
    ],
    "sourceLocator": "CategoryTheory.NatTrans.app, naturality; Lean Init.Data.List.Lemmas, List.map_reverse",
    "sourceNote": "Instantiate the defining equations as described in the proof sketch.",
    "provenanceKind": "derived",
    "leanPremiseMapping": "{\"urn:csabs:axiom/NaturalTransformation-naturality\": \"Instantiate Naturality square in the concrete model described by the theorem.\"}",
    "formulationSource": "urn:csabs:source/lean-categorical-models",
    "formulationLocator": "Catalog.Categorical.reverseNaturality",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "List reversal is natural from the finite list functor to itself.",
    "leanModelLimitations": "Concrete model only. Types lie in a fixed universe. Functions are total and pure; list equality observes element order and multiplicity.",
    "leanFormulation": "∀ {A B : Type u} (f : A → B) (xs : List A), (xs.map f).reverse = xs.reverse.map f"
  }
]
```
<!-- graph-record:end -->
