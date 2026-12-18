# Formal univariate polynomial over a commutative ring

A formal polynomial is a finite-support sequence of coefficients in an exact commutative unital ring, with convolution multiplication. Polynomial identity is coefficient equality, not equality of evaluation functions.

**Notation:** R[X]; p=Σₙ aₙXⁿ

**Stable ID:** `urn:csabs:concept/Polynomial`

**Categories:** Algebra

**Kind:** Mathematical structure

**Prerequisites:** [Unital ring (convention stated)](Ring.md)

**Specializes:** [Unital ring (convention stated)](Ring.md), [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md)

**Synonyms:** Univariate formal polynomial; Polynomial ring in one indeterminate

## Backlinks

- [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md) — `relatedConcept`

## Mathematical formulation

Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ\_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ\_n coeff(p,n)xⁿ, a finite-support sum.

**Lean formulation** (in its source module context):

```lean
abbrev PolynomialModel (R : Type u) [CommRing R] := Polynomial R
```

**Source:** [`Catalog.PolynomialModel`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** R ↦ Polynomial R under CommRing R; coefficients indexed by ℕ, equality is Lean equality, arithmetic and evaluation are Mathlib operations.

**Limits:** Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.

**basisKind:** extensional-structural-definition

**basisScope:** Natural exponents, finite support, exact total arithmetic. Zero ring permitted; empty coefficient support gives zero. No division, multivariate variables, rounding, degree API or injectivity of evaluation is claimed.

**specializationNote:** Use R[X] as the parent carrier, polynomial addition/convolution multiplication, 0 and C(1); additive inverses coefficientwise. R is commutative; the resulting commutative unital ring satisfies the parent unital-ring convention, including the zero ring. No axioms are transferred by this link. As a MultivariatePolynomial instance, take variable index I to be a singleton and identify its finite-support natural exponent maps with ℕ. Coefficients, C, X, convolution and evaluation then agree with the one-variable presentation; this is an instantiation, not automatic axiom inheritance.

**reviewStatus:** Sourced profile reviewed; concrete model-satisfaction witness registered separately.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-Polynomial-coeff"></a>

### coeff

`urn:csabs:op/Polynomial-coeff`

**signature:** R[X] × ℕ → R

**description:** Total coefficient lookup; absent coefficients are zero.

<a id="node-urn-csabs-op-Polynomial-zero"></a>

### zero

`urn:csabs:op/Polynomial-zero`

**signature:** 1 → R[X]

**description:** All coefficients zero, including over the zero ring.

<a id="node-urn-csabs-op-Polynomial-constant"></a>

### constant

`urn:csabs:op/Polynomial-constant`

**signature:** R → R[X]

**description:** C embeds a coefficient at exponent zero.

<a id="node-urn-csabs-op-Polynomial-indeterminate"></a>

### indeterminate

`urn:csabs:op/Polynomial-indeterminate`

**signature:** 1 → R[X]

**description:** X has coefficient one at exponent one, zero elsewhere.

<a id="node-urn-csabs-op-Polynomial-add"></a>

### add

`urn:csabs:op/Polynomial-add`

**signature:** R[X] × R[X] → R[X]

**description:** Exact coefficientwise addition.

<a id="node-urn-csabs-op-Polynomial-negate"></a>

### negate

`urn:csabs:op/Polynomial-negate`

**signature:** R[X] → R[X]

**description:** Exact additive inverse.

<a id="node-urn-csabs-op-Polynomial-multiply"></a>

### multiply

`urn:csabs:op/Polynomial-multiply`

**signature:** R[X] × R[X] → R[X]

**description:** Finite convolution over natural-index pairs summing to n.

<a id="node-urn-csabs-op-Polynomial-evaluate"></a>

### evaluate

`urn:csabs:op/Polynomial-evaluate`

**signature:** R[X] × R → R

**description:** Finite sum of coefficients times powers; total and exact.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-Polynomial-basis"></a>

### Finite-support coefficient presentation

`urn:csabs:axiom/Polynomial-basis`

**statement:** Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.

**formalStatement:** Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.

**assumptions:** R is a commutative unital ring; all carriers/operations as specified.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Mathlib formal univariate polynomial implementation (pinned sources)](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Polynomial); citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; Basic.lean (Polynomial, ext_iff, coeff_zero/C/X/neg), Coeff.lean (coeff_add, coeff_mul), Eval/Defs.lean (eval, eval_eq_sum, eval_add, eval_mul); Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Algebra/Polynomial/Basic.lean; accessedOn: 2026-12-02; sourceRole: consulted-mathematical-definition-and-proof-source

**sourceLocator:** Basic.lean: Polynomial, coeff_zero/C/X/neg, ext_iff; Coeff.lean: coeff_add, coeff_mul; Eval/Defs.lean: eval_eq_sum

