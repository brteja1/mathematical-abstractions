# Formal multivariate polynomial over a commutative ring

A finitely supported coefficient map on finitely supported natural multi-indices, with finite convolution multiplication; formal identity means coefficient equality.

**Notation:** R[Xᵢ | i∈I]; p=Σ_α c_αX^α

**Stable ID:** `urn:csabs:concept/MultivariatePolynomial`

**Categories:** Algebra

**Kind:** Mathematical structure

**Prerequisites:** [Unital ring (convention stated)](Ring.md), [Multiset](Multiset.md)

**Specializes:** [Unital ring (convention stated)](Ring.md)

**Related concepts:** [Formal univariate polynomial over a commutative ring](Polynomial.md), [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md)

**Synonyms:** Multivariable formal polynomial; Polynomial ring in a variable family; Multinomial (polynomial usage)

## Backlinks

- [Multinomial coefficient of a labelled count vector](MultinomialCoefficient.md) — `relatedConcept`
- [Multinomial count distribution](MultinomialDistribution.md) — `relatedConcept`
- [Multiset](Multiset.md) — `relatedConcept`
- [Formal univariate polynomial over a commutative ring](Polynomial.md) — `specializationOf`

## Mathematical formulation

For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ\_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ\_{α∈supp p}coeff(p,α)∏\_{i∈supp α}xᵢ^αᵢ.

**Lean formulation** (in its source module context):

```lean
abbrev MultivariatePolynomialModel (I : Type u) (R : Type v) [CommRing R] :=
  MvPolynomial I R
```

