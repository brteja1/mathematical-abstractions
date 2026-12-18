# Multinomial coefficient of a labelled count vector

The exact natural coefficient giving the multiplicity of a monomial in a power of a finite sum, indexed by a count vector.

**Notation:** M(α)=(Σᵢαᵢ)!/∏ᵢαᵢ!; (n;α) for Σα=n

**Stable ID:** `urn:csabs:concept/MultinomialCoefficient`

**Categories:** Algebra, Probability and stochastic models

**Kind:** Mathematical structure

**Prerequisites:** [Labelled weak composition of a natural total](WeakComposition.md), [Natural Number](NaturalNumber.md)

**Related concepts:** [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md), [Multinomial count distribution](MultinomialDistribution.md)

**Synonyms:** Multinomial combinatorial coefficient; Factorial-ratio multinomial coefficient

## Backlinks

- [Multinomial count distribution](MultinomialDistribution.md) — `requiresConcept`
- [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md) — `relatedConcept`
- [Labelled weak composition of a natural total](WeakComposition.md) — `relatedConcept`

## Mathematical formulation

For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**Lean formulation** (in its source module context):

```lean
abbrev MultinomialCoefficientModel {I : Type u} [Fintype I] (a : I → ℕ) :=
  Nat.multinomial Finset.univ a
```