**sourceNote:** Finite-support presentation specialized from semirings to commutative unital rings.

**provenanceKind:** adapted

**ruleRole:** defining-constraint

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-Polynomial-model-satisfaction"></a>

### Finite-support model satisfies coefficient basis

`urn:csabs:theorem/Polynomial-model-satisfaction`

**statement:** The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.

**formalStatement:** The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Mathlib formal univariate polynomial implementation (pinned sources)](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Polynomial); citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; Basic.lean (Polynomial, ext_iff, coeff_zero/C/X/neg), Coeff.lean (coeff_add, coeff_mul), Eval/Defs.lean (eval, eval_eq_sum, eval_add, eval_mul); Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Algebra/Polynomial/Basic.lean; accessedOn: 2026-12-02; sourceRole: consulted-mathematical-definition-and-proof-source; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.polynomial_basis and cited coefficient declarations

**sourceNote:** Concrete model satisfies the selected coefficient equations; finite support is built into Polynomial R.

**provenanceKind:** derived

**dependsOn:** [Finite-support coefficient presentation](Polynomial.md#node-urn-csabs-axiom-Polynomial-basis)

#### Mathematical formulation

The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.

**Lean formulation** (in its source module context):

```lean
∀ {R : Type u} [CommRing R], (∀ p q : Polynomial R, p = q ↔ ∀ n, p.coeff n = q.coeff n) ∧
    (∀ n, (0 : Polynomial R).coeff n = 0) ∧
    (∀ (a : R) n, (Polynomial.C a).coeff n = if n = 0 then a else 0) ∧
    (∀ n, (Polynomial.X : Polynomial R).coeff n = if 1 = n then 1 else 0) ∧
    (∀ (p q : Polynomial R) n, (p + q).coeff n = p.coeff n + q.coeff n) ∧
    (∀ (p : Polynomial R) n, (-p).coeff n = -p.coeff n) ∧
    (∀ (p q : Polynomial R) n, (p * q).coeff n =
      ∑ ij ∈ Finset.antidiagonal n, p.coeff ij.1 * q.coeff ij.2) ∧
    (∀ (p : Polynomial R) x, p.eval x = p.sum fun n a => a * x ^ n)
```

**Source:** [`Catalog.polynomial_basis`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** All equations in Polynomial-basis are proved obligations of the finite-support Mathlib carrier, not assumed law fields.

**Limits:** Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/Polynomial-basis": "Obligation discharged by Polynomial.ext_iff, coeff_zero/C/X/add/neg/mul and eval_eq_sum, as a single conjunction; carrier finite support is structural."
}
```

<a id="node-urn-csabs-theorem-Polynomial-evaluation-homomorphism"></a>

### Evaluation preserves addition and multiplication

`urn:csabs:theorem/Polynomial-evaluation-homomorphism`

**statement:** eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**formalStatement:** eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [Mathlib formal univariate polynomial implementation (pinned sources)](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Polynomial); citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; Basic.lean (Polynomial, ext_iff, coeff_zero/C/X/neg), Coeff.lean (coeff_add, coeff_mul), Eval/Defs.lean (eval, eval_eq_sum, eval_add, eval_mul); Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Algebra/Polynomial/Basic.lean; accessedOn: 2026-12-02; sourceRole: consulted-mathematical-definition-and-proof-source

**sourceLocator:** Eval/Defs.lean: eval_add, eval_mul

**sourceNote:** Specializes actual library theorems to commutative unital rings.

**provenanceKind:** derived

**dependsOn:** [Finite-support coefficient presentation](Polynomial.md#node-urn-csabs-axiom-Polynomial-basis)

#### Mathematical formulation

eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).

**Lean formulation** (in its source module context):

```lean
∀ {R : Type u} [CommRing R] (p q : Polynomial R) (x : R), (p + q).eval x = p.eval x + q.eval x ∧
    (p * q).eval x = p.eval x * q.eval x
```

**Source:** [`Catalog.polynomial_eval_hom`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** Evaluation is Polynomial.eval; CommRing R supplies the hypotheses for the library evaluation homomorphism.

**Limits:** Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/Polynomial-basis": "Finite sum evaluation and coefficient operations fixed by the basis; implemented by Polynomial.eval_add and Polynomial.eval_mul."
}
```

## Concept provenance

- [Mathlib formal univariate polynomial implementation (pinned sources)](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/Polynomial); citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; Basic.lean (Polynomial, ext_iff, coeff_zero/C/X/neg), Coeff.lean (coeff_add, coeff_mul), Eval/Defs.lean (eval, eval_eq_sum, eval_add, eval_mul); Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Algebra/Polynomial/Basic.lean; accessedOn: 2026-12-02; sourceRole: consulted-mathematical-definition-and-proof-source

**sourceLocator:** Basic.lean: Polynomial, coeff_zero/C/X/neg, ext_iff; Coeff.lean: coeff_add, coeff_mul; Eval/Defs.lean: eval_eq_sum

**sourceNote:** Finite-support presentation specialized from semirings to commutative unital rings.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/Polynomial",
    "type": "Concept",
    "shortForm": "Polynomial",
    "fullName": "Formal univariate polynomial over a commutative ring",
    "definition": "A formal polynomial is a finite-support sequence of coefficients in an exact commutative unital ring, with convolution multiplication. Polynomial identity is coefficient equality, not equality of evaluation functions.",
    "notation": "R[X]; p=Σₙ aₙXⁿ",
    "synonyms": [
      "Univariate formal polynomial",
      "Polynomial ring in one indeterminate"
    ],
    "category": [
      "urn:csabs:category/algebra"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Natural exponents, finite support, exact total arithmetic. Zero ring permitted; empty coefficient support gives zero. No division, multivariate variables, rounding, degree API or injectivity of evaluation is claimed.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced profile reviewed; concrete model-satisfaction witness registered separately.",
    "hasOperation": [
      "urn:csabs:op/Polynomial-coeff",
      "urn:csabs:op/Polynomial-zero",
      "urn:csabs:op/Polynomial-constant",
      "urn:csabs:op/Polynomial-indeterminate",
      "urn:csabs:op/Polynomial-add",
      "urn:csabs:op/Polynomial-negate",
      "urn:csabs:op/Polynomial-multiply",
      "urn:csabs:op/Polynomial-evaluate"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/Polynomial-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/Polynomial-model-satisfaction",
      "urn:csabs:theorem/Polynomial-evaluation-homomorphism"
    ],
    "mathematicalFormulation": "Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.",
    "source": [
      "urn:csabs:source/polynomial-mathlib-pinned"
    ],
    "sourceLocator": "Basic.lean: Polynomial, coeff_zero/C/X/neg, ext_iff; Coeff.lean: coeff_add, coeff_mul; Eval/Defs.lean: eval_eq_sum",
    "sourceNote": "Finite-support presentation specialized from semirings to commutative unital rings.",
    "provenanceKind": "adapted",
    "requiresConcept": [
      "urn:csabs:concept/Ring"
    ],
    "specializationOf": [
      "urn:csabs:concept/Ring",
      "urn:csabs:concept/MultivariatePolynomial"
    ],
    "specializationNote": "Use R[X] as the parent carrier, polynomial addition/convolution multiplication, 0 and C(1); additive inverses coefficientwise. R is commutative; the resulting commutative unital ring satisfies the parent unital-ring convention, including the zero ring. No axioms are transferred by this link. As a MultivariatePolynomial instance, take variable index I to be a singleton and identify its finite-support natural exponent maps with ℕ. Coefficients, C, X, convolution and evaluation then agree with the one-variable presentation; this is an instantiation, not automatic axiom inheritance.",
    "leanFormulation": "abbrev PolynomialModel (R : Type u) [CommRing R] := Polynomial R",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.PolynomialModel",
    "formulationScope": "model",
    "leanModelMapping": "R ↦ Polynomial R under CommRing R; coefficients indexed by ℕ, equality is Lean equality, arithmetic and evaluation are Mathlib operations.",
    "leanModelLimitations": "Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims."
  },
  {
    "id": "urn:csabs:op/Polynomial-coeff",
    "type": "Operation",
    "name": "coeff",
    "signature": "R[X] × ℕ → R",
    "description": "Total coefficient lookup; absent coefficients are zero.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-zero",
    "type": "Operation",
    "name": "zero",
    "signature": "1 → R[X]",
    "description": "All coefficients zero, including over the zero ring.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-constant",
    "type": "Operation",
    "name": "constant",
    "signature": "R → R[X]",
    "description": "C embeds a coefficient at exponent zero.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-indeterminate",
    "type": "Operation",
    "name": "indeterminate",
    "signature": "1 → R[X]",
    "description": "X has coefficient one at exponent one, zero elsewhere.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-add",
    "type": "Operation",
    "name": "add",
    "signature": "R[X] × R[X] → R[X]",
    "description": "Exact coefficientwise addition.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-negate",
    "type": "Operation",
    "name": "negate",
    "signature": "R[X] → R[X]",
    "description": "Exact additive inverse.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-multiply",
    "type": "Operation",
    "name": "multiply",
    "signature": "R[X] × R[X] → R[X]",
    "description": "Finite convolution over natural-index pairs summing to n.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:op/Polynomial-evaluate",
    "type": "Operation",
    "name": "evaluate",
    "signature": "R[X] × R → R",
    "description": "Finite sum of coefficients times powers; total and exact.",
    "concept": "urn:csabs:concept/Polynomial"
  },
  {
    "id": "urn:csabs:axiom/Polynomial-basis",
    "type": "Axiom",
    "name": "Finite-support coefficient presentation",
    "statement": "Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.",
    "formalStatement": "Carrier R[X] consists of finitely supported coefficient maps ℕ→R for a commutative unital ring R. p=q iff ∀n, coeff(p,n)=coeff(q,n). coeff(0,n)=0; coeff(C(a),n)=a if n=0, else 0; coeff(X,n)=1 if n=1, else 0. coeff(p+q,n)=coeff(p,n)+coeff(q,n); coeff(−p,n)=−coeff(p,n); coeff(pq,n)=Σ_{i+j=n}coeff(p,i)coeff(q,j). eval(p,x)=Σ_n coeff(p,n)xⁿ, a finite-support sum.",
    "assumptions": "R is a commutative unital ring; all carriers/operations as specified.",
    "appliesTo": [
      "urn:csabs:concept/Polynomial"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/polynomial-mathlib-pinned"
    ],
    "sourceLocator": "Basic.lean: Polynomial, coeff_zero/C/X/neg, ext_iff; Coeff.lean: coeff_add, coeff_mul; Eval/Defs.lean: eval_eq_sum",
    "sourceNote": "Finite-support presentation specialized from semirings to commutative unital rings.",
    "provenanceKind": "adapted",
    "ruleRole": "defining-constraint"
  },
  {
    "id": "urn:csabs:theorem/Polynomial-model-satisfaction",
    "type": "Theorem",
    "name": "Finite-support model satisfies coefficient basis",
    "statement": "The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.",
    "formalStatement": "The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/Polynomial"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/polynomial-mathlib-pinned",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "Catalog.polynomial_basis and cited coefficient declarations",
    "sourceNote": "Concrete model satisfies the selected coefficient equations; finite support is built into Polynomial R.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/Polynomial-basis"
    ],
    "mathematicalFormulation": "The Mathlib Polynomial R model satisfies coefficient extensionality, zero/C/X/addition/negation/convolution equations and finite evaluation for every commutative ring R.",
    "leanFormulation": "∀ {R : Type u} [CommRing R], (∀ p q : Polynomial R, p = q ↔ ∀ n, p.coeff n = q.coeff n) ∧\n    (∀ n, (0 : Polynomial R).coeff n = 0) ∧\n    (∀ (a : R) n, (Polynomial.C a).coeff n = if n = 0 then a else 0) ∧\n    (∀ n, (Polynomial.X : Polynomial R).coeff n = if 1 = n then 1 else 0) ∧\n    (∀ (p q : Polynomial R) n, (p + q).coeff n = p.coeff n + q.coeff n) ∧\n    (∀ (p : Polynomial R) n, (-p).coeff n = -p.coeff n) ∧\n    (∀ (p q : Polynomial R) n, (p * q).coeff n =\n      ∑ ij ∈ Finset.antidiagonal n, p.coeff ij.1 * q.coeff ij.2) ∧\n    (∀ (p : Polynomial R) x, p.eval x = p.sum fun n a => a * x ^ n)",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.polynomial_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "All equations in Polynomial-basis are proved obligations of the finite-support Mathlib carrier, not assumed law fields.",
    "leanModelLimitations": "Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/Polynomial-basis\": \"Obligation discharged by Polynomial.ext_iff, coeff_zero/C/X/add/neg/mul and eval_eq_sum, as a single conjunction; carrier finite support is structural.\"}"
  },
  {
    "id": "urn:csabs:theorem/Polynomial-evaluation-homomorphism",
    "type": "Theorem",
    "name": "Evaluation preserves addition and multiplication",
    "statement": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "formalStatement": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/Polynomial"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/polynomial-mathlib-pinned"
    ],
    "sourceLocator": "Eval/Defs.lean: eval_add, eval_mul",
    "sourceNote": "Specializes actual library theorems to commutative unital rings.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/Polynomial-basis"
    ],
    "mathematicalFormulation": "eval(p+q,x)=eval(p,x)+eval(q,x) and eval(pq,x)=eval(p,x)eval(q,x).",
    "leanFormulation": "∀ {R : Type u} [CommRing R] (p q : Polynomial R) (x : R), (p + q).eval x = p.eval x + q.eval x ∧\n    (p * q).eval x = p.eval x * q.eval x",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.polynomial_eval_hom",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Evaluation is Polynomial.eval; CommRing R supplies the hypotheses for the library evaluation homomorphism.",
    "leanModelLimitations": "Exact commutative-ring coefficients only; formal equality differs from function equality. No roots/division/degree/algorithmic complexity or machine arithmetic claims.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/Polynomial-basis\": \"Finite sum evaluation and coefficient operations fixed by the basis; implemented by Polynomial.eval_add and Polynomial.eval_mul.\"}"
  }
]
```
<!-- graph-record:end -->
