# Labelled weak composition of a natural total

A natural count vector on a finite labelled category set whose coordinates sum to a fixed natural total; zero parts are allowed.

**Notation:** C_I(n)={α:I→ℕ | Σᵢαᵢ=n}

**Stable ID:** `urn:csabs:concept/WeakComposition`

**Categories:** Algebra, Probability and stochastic models

**Kind:** Mathematical structure

**Prerequisites:** [Multiset](Multiset.md)

**Related concepts:** [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md), [Multinomial count distribution](MultinomialDistribution.md)

**Synonyms:** Fixed-total natural count vector; Labelled weak composition

## Backlinks

- [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md) — `requiresConcept`
- [Multinomial count distribution](MultinomialDistribution.md) — `requiresConcept`
- [Multiset](Multiset.md) — `relatedConcept`

## Mathematical formulation

For finite I and n∈ℕ, C\_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**Lean formulation** (in its source module context):

```lean
abbrev WeakCompositionModel (I : Type u) [Fintype I] (n : ℕ) :=
  {a : I → ℕ // ∑ i, a i = n}
```

**Source:** [`Catalog.WeakCompositionModel`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** model

**Interpretation:** C_I(n) ↦ {a:I→ℕ // ∑i,a i=n}; enumeration uses Finset.piAntidiag univ n. Equality ignores proof terms.

**Limits:** No enumeration order, stars-and-bars cardinality, positive-parts composition or complexity claim.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**basisKind:** extensional-structural-definition

**basisScope:** Finite I, n≥0; zero parts allowed and categories labelled. Empty I gives one vector at n=0 and none at n>0. On finite I these functions identify with the multi-index presentation of Multiset via finite support; this is a restriction at fixed total, not closure under addition.

**reviewStatus:** Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-WeakComposition-coordinates"></a>

### coordinates

`urn:csabs:op/WeakComposition-coordinates`

**signature:** C_I(n) → (I → ℕ)

**description:** Forget sum proof, retaining all coordinates.

<a id="node-urn-csabs-op-WeakComposition-enumerate"></a>

### enumerate

`urn:csabs:op/WeakComposition-enumerate`

**signature:** (finite I) × ℕ → FinSet(I → ℕ)

**description:** Returns all and only count vectors of total n, with no enumeration order promised.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-WeakComposition-basis"></a>

### Labelled weak composition of a natural total defining basis

`urn:csabs:axiom/WeakComposition-basis`

**statement:** For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**formalStatement:** For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**assumptions:** Finite I, n≥0; zero parts allowed and categories labelled. Empty I gives one vector at n=0 and none at n>0. On finite I these functions identify with the multi-index presentation of Multiset via finite support; this is a restriction at fixed total, not closure under addition.

**ruleRole:** defining-constraint

**source:** [Mathlib pinned finite function antidiagonals](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Order/Antidiag/Pi.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero

**sourceNote:** Natural-valued finite function antidiagonal specialized to the full finite category set.

**provenanceKind:** adapted

**reviewStatus:** Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-WeakComposition-model-satisfaction"></a>

### Concrete Labelled weak composition of a natural total model satisfies its selected basis

`urn:csabs:theorem/WeakComposition-model-satisfaction`

**statement:** For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**formalStatement:** For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**assumptions:** Exactly the displayed concept assumptions; no target-law hypotheses.

**dependsOn:** [Labelled weak composition of a natural total defining basis](WeakComposition.md#node-urn-csabs-axiom-WeakComposition-basis)

**proofSketch:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned finite function antidiagonals](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Order/Antidiag/Pi.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.weakComposition_basis and Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero

**sourceNote:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**provenanceKind:** derived

#### Mathematical formulation

For finite I and n∈ℕ, C\_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} [Fintype I] [DecidableEq I] (n : ℕ), (∀ a : Catalog.WeakCompositionModel I n, ∑ i, a.val i = n) ∧
    (∀ a b : Catalog.WeakCompositionModel I n, a = b ↔ ∀ i, a.val i = b.val i) ∧
    (∀ a : I → ℕ, a ∈ Finset.piAntidiag Finset.univ n ↔ ∑ i, a i = n) ∧
    Finset.piAntidiag (Finset.univ : Finset I) 0 = {0}
```

**Source:** [`Catalog.weakComposition_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** C_I(n) ↦ {a:I→ℕ // ∑i,a i=n}; enumeration uses Finset.piAntidiag univ n. Equality ignores proof terms.

**Limits:** No enumeration order, stars-and-bars cardinality, positive-parts composition or complexity claim.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/WeakComposition-basis": "Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field."
}
```

## Concept provenance

- [Mathlib pinned finite function antidiagonals](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Order/Antidiag/Pi.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero

**sourceNote:** Natural-valued finite function antidiagonal specialized to the full finite category set.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/WeakComposition",
    "type": "Concept",
    "shortForm": "WeakComposition",
    "fullName": "Labelled weak composition of a natural total",
    "definition": "A natural count vector on a finite labelled category set whose coordinates sum to a fixed natural total; zero parts are allowed.",
    "notation": "C_I(n)={α:I→ℕ | Σᵢαᵢ=n}",
    "synonyms": [
      "Fixed-total natural count vector",
      "Labelled weak composition"
    ],
    "category": [
      "urn:csabs:category/algebra",
      "urn:csabs:category/probability"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Finite I, n≥0; zero parts allowed and categories labelled. Empty I gives one vector at n=0 and none at n>0. On finite I these functions identify with the multi-index presentation of Multiset via finite support; this is a restriction at fixed total, not closure under addition.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.",
    "hasOperation": [
      "urn:csabs:op/WeakComposition-coordinates",
      "urn:csabs:op/WeakComposition-enumerate"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/WeakComposition-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/WeakComposition-model-satisfaction"
    ],
    "requiresConcept": [
      "urn:csabs:concept/Multiset"
    ],
    "relatedConcept": [
      "urn:csabs:concept/MultinomialCoefficient",
      "urn:csabs:concept/MultinomialDistribution"
    ],
    "mathematicalFormulation": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "source": [
      "urn:csabs:source/weak-composition-mathlib-pinned"
    ],
    "sourceLocator": "Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero",
    "sourceNote": "Natural-valued finite function antidiagonal specialized to the full finite category set.",
    "provenanceKind": "adapted",
    "leanFormulation": "abbrev WeakCompositionModel (I : Type u) [Fintype I] (n : ℕ) :=\n  {a : I → ℕ // ∑ i, a i = n}",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.WeakCompositionModel",
    "formulationScope": "model",
    "leanModelMapping": "C_I(n) ↦ {a:I→ℕ // ∑i,a i=n}; enumeration uses Finset.piAntidiag univ n. Equality ignores proof terms.",
    "leanModelLimitations": "No enumeration order, stars-and-bars cardinality, positive-parts composition or complexity claim."
  },
  {
    "id": "urn:csabs:op/WeakComposition-coordinates",
    "type": "Operation",
    "name": "coordinates",
    "signature": "C_I(n) → (I → ℕ)",
    "description": "Forget sum proof, retaining all coordinates.",
    "concept": "urn:csabs:concept/WeakComposition"
  },
  {
    "id": "urn:csabs:op/WeakComposition-enumerate",
    "type": "Operation",
    "name": "enumerate",
    "signature": "(finite I) × ℕ → FinSet(I → ℕ)",
    "description": "Returns all and only count vectors of total n, with no enumeration order promised.",
    "concept": "urn:csabs:concept/WeakComposition"
  },
  {
    "id": "urn:csabs:axiom/WeakComposition-basis",
    "type": "Axiom",
    "name": "Labelled weak composition of a natural total defining basis",
    "statement": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "formalStatement": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "assumptions": "Finite I, n≥0; zero parts allowed and categories labelled. Empty I gives one vector at n=0 and none at n>0. On finite I these functions identify with the multi-index presentation of Multiset via finite support; this is a restriction at fixed total, not closure under addition.",
    "appliesTo": [
      "urn:csabs:concept/WeakComposition"
    ],
    "ruleRole": "defining-constraint",
    "source": [
      "urn:csabs:source/weak-composition-mathlib-pinned"
    ],
    "sourceLocator": "Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero",
    "sourceNote": "Natural-valued finite function antidiagonal specialized to the full finite category set.",
    "provenanceKind": "adapted",
    "reviewStatus": "Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem."
  },
  {
    "id": "urn:csabs:theorem/WeakComposition-model-satisfaction",
    "type": "Theorem",
    "name": "Concrete Labelled weak composition of a natural total model satisfies its selected basis",
    "statement": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "formalStatement": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "assumptions": "Exactly the displayed concept assumptions; no target-law hypotheses.",
    "appliesTo": [
      "urn:csabs:concept/WeakComposition"
    ],
    "dependsOn": [
      "urn:csabs:axiom/WeakComposition-basis"
    ],
    "proofSketch": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For finite I and n∈ℕ, C_I(n) is the subtype of natural functions with Σᵢαᵢ=n, with coordinate equality. enumerate(I,n) is a finite set with α∈enumerate(I,n) iff Σᵢαᵢ=n. enumerate(I,0)={0}.",
    "source": [
      "urn:csabs:source/weak-composition-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Catalog.weakComposition_basis and Pi.lean: piAntidiag, mem_piAntidiag, piAntidiag_zero",
    "sourceNote": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} [Fintype I] [DecidableEq I] (n : ℕ), (∀ a : Catalog.WeakCompositionModel I n, ∑ i, a.val i = n) ∧\n    (∀ a b : Catalog.WeakCompositionModel I n, a = b ↔ ∀ i, a.val i = b.val i) ∧\n    (∀ a : I → ℕ, a ∈ Finset.piAntidiag Finset.univ n ↔ ∑ i, a i = n) ∧\n    Finset.piAntidiag (Finset.univ : Finset I) 0 = {0}",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.weakComposition_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "C_I(n) ↦ {a:I→ℕ // ∑i,a i=n}; enumeration uses Finset.piAntidiag univ n. Equality ignores proof terms.",
    "leanModelLimitations": "No enumeration order, stars-and-bars cardinality, positive-parts composition or complexity claim.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/WeakComposition-basis\": \"Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field.\"}"
  }
]
```
<!-- graph-record:end -->