**Source:** [`Catalog.MultivariatePolynomialModel`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** model

**Interpretation:** I,R ↦ MvPolynomial I R under CommRing R; multi-index coefficient equality, standard C/X/add/neg/mul/eval.

**Limits:** Selected coefficient/evaluation interface only; no roots, division, Gröbner basis, degree API, machine numerics or extensional function equality.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.

**basisKind:** extensional-structural-definition

**basisScope:** Exact commutative unital ring, zero ring allowed. I may be infinite or empty but each polynomial has finitely many finite-support monomials. Formal equality is distinct from equality as functions. All displayed operations total; 0^0=1.

**specializationNote:** Instantiate parent carrier by R[X_I], zero by zero polynomial, one by C(1), addition/negation coefficientwise and multiplication by convolution. Commutative R gives a commutative unital polynomial ring; zero ring allowed. Parent claims are not inherited through this edge.

**reviewStatus:** Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-MultivariatePolynomial-coefficient"></a>

### coefficient

`urn:csabs:op/MultivariatePolynomial-coefficient`

**signature:** R[X_I] × ℕ^(I) → R

**description:** Total lookup, absent coefficient zero.

<a id="node-urn-csabs-op-MultivariatePolynomial-zero"></a>

### zero

`urn:csabs:op/MultivariatePolynomial-zero`

**signature:** 1 → R[X_I]

**description:** Zero coefficient function.

<a id="node-urn-csabs-op-MultivariatePolynomial-constant"></a>

### constant

`urn:csabs:op/MultivariatePolynomial-constant`

**signature:** R → R[X_I]

**description:** Coefficient r only at zero multi-index.

<a id="node-urn-csabs-op-MultivariatePolynomial-variable"></a>

### variable

`urn:csabs:op/MultivariatePolynomial-variable`

**signature:** I → R[X_I]

**description:** X_i at single(i,1), valid over zero ring too.

<a id="node-urn-csabs-op-MultivariatePolynomial-add"></a>

### add

`urn:csabs:op/MultivariatePolynomial-add`

**signature:** R[X_I]² → R[X_I]

**description:** Pointwise coefficient sum.

<a id="node-urn-csabs-op-MultivariatePolynomial-negate"></a>

### negate

`urn:csabs:op/MultivariatePolynomial-negate`

**signature:** R[X_I] → R[X_I]

**description:** Pointwise coefficient additive inverse.

<a id="node-urn-csabs-op-MultivariatePolynomial-multiply"></a>

### multiply

`urn:csabs:op/MultivariatePolynomial-multiply`

**signature:** R[X_I]² → R[X_I]

**description:** Finite convolution over multi-index antidiagonal.

<a id="node-urn-csabs-op-MultivariatePolynomial-evaluate"></a>

### evaluate

`urn:csabs:op/MultivariatePolynomial-evaluate`

**signature:** R[X_I] × (I → R) → R

**description:** Finite monomial sum with exact powers and arithmetic.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-MultivariatePolynomial-basis"></a>

### Formal multivariate polynomial over a commutative ring defining basis

`urn:csabs:axiom/MultivariatePolynomial-basis`

**statement:** For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.

**formalStatement:** For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.

**assumptions:** Exact commutative unital ring, zero ring allowed. I may be infinite or empty but each polynomial has finitely many finite-support monomials. Formal equality is distinct from equality as functions. All displayed operations total; 0^0=1.

**ruleRole:** defining-constraint

**source:** [Mathlib pinned multivariate polynomial coefficient and evaluation presentation](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/MvPolynomial/Basic.lean); citation: Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, Algebra/MvPolynomial/Basic.lean and Algebra/MvPolynomial/Eval.lean; accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq

**sourceNote:** Specialized from the library semiring carrier to exact commutative rings, exposing additive inverses.

**provenanceKind:** adapted

**reviewStatus:** Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-MultivariatePolynomial-model-satisfaction"></a>

### Concrete Formal multivariate polynomial over a commutative ring model satisfies its selected basis

`urn:csabs:theorem/MultivariatePolynomial-model-satisfaction`

**statement:** For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.

**formalStatement:** For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.

**assumptions:** Exactly the displayed concept assumptions; no target-law hypotheses.

**dependsOn:** [Formal multivariate polynomial over a commutative ring defining basis](MultivariatePolynomial.md#node-urn-csabs-axiom-MultivariatePolynomial-basis)

**proofSketch:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned multivariate polynomial coefficient and evaluation presentation](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/MvPolynomial/Basic.lean); citation: Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, Algebra/MvPolynomial/Basic.lean and Algebra/MvPolynomial/Eval.lean; accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.multivariatePolynomial_basis and Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq

**sourceNote:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**provenanceKind:** derived

#### Mathematical formulation

For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ\_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ\_{α∈supp p}coeff(p,α)∏\_{i∈supp α}xᵢ^αᵢ.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} {R : Type v} [DecidableEq I] [CommRing R], (∀ p q : MvPolynomial I R, p = q ↔ ∀ a, p.coeff a = q.coeff a) ∧
    (∀ a, (0 : MvPolynomial I R).coeff a = 0) ∧
    (∀ (r : R) a, (MvPolynomial.C r : MvPolynomial I R).coeff a = if 0 = a then r else 0) ∧
    (∀ (i : I) a, (MvPolynomial.X i : MvPolynomial I R).coeff a =
      if Finsupp.single i 1 = a then 1 else 0) ∧
    (∀ (p q : MvPolynomial I R) a, (p + q).coeff a = p.coeff a + q.coeff a) ∧
    (∀ (p : MvPolynomial I R) a, (-p).coeff a = -p.coeff a) ∧
    (∀ (p q : MvPolynomial I R) a, (p * q).coeff a =
      ∑ b ∈ Finset.antidiagonal a, p.coeff b.1 * q.coeff b.2) ∧
    (∀ (p : MvPolynomial I R) (x : I → R), MvPolynomial.eval x p =
      ∑ a ∈ p.support, p.coeff a * ∏ i ∈ a.support, x i ^ a i)
```

**Source:** [`Catalog.multivariatePolynomial_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** I,R ↦ MvPolynomial I R under CommRing R; multi-index coefficient equality, standard C/X/add/neg/mul/eval.