**Source:** [`Catalog.MultinomialCoefficientModel`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** model

**Interpretation:** M(a) ↦ Nat.multinomial Finset.univ a; natural cast into a semiring is used for expansion and mass.

**Limits:** No combinatorial bijection/counting proof registered; positivity and exact factorial identity are compiled.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**basisKind:** extensional-structural-definition

**basisScope:** Unbounded natural arithmetic; 0!=1, empty product=1. Empty I and the zero vector have coefficient 1. No fixed-width overflow or floating-point approximation.

**reviewStatus:** Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-MultinomialCoefficient-coefficient"></a>

### coefficient

`urn:csabs:op/MultinomialCoefficient-coefficient`

**signature:** (I → ℕ) → ℕ, for finite I

**description:** Total exact coefficient; total is inferred from the counts, so no inconsistent n parameter.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-MultinomialCoefficient-basis"></a>

### Multinomial coefficient of a labelled count vector defining basis

`urn:csabs:axiom/MultinomialCoefficient-basis`

**statement:** For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**formalStatement:** For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**assumptions:** Unbounded natural arithmetic; 0!=1, empty product=1. Empty I and the zero vector have coefficient 1. No fixed-width overflow or floating-point approximation.

**ruleRole:** defining-constraint

**source:** [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec

**sourceNote:** Restrict finite-set definition to univ; divisibility identity establishes exactness of the natural quotient.

**provenanceKind:** adapted

**reviewStatus:** Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-MultinomialCoefficient-model-satisfaction"></a>

### Concrete Multinomial coefficient of a labelled count vector model satisfies its selected basis

`urn:csabs:theorem/MultinomialCoefficient-model-satisfaction`

**statement:** For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**formalStatement:** For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**assumptions:** Exactly the displayed concept assumptions; no target-law hypotheses.

**dependsOn:** [Multinomial coefficient of a labelled count vector defining basis](MultinomialCoefficient.md#node-urn-csabs-axiom-MultinomialCoefficient-basis)

**proofSketch:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.multinomialCoefficient_basis and Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec

**sourceNote:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**provenanceKind:** derived

#### Mathematical formulation

For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} [Fintype I] (a : I → ℕ), Catalog.MultinomialCoefficientModel a = (∑ i, a i).factorial / ∏ i, (a i).factorial ∧
    0 < Catalog.MultinomialCoefficientModel a ∧
    (∏ i, (a i).factorial) * Catalog.MultinomialCoefficientModel a = (∑ i, a i).factorial
```

**Source:** [`Catalog.multinomialCoefficient_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** M(a) ↦ Nat.multinomial Finset.univ a; natural cast into a semiring is used for expansion and mass.

**Limits:** No combinatorial bijection/counting proof registered; positivity and exact factorial identity are compiled.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/MultinomialCoefficient-basis": "Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field."
}
```

<a id="node-urn-csabs-theorem-MultinomialCoefficient-expansion"></a>

### Multinomial expansion over a commutative semiring

`urn:csabs:theorem/MultinomialCoefficient-expansion`

**statement:** For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ_{α∈C_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.

**formalStatement:** For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ_{α∈C_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.

**assumptions:** Finite I; exact commutative semiring; natural powers and natural-number coefficient casts. Empty sum and n=0 use 0^0=1.

**dependsOn:** [Multinomial coefficient of a labelled count vector defining basis](MultinomialCoefficient.md#node-urn-csabs-axiom-MultinomialCoefficient-basis); [Labelled weak composition of a natural total defining basis](WeakComposition.md#node-urn-csabs-axiom-WeakComposition-basis)

**proofSketch:** Apply the pinned finite-sum multinomial theorem; its finite antidiagonal is exactly the recorded count enumeration.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Finset.sum_pow_eq_sum_piAntidiag; Catalog.multinomial_expansion

**sourceNote:** Apply the pinned finite-sum multinomial theorem; its finite antidiagonal is exactly the recorded count enumeration.

**provenanceKind:** derived

#### Mathematical formulation

For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ\_{α∈C\_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} {R : Type v} [Fintype I] [DecidableEq I] [CommSemiring R] (x : I → R) (n : ℕ), (∑ i, x i)^n = ∑ a ∈ Finset.piAntidiag Finset.univ n, (Catalog.MultinomialCoefficientModel a : R) * ∏ i, x i ^ a i
```

**Source:** [`Catalog.multinomial_expansion`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** Finite I and semiring R map to univ and natural casts; no noncommutative extension.

**Limits:** No separate combinatorial word-counting bijection proof; compiled identity covers empty/boundary cases.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/MultinomialCoefficient-basis": "Coefficient is Nat.multinomial univ; finite factorial multiplicity.",
  "urn:csabs:axiom/WeakComposition-basis": "C_I(n) enumerated by piAntidiag univ n."
}
```

## Concept provenance

- [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec

**sourceNote:** Restrict finite-set definition to univ; divisibility identity establishes exactness of the natural quotient.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/MultinomialCoefficient",
    "type": "Concept",
    "shortForm": "MultinomialCoefficient",
    "fullName": "Multinomial coefficient of a labelled count vector",
    "definition": "The exact natural coefficient giving the multiplicity of a monomial in a power of a finite sum, indexed by a count vector.",
    "notation": "M(α)=(Σᵢαᵢ)!/∏ᵢαᵢ!; (n;α) for Σα=n",
    "synonyms": [
      "Multinomial combinatorial coefficient",
      "Factorial-ratio multinomial coefficient"
    ],
    "category": [
      "urn:csabs:category/algebra",
      "urn:csabs:category/probability"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Unbounded natural arithmetic; 0!=1, empty product=1. Empty I and the zero vector have coefficient 1. No fixed-width overflow or floating-point approximation.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.",
    "hasOperation": [
      "urn:csabs:op/MultinomialCoefficient-coefficient"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/MultinomialCoefficient-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/MultinomialCoefficient-model-satisfaction",
      "urn:csabs:theorem/MultinomialCoefficient-expansion"
    ],
    "requiresConcept": [
      "urn:csabs:concept/WeakComposition",
      "urn:csabs:concept/NaturalNumber"
    ],
    "relatedConcept": [
      "urn:csabs:concept/MultivariatePolynomial",
      "urn:csabs:concept/MultinomialDistribution"
    ],
    "mathematicalFormulation": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "source": [
      "urn:csabs:source/multinomial-mathlib-pinned"
    ],
    "sourceLocator": "Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec",
    "sourceNote": "Restrict finite-set definition to univ; divisibility identity establishes exactness of the natural quotient.",
    "provenanceKind": "adapted",
    "leanFormulation": "abbrev MultinomialCoefficientModel {I : Type u} [Fintype I] (a : I → ℕ) :=\n  Nat.multinomial Finset.univ a",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.MultinomialCoefficientModel",
    "formulationScope": "model",
    "leanModelMapping": "M(a) ↦ Nat.multinomial Finset.univ a; natural cast into a semiring is used for expansion and mass.",
    "leanModelLimitations": "No combinatorial bijection/counting proof registered; positivity and exact factorial identity are compiled."
  },
  {
    "id": "urn:csabs:op/MultinomialCoefficient-coefficient",
    "type": "Operation",
    "name": "coefficient",
    "signature": "(I → ℕ) → ℕ, for finite I",
    "description": "Total exact coefficient; total is inferred from the counts, so no inconsistent n parameter.",
    "concept": "urn:csabs:concept/MultinomialCoefficient"
  },
  {
    "id": "urn:csabs:axiom/MultinomialCoefficient-basis",
    "type": "Axiom",
    "name": "Multinomial coefficient of a labelled count vector defining basis",
    "statement": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "formalStatement": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "assumptions": "Unbounded natural arithmetic; 0!=1, empty product=1. Empty I and the zero vector have coefficient 1. No fixed-width overflow or floating-point approximation.",
    "appliesTo": [
      "urn:csabs:concept/MultinomialCoefficient"
    ],
    "ruleRole": "defining-constraint",
    "source": [
      "urn:csabs:source/multinomial-mathlib-pinned"
    ],
    "sourceLocator": "Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec",
    "sourceNote": "Restrict finite-set definition to univ; divisibility identity establishes exactness of the natural quotient.",
    "provenanceKind": "adapted",
    "reviewStatus": "Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem."
  },
  {
    "id": "urn:csabs:theorem/MultinomialCoefficient-model-satisfaction",
    "type": "Theorem",
    "name": "Concrete Multinomial coefficient of a labelled count vector model satisfies its selected basis",
    "statement": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "formalStatement": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "assumptions": "Exactly the displayed concept assumptions; no target-law hypotheses.",
    "appliesTo": [
      "urn:csabs:concept/MultinomialCoefficient"
    ],
    "dependsOn": [
      "urn:csabs:axiom/MultinomialCoefficient-basis"
    ],
    "proofSketch": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For finite I and α:I→ℕ, M(α)=(Σᵢαᵢ)! div (∏ᵢαᵢ!), an exact natural quotient. M(α)>0 and (∏ᵢαᵢ!)M(α)=(Σᵢαᵢ)!. In notation (n;α), n must equal Σα; no value for inconsistent supplied n is implied.",
    "source": [
      "urn:csabs:source/multinomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Catalog.multinomialCoefficient_basis and Multinomial.lean: Nat.multinomial, multinomial_pos, multinomial_spec",
    "sourceNote": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} [Fintype I] (a : I → ℕ), Catalog.MultinomialCoefficientModel a = (∑ i, a i).factorial / ∏ i, (a i).factorial ∧\n    0 < Catalog.MultinomialCoefficientModel a ∧\n    (∏ i, (a i).factorial) * Catalog.MultinomialCoefficientModel a = (∑ i, a i).factorial",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multinomialCoefficient_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "M(a) ↦ Nat.multinomial Finset.univ a; natural cast into a semiring is used for expansion and mass.",
    "leanModelLimitations": "No combinatorial bijection/counting proof registered; positivity and exact factorial identity are compiled.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/MultinomialCoefficient-basis\": \"Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field.\"}"
  },
  {
    "id": "urn:csabs:theorem/MultinomialCoefficient-expansion",
    "type": "Theorem",
    "name": "Multinomial expansion over a commutative semiring",
    "statement": "For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ_{α∈C_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.",
    "formalStatement": "For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ_{α∈C_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.",
    "assumptions": "Finite I; exact commutative semiring; natural powers and natural-number coefficient casts. Empty sum and n=0 use 0^0=1.",
    "appliesTo": [
      "urn:csabs:concept/MultinomialCoefficient"
    ],
    "dependsOn": [
      "urn:csabs:axiom/MultinomialCoefficient-basis",
      "urn:csabs:axiom/WeakComposition-basis"
    ],
    "proofSketch": "Apply the pinned finite-sum multinomial theorem; its finite antidiagonal is exactly the recorded count enumeration.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For finite I, any commutative unital semiring R, x:I→R and n∈ℕ, (Σᵢxᵢ)^n=Σ_{α∈C_I(n)}M(α)∏ᵢxᵢ^αᵢ. This includes formal polynomial expansion by taking R to be a polynomial semiring.",
    "source": [
      "urn:csabs:source/multinomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Finset.sum_pow_eq_sum_piAntidiag; Catalog.multinomial_expansion",
    "sourceNote": "Apply the pinned finite-sum multinomial theorem; its finite antidiagonal is exactly the recorded count enumeration.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} {R : Type v} [Fintype I] [DecidableEq I] [CommSemiring R] (x : I → R) (n : ℕ), (∑ i, x i)^n = ∑ a ∈ Finset.piAntidiag Finset.univ n, (Catalog.MultinomialCoefficientModel a : R) * ∏ i, x i ^ a i",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multinomial_expansion",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Finite I and semiring R map to univ and natural casts; no noncommutative extension.",
    "leanModelLimitations": "No separate combinatorial word-counting bijection proof; compiled identity covers empty/boundary cases.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/MultinomialCoefficient-basis\": \"Coefficient is Nat.multinomial univ; finite factorial multiplicity.\", \"urn:csabs:axiom/WeakComposition-basis\": \"C_I(n) enumerated by piAntidiag univ n.\"}"
  }
]
```
<!-- graph-record:end -->
