# Multinomial count distribution

The normalized finite-support mass function of category counts for a natural number of identically distributed independent categorical trials, specified by its exact closed-form mass.

**Notation:** Mult(n,p); μ(α)=1_{Σα=n} M(α)∏ᵢpᵢ^αᵢ

**Stable ID:** `urn:csabs:concept/MultinomialDistribution`

**Categories:** Probability and stochastic models

**Kind:** Mathematical structure

**Prerequisites:** [Closed finite probability simplex](ProbabilitySimplex.md), [Labelled weak composition of a natural total](WeakComposition.md), [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md)

**Specializes:** [Finitely supported probability distribution](FiniteDistribution.md)

**Related concepts:** [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md)

**Synonyms:** Multinomial probability distribution; Multinomial count law

## Backlinks

- [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md) — `relatedConcept`
- [Closed finite probability simplex](ProbabilitySimplex.md) — `relatedConcept`
- [Labelled weak composition of a natural total](WeakComposition.md) — `relatedConcept`

## Mathematical formulation

For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C\_I(n); Σ\_{α∈C\_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**Lean formulation** (in its source module context):

```lean
noncomputable def MultinomialDistributionModel {I : Type u} [Fintype I]
    (n : ℕ) (p : ProbabilitySimplexModel I) (a : I → ℕ) : ℝ≥0 :=
  if ∑ i, a i = n then (MultinomialCoefficientModel a : ℝ≥0) * ∏ i, p.val i ^ a i else 0
```

**Source:** [`Catalog.MultinomialDistributionModel`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** model

**Interpretation:** mass family n,p ↦ function (I→ℕ)→NNReal. Count support is Finset.piAntidiag univ n; .val coersion yields parent real-valued finite masses. No injective parameter encoding is asserted.

**Limits:** Mass-function interpretation, without PMF packaging, iid sample-space construction, moments, marginals, aggregation, sampling or floating-point approximation.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**basisKind:** extensional-structural-definition

**basisScope:** Exact unbounded n, finite labelled I and normalized closed-simplex p. 0^0=1. At n=0 the sole nonzero mass is 1 on the all-zero count; zero category weights are allowed. Empty I supplies no p. IID trial interpretation motivates this PMF, but no sample-space pushforward proof or sampler is registered.

**specializationNote:** Instantiate the parent outcome carrier A by I→ℕ and mass by μ(n,p). All positive support lies in the finite weak-composition set, nonnegativity is built into NNReal and total mass one follows from expansion. Equality of distributions is mass equality; different n,p may represent the same law.

**reviewStatus:** Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-MultinomialDistribution-mass"></a>

### mass

`urn:csabs:op/MultinomialDistribution-mass`

**signature:** ℕ × Δ(I) × (I → ℕ) → ℝ≥0

**description:** Total mass including zero outside count constraint; finite support bounded by weak-composition enumeration.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-MultinomialDistribution-basis"></a>

### Multinomial count distribution defining basis

`urn:csabs:axiom/MultinomialDistribution-basis`

**statement:** For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**formalStatement:** For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**assumptions:** Exact unbounded n, finite labelled I and normalized closed-simplex p. 0^0=1. At n=0 the sole nonzero mass is 1 on the all-zero count; zero category weights are allowed. Empty I supplies no p. IID trial interpretation motivates this PMF, but no sample-space pushforward proof or sampler is registered.

**ruleRole:** defining-constraint

**source:** [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference; [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag

**sourceNote:** PMF definition extended to all natural vectors by zero outside C_I(n); closed-simplex boundary handled by natural powers. Normalization derived locally.

**provenanceKind:** adapted

**reviewStatus:** Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-MultinomialDistribution-model-satisfaction"></a>

### Concrete Multinomial count distribution model satisfies its selected basis

`urn:csabs:theorem/MultinomialDistribution-model-satisfaction`

**statement:** For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**formalStatement:** For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**assumptions:** Exactly the displayed concept assumptions; no target-law hypotheses.

**dependsOn:** [Multinomial count distribution defining basis](MultinomialDistribution.md#node-urn-csabs-axiom-MultinomialDistribution-basis); [Multinomial expansion over a commutative semiring](MultinomialCoefficient.md#node-urn-csabs-theorem-MultinomialCoefficient-expansion); [Closed finite probability simplex defining basis](ProbabilitySimplex.md#node-urn-csabs-axiom-ProbabilitySimplex-basis); [Labelled weak composition of a natural total defining basis](WeakComposition.md#node-urn-csabs-axiom-WeakComposition-basis)

**proofSketch:** Apply multinomial expansion in NNReal, substitute sum p=1, and replace each summand by mass using count-enumeration membership; outside enumeration the conditional is zero. No target normalization axiom is assumed.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference; [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.multinomialDistribution_basis and Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag

**sourceNote:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**provenanceKind:** derived

#### Mathematical formulation

For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C\_I(n); Σ\_{α∈C\_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} [Fintype I] [DecidableEq I]
    (n : ℕ) (p : Catalog.ProbabilitySimplexModel I), (∀ a : I → ℕ, Catalog.MultinomialDistributionModel n p a =
      if ∑ i, a i = n then (Catalog.MultinomialCoefficientModel a : NNReal) * ∏ i, p.val i ^ a i else 0) ∧
    (∀ a : I → ℕ, (∑ i, a i) ≠ n → Catalog.MultinomialDistributionModel n p a = 0) ∧
    (∑ a ∈ Finset.piAntidiag Finset.univ n, Catalog.MultinomialDistributionModel n p a) = 1
```

**Source:** [`Catalog.multinomialDistribution_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** mass family n,p ↦ function (I→ℕ)→NNReal. Count support is Finset.piAntidiag univ n; .val coersion yields parent real-valued finite masses. No injective parameter encoding is asserted.

**Limits:** Mass-function interpretation, without PMF packaging, iid sample-space construction, moments, marginals, aggregation, sampling or floating-point approximation.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/MultinomialDistribution-basis": "Defining mass formula, zero outside sum constraint; proved by unfolding.",
  "urn:csabs:axiom/ProbabilitySimplex-basis": "p.property supplies sum of coordinates one; nonnegativity structural.",
  "urn:csabs:axiom/WeakComposition-basis": "Membership in piAntidiag univ n is sum a=n; gives a finite support bound.",
  "urn:csabs:theorem/MultinomialCoefficient-expansion": "Instantiate R=NNReal and x=p.val; rewrite finite sum of p to one."
}
```

## Concept provenance

- [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference
- [Mathlib pinned multinomial coefficient and expansion](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Nat/Choose/Multinomial.lean); accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag

**sourceNote:** PMF definition extended to all natural vectors by zero outside C_I(n); closed-simplex boundary handled by natural powers. Normalization derived locally.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/MultinomialDistribution",
    "type": "Concept",
    "shortForm": "MultinomialDistribution",
    "fullName": "Multinomial count distribution",
    "definition": "The normalized finite-support mass function of category counts for a natural number of identically distributed independent categorical trials, specified by its exact closed-form mass.",
    "notation": "Mult(n,p); μ(α)=1_{Σα=n} M(α)∏ᵢpᵢ^αᵢ",
    "synonyms": [
      "Multinomial probability distribution",
      "Multinomial count law"
    ],
    "category": [
      "urn:csabs:category/probability"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Exact unbounded n, finite labelled I and normalized closed-simplex p. 0^0=1. At n=0 the sole nonzero mass is 1 on the all-zero count; zero category weights are allowed. Empty I supplies no p. IID trial interpretation motivates this PMF, but no sample-space pushforward proof or sampler is registered.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.",
    "hasOperation": [
      "urn:csabs:op/MultinomialDistribution-mass"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/MultinomialDistribution-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/MultinomialDistribution-model-satisfaction"
    ],
    "requiresConcept": [
      "urn:csabs:concept/ProbabilitySimplex",
      "urn:csabs:concept/WeakComposition",
      "urn:csabs:concept/MultinomialCoefficient"
    ],
    "relatedConcept": [
      "urn:csabs:concept/MultivariatePolynomial"
    ],
    "mathematicalFormulation": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512",
      "urn:csabs:source/multinomial-mathlib-pinned"
    ],
    "sourceLocator": "Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag",
    "sourceNote": "PMF definition extended to all natural vectors by zero outside C_I(n); closed-simplex boundary handled by natural powers. Normalization derived locally.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/FiniteDistribution"
    ],
    "specializationNote": "Instantiate the parent outcome carrier A by I→ℕ and mass by μ(n,p). All positive support lies in the finite weak-composition set, nonnegativity is built into NNReal and total mass one follows from expansion. Equality of distributions is mass equality; different n,p may represent the same law.",
    "leanFormulation": "noncomputable def MultinomialDistributionModel {I : Type u} [Fintype I]\n    (n : ℕ) (p : ProbabilitySimplexModel I) (a : I → ℕ) : ℝ≥0 :=\n  if ∑ i, a i = n then (MultinomialCoefficientModel a : ℝ≥0) * ∏ i, p.val i ^ a i else 0",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.MultinomialDistributionModel",
    "formulationScope": "model",
    "leanModelMapping": "mass family n,p ↦ function (I→ℕ)→NNReal. Count support is Finset.piAntidiag univ n; .val coersion yields parent real-valued finite masses. No injective parameter encoding is asserted.",
    "leanModelLimitations": "Mass-function interpretation, without PMF packaging, iid sample-space construction, moments, marginals, aggregation, sampling or floating-point approximation."
  },
  {
    "id": "urn:csabs:op/MultinomialDistribution-mass",
    "type": "Operation",
    "name": "mass",
    "signature": "ℕ × Δ(I) × (I → ℕ) → ℝ≥0",
    "description": "Total mass including zero outside count constraint; finite support bounded by weak-composition enumeration.",
    "concept": "urn:csabs:concept/MultinomialDistribution"
  },
  {
    "id": "urn:csabs:axiom/MultinomialDistribution-basis",
    "type": "Axiom",
    "name": "Multinomial count distribution defining basis",
    "statement": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "formalStatement": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "assumptions": "Exact unbounded n, finite labelled I and normalized closed-simplex p. 0^0=1. At n=0 the sole nonzero mass is 1 on the all-zero count; zero category weights are allowed. Empty I supplies no p. IID trial interpretation motivates this PMF, but no sample-space pushforward proof or sampler is registered.",
    "appliesTo": [
      "urn:csabs:concept/MultinomialDistribution"
    ],
    "ruleRole": "defining-constraint",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512",
      "urn:csabs:source/multinomial-mathlib-pinned"
    ],
    "sourceLocator": "Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag",
    "sourceNote": "PMF definition extended to all natural vectors by zero outside C_I(n); closed-simplex boundary handled by natural powers. Normalization derived locally.",
    "provenanceKind": "adapted",
    "reviewStatus": "Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem."
  },
  {
    "id": "urn:csabs:theorem/MultinomialDistribution-model-satisfaction",
    "type": "Theorem",
    "name": "Concrete Multinomial count distribution model satisfies its selected basis",
    "statement": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "formalStatement": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "assumptions": "Exactly the displayed concept assumptions; no target-law hypotheses.",
    "appliesTo": [
      "urn:csabs:concept/MultinomialDistribution"
    ],
    "dependsOn": [
      "urn:csabs:axiom/MultinomialDistribution-basis",
      "urn:csabs:theorem/MultinomialCoefficient-expansion",
      "urn:csabs:axiom/ProbabilitySimplex-basis",
      "urn:csabs:axiom/WeakComposition-basis"
    ],
    "proofSketch": "Apply multinomial expansion in NNReal, substitute sum p=1, and replace each summand by mass using count-enumeration membership; outside enumeration the conditional is zero. No target normalization axiom is assumed.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For finite I, n∈ℕ and p∈Δ(I), mass(n,p,α)=M(α)∏ᵢpᵢ^αᵢ when Σᵢαᵢ=n, and 0 otherwise. Values are nonnegative reals; support is contained in finite C_I(n); Σ_{α∈C_I(n)}mass(n,p,α)=1. Distribution equality is pointwise mass equality, not equality of parameter pairs.",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512",
      "urn:csabs:source/multinomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Catalog.multinomialDistribution_basis and Lecture 7: count definition, PMF and multinomial expansion; Multinomial.lean: sum_pow_eq_sum_piAntidiag",
    "sourceNote": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} [Fintype I] [DecidableEq I]\n    (n : ℕ) (p : Catalog.ProbabilitySimplexModel I), (∀ a : I → ℕ, Catalog.MultinomialDistributionModel n p a =\n      if ∑ i, a i = n then (Catalog.MultinomialCoefficientModel a : NNReal) * ∏ i, p.val i ^ a i else 0) ∧\n    (∀ a : I → ℕ, (∑ i, a i) ≠ n → Catalog.MultinomialDistributionModel n p a = 0) ∧\n    (∑ a ∈ Finset.piAntidiag Finset.univ n, Catalog.MultinomialDistributionModel n p a) = 1",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multinomialDistribution_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "mass family n,p ↦ function (I→ℕ)→NNReal. Count support is Finset.piAntidiag univ n; .val coersion yields parent real-valued finite masses. No injective parameter encoding is asserted.",
    "leanModelLimitations": "Mass-function interpretation, without PMF packaging, iid sample-space construction, moments, marginals, aggregation, sampling or floating-point approximation.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/MultinomialDistribution-basis\": \"Defining mass formula, zero outside sum constraint; proved by unfolding.\", \"urn:csabs:axiom/ProbabilitySimplex-basis\": \"p.property supplies sum of coordinates one; nonnegativity structural.\", \"urn:csabs:axiom/WeakComposition-basis\": \"Membership in piAntidiag univ n is sum a=n; gives a finite support bound.\", \"urn:csabs:theorem/MultinomialCoefficient-expansion\": \"Instantiate R=NNReal and x=p.val; rewrite finite sum of p to one.\"}"
  }
]
```
<!-- graph-record:end -->