**Limits:** Selected coefficient/evaluation interface only; no roots, division, Gröbner basis, degree API, machine numerics or extensional function equality.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/MultivariatePolynomial-basis": "Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field."
}
```

<a id="node-urn-csabs-theorem-MultivariatePolynomial-evaluation-homomorphism"></a>

### Evaluation preserves addition and multiplication

`urn:csabs:theorem/MultivariatePolynomial-evaluation-homomorphism`

**statement:** eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**formalStatement:** eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**assumptions:** Exact commutative unital ring R; arbitrary I, polynomial p,q and valuation x.

**dependsOn:** [Formal multivariate polynomial over a commutative ring defining basis](MultivariatePolynomial.md#node-urn-csabs-axiom-MultivariatePolynomial-basis)

**proofSketch:** Evaluation is a ring homomorphism; apply map_add and map_mul.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned multivariate polynomial coefficient and evaluation presentation](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/MvPolynomial/Basic.lean); citation: Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, Algebra/MvPolynomial/Basic.lean and Algebra/MvPolynomial/Eval.lean; accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Eval.lean: eval ring homomorphism; Catalog.multivariatePolynomial_eval_hom

**sourceNote:** Evaluation is a ring homomorphism; apply map_add and map_mul.

**provenanceKind:** derived

#### Mathematical formulation

eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} {R : Type v} [CommRing R] (p q : MvPolynomial I R) (x : I → R), MvPolynomial.eval x (p + q) = MvPolynomial.eval x p + MvPolynomial.eval x q ∧ MvPolynomial.eval x (p * q) = MvPolynomial.eval x p * MvPolynomial.eval x q
```

**Source:** [`Catalog.multivariatePolynomial_eval_hom`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** Standard Mathlib eval; exact equality.

**Limits:** No equality-of-functions criterion for formal polynomial identity.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/MultivariatePolynomial-basis": "Finite coefficient operations and evaluation specified by the basis."
}
```

## Concept provenance

- [Mathlib pinned multivariate polynomial coefficient and evaluation presentation](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/MvPolynomial/Basic.lean); citation: Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, Algebra/MvPolynomial/Basic.lean and Algebra/MvPolynomial/Eval.lean; accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference

**sourceLocator:** Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq

**sourceNote:** Specialized from the library semiring carrier to exact commutative rings, exposing additive inverses.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/MultivariatePolynomial",
    "type": "Concept",
    "shortForm": "MultivariatePolynomial",
    "fullName": "Formal multivariate polynomial over a commutative ring",
    "definition": "A finitely supported coefficient map on finitely supported natural multi-indices, with finite convolution multiplication; formal identity means coefficient equality.",
    "notation": "R[Xᵢ | i∈I]; p=Σ_α c_αX^α",
    "synonyms": [
      "Multivariable formal polynomial",
      "Polynomial ring in a variable family",
      "Multinomial (polynomial usage)"
    ],
    "category": [
      "urn:csabs:category/algebra"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Exact commutative unital ring, zero ring allowed. I may be infinite or empty but each polynomial has finitely many finite-support monomials. Formal equality is distinct from equality as functions. All displayed operations total; 0^0=1.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.",
    "hasOperation": [
      "urn:csabs:op/MultivariatePolynomial-coefficient",
      "urn:csabs:op/MultivariatePolynomial-zero",
      "urn:csabs:op/MultivariatePolynomial-constant",
      "urn:csabs:op/MultivariatePolynomial-variable",
      "urn:csabs:op/MultivariatePolynomial-add",
      "urn:csabs:op/MultivariatePolynomial-negate",
      "urn:csabs:op/MultivariatePolynomial-multiply",
      "urn:csabs:op/MultivariatePolynomial-evaluate"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/MultivariatePolynomial-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/MultivariatePolynomial-model-satisfaction",
      "urn:csabs:theorem/MultivariatePolynomial-evaluation-homomorphism"
    ],
    "requiresConcept": [
      "urn:csabs:concept/Ring",
      "urn:csabs:concept/Multiset"
    ],
    "relatedConcept": [
      "urn:csabs:concept/Polynomial",
      "urn:csabs:concept/MultinomialCoefficient"
    ],
    "mathematicalFormulation": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "source": [
      "urn:csabs:source/multivariate-polynomial-mathlib-pinned"
    ],
    "sourceLocator": "Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq",
    "sourceNote": "Specialized from the library semiring carrier to exact commutative rings, exposing additive inverses.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/Ring"
    ],
    "specializationNote": "Instantiate parent carrier by R[X_I], zero by zero polynomial, one by C(1), addition/negation coefficientwise and multiplication by convolution. Commutative R gives a commutative unital polynomial ring; zero ring allowed. Parent claims are not inherited through this edge.",
    "leanFormulation": "abbrev MultivariatePolynomialModel (I : Type u) (R : Type v) [CommRing R] :=\n  MvPolynomial I R",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.MultivariatePolynomialModel",
    "formulationScope": "model",
    "leanModelMapping": "I,R ↦ MvPolynomial I R under CommRing R; multi-index coefficient equality, standard C/X/add/neg/mul/eval.",
    "leanModelLimitations": "Selected coefficient/evaluation interface only; no roots, division, Gröbner basis, degree API, machine numerics or extensional function equality."
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-coefficient",
    "type": "Operation",
    "name": "coefficient",
    "signature": "R[X_I] × ℕ^(I) → R",
    "description": "Total lookup, absent coefficient zero.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-zero",
    "type": "Operation",
    "name": "zero",
    "signature": "1 → R[X_I]",
    "description": "Zero coefficient function.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-constant",
    "type": "Operation",
    "name": "constant",
    "signature": "R → R[X_I]",
    "description": "Coefficient r only at zero multi-index.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-variable",
    "type": "Operation",
    "name": "variable",
    "signature": "I → R[X_I]",
    "description": "X_i at single(i,1), valid over zero ring too.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-add",
    "type": "Operation",
    "name": "add",
    "signature": "R[X_I]² → R[X_I]",
    "description": "Pointwise coefficient sum.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-negate",
    "type": "Operation",
    "name": "negate",
    "signature": "R[X_I] → R[X_I]",
    "description": "Pointwise coefficient additive inverse.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-multiply",
    "type": "Operation",
    "name": "multiply",
    "signature": "R[X_I]² → R[X_I]",
    "description": "Finite convolution over multi-index antidiagonal.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:op/MultivariatePolynomial-evaluate",
    "type": "Operation",
    "name": "evaluate",
    "signature": "R[X_I] × (I → R) → R",
    "description": "Finite monomial sum with exact powers and arithmetic.",
    "concept": "urn:csabs:concept/MultivariatePolynomial"
  },
  {
    "id": "urn:csabs:axiom/MultivariatePolynomial-basis",
    "type": "Axiom",
    "name": "Formal multivariate polynomial over a commutative ring defining basis",
    "statement": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "formalStatement": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "assumptions": "Exact commutative unital ring, zero ring allowed. I may be infinite or empty but each polynomial has finitely many finite-support monomials. Formal equality is distinct from equality as functions. All displayed operations total; 0^0=1.",
    "appliesTo": [
      "urn:csabs:concept/MultivariatePolynomial"
    ],
    "ruleRole": "defining-constraint",
    "source": [
      "urn:csabs:source/multivariate-polynomial-mathlib-pinned"
    ],
    "sourceLocator": "Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq",
    "sourceNote": "Specialized from the library semiring carrier to exact commutative rings, exposing additive inverses.",
    "provenanceKind": "adapted",
    "reviewStatus": "Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem."
  },
  {
    "id": "urn:csabs:theorem/MultivariatePolynomial-model-satisfaction",
    "type": "Theorem",
    "name": "Concrete Formal multivariate polynomial over a commutative ring model satisfies its selected basis",
    "statement": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "formalStatement": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "assumptions": "Exactly the displayed concept assumptions; no target-law hypotheses.",
    "appliesTo": [
      "urn:csabs:concept/MultivariatePolynomial"
    ],
    "dependsOn": [
      "urn:csabs:axiom/MultivariatePolynomial-basis"
    ],
    "proofSketch": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For a commutative unital ring R and arbitrary I, the carrier is (I→₀ℕ)→₀R. p=q iff ∀α,coeff(p,α)=coeff(q,α). coeff(0,α)=0; coeff(C(r),α)=r if α=0 else 0; coeff(Xᵢ,α)=1 if α=single(i,1) else 0. Coefficients of sum and negation are pointwise; coeff(pq,α)=Σ_{β+γ=α}coeff(p,β)coeff(q,γ). eval(p,x)=Σ_{α∈supp p}coeff(p,α)∏_{i∈supp α}xᵢ^αᵢ.",
    "source": [
      "urn:csabs:source/multivariate-polynomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Catalog.multivariatePolynomial_basis and Basic.lean: MvPolynomial, ext, coeff_C, coeff_X, coeff_mul; Eval.lean: eval, eval_eq",
    "sourceNote": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} {R : Type v} [DecidableEq I] [CommRing R], (∀ p q : MvPolynomial I R, p = q ↔ ∀ a, p.coeff a = q.coeff a) ∧\n    (∀ a, (0 : MvPolynomial I R).coeff a = 0) ∧\n    (∀ (r : R) a, (MvPolynomial.C r : MvPolynomial I R).coeff a = if 0 = a then r else 0) ∧\n    (∀ (i : I) a, (MvPolynomial.X i : MvPolynomial I R).coeff a =\n      if Finsupp.single i 1 = a then 1 else 0) ∧\n    (∀ (p q : MvPolynomial I R) a, (p + q).coeff a = p.coeff a + q.coeff a) ∧\n    (∀ (p : MvPolynomial I R) a, (-p).coeff a = -p.coeff a) ∧\n    (∀ (p q : MvPolynomial I R) a, (p * q).coeff a =\n      ∑ b ∈ Finset.antidiagonal a, p.coeff b.1 * q.coeff b.2) ∧\n    (∀ (p : MvPolynomial I R) (x : I → R), MvPolynomial.eval x p =\n      ∑ a ∈ p.support, p.coeff a * ∏ i ∈ a.support, x i ^ a i)",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multivariatePolynomial_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "I,R ↦ MvPolynomial I R under CommRing R; multi-index coefficient equality, standard C/X/add/neg/mul/eval.",
    "leanModelLimitations": "Selected coefficient/evaluation interface only; no roots, division, Gröbner basis, degree API, machine numerics or extensional function equality.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/MultivariatePolynomial-basis\": \"Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field.\"}"
  },
  {
    "id": "urn:csabs:theorem/MultivariatePolynomial-evaluation-homomorphism",
    "type": "Theorem",
    "name": "Evaluation preserves addition and multiplication",
    "statement": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "formalStatement": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "assumptions": "Exact commutative unital ring R; arbitrary I, polynomial p,q and valuation x.",
    "appliesTo": [
      "urn:csabs:concept/MultivariatePolynomial"
    ],
    "dependsOn": [
      "urn:csabs:axiom/MultivariatePolynomial-basis"
    ],
    "proofSketch": "Evaluation is a ring homomorphism; apply map_add and map_mul.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "source": [
      "urn:csabs:source/multivariate-polynomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Eval.lean: eval ring homomorphism; Catalog.multivariatePolynomial_eval_hom",
    "sourceNote": "Evaluation is a ring homomorphism; apply map_add and map_mul.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} {R : Type v} [CommRing R] (p q : MvPolynomial I R) (x : I → R), MvPolynomial.eval x (p + q) = MvPolynomial.eval x p + MvPolynomial.eval x q ∧ MvPolynomial.eval x (p * q) = MvPolynomial.eval x p * MvPolynomial.eval x q",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multivariatePolynomial_eval_hom",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Standard Mathlib eval; exact equality.",
    "leanModelLimitations": "No equality-of-functions criterion for formal polynomial identity.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/MultivariatePolynomial-basis\": \"Finite coefficient operations and evaluation specified by the basis.\"}"
  }
]
```
<!-- graph-record:end -->
