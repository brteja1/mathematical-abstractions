# Closed finite probability simplex

The normalized nonnegative weights on a finite labelled category set, including boundary and vertex distributions.

**Notation:** Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}

**Stable ID:** `urn:csabs:concept/ProbabilitySimplex`

**Categories:** Probability and stochastic models, Geometry and manifolds

**Kind:** Mathematical structure

**Specializes:** [Finitely supported probability distribution](FiniteDistribution.md)

**Related concepts:** [Multinomial count distribution](MultinomialDistribution.md)

**Synonyms:** Finite probability vector; Closed standard probability simplex

## Backlinks

- [Multinomial count distribution](MultinomialDistribution.md) — `requiresConcept`

## Mathematical formulation

For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**Lean formulation** (in its source module context):

```lean
abbrev ProbabilitySimplexModel (I : Type u) [Fintype I] :=
  {p : I → ℝ≥0 // ∑ i, p i = 1}
```

**Source:** [`Catalog.ProbabilitySimplexModel`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** model

**Interpretation:** Δ(I) ↦ subtype of NNReal functions with finite sum one; weights are .val, vertices are simplexVertex. Equality is pointwise.

**Limits:** No metric geometry, convex-combination API, topology or statistical estimator; normalization excludes empty I.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**basisKind:** extensional-structural-definition

**basisScope:** Exact nonnegative reals; zero probabilities allowed, no tolerance. Empty I has no normalized vector; any j∈I supplies a vertex. Coordinates are labelled, not quotient by permutation.

**specializationNote:** Take ambient outcome carrier I finite and coerce nonnegative-real coordinates to real masses. All functions have finite support and sum one, giving the parent finite distribution convention. No axioms transfer by the edge.

**reviewStatus:** Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-ProbabilitySimplex-weight"></a>

### weight

`urn:csabs:op/ProbabilitySimplex-weight`

**signature:** Δ(I) × I → ℝ≥0

**description:** Total exact coordinate weight.

<a id="node-urn-csabs-op-ProbabilitySimplex-vertex"></a>

### vertex

`urn:csabs:op/ProbabilitySimplex-vertex`

**signature:** I → Δ(I)

**description:** Concentrated mass at a supplied category j; no vertex on empty I.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-ProbabilitySimplex-basis"></a>

### Closed finite probability simplex defining basis

`urn:csabs:axiom/ProbabilitySimplex-basis`

**statement:** For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**formalStatement:** For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**assumptions:** Exact nonnegative reals; zero probabilities allowed, no tolerance. Empty I has no normalized vector; any j∈I supplies a vertex. Coordinates are labelled, not quotient by permutation.

**ruleRole:** defining-constraint

**source:** [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference

**sourceLocator:** Opening categorical parameter definition and normalization constraint

**sourceNote:** Closed nonnegative probability-vector presentation adapted from categorical probabilities; explicit vertices checked in the local model.

**provenanceKind:** adapted

**reviewStatus:** Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem.

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-ProbabilitySimplex-model-satisfaction"></a>

### Concrete Closed finite probability simplex model satisfies its selected basis

`urn:csabs:theorem/ProbabilitySimplex-model-satisfaction`

**statement:** For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**formalStatement:** For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**assumptions:** Exactly the displayed concept assumptions; no target-law hypotheses.

**dependsOn:** [Closed finite probability simplex defining basis](ProbabilitySimplex.md#node-urn-csabs-axiom-ProbabilitySimplex-basis)

**proofSketch:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.probabilitySimplex_basis and Opening categorical parameter definition and normalization constraint

**sourceNote:** Concrete model satisfaction; structural carrier restrictions are built into the model type.

**provenanceKind:** derived

#### Mathematical formulation

For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} [Fintype I] [DecidableEq I], (∀ p q : Catalog.ProbabilitySimplexModel I, p = q ↔ ∀ i, p.val i = q.val i) ∧
    (∀ p : Catalog.ProbabilitySimplexModel I, ∑ i, p.val i = 1) ∧
    (∀ j i : I, (Catalog.simplexVertex j).val i = if i = j then 1 else 0)
```

**Source:** [`Catalog.probabilitySimplex_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** Δ(I) ↦ subtype of NNReal functions with finite sum one; weights are .val, vertices are simplexVertex. Equality is pointwise.

**Limits:** No metric geometry, convex-combination API, topology or statistical estimator; normalization excludes empty I.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/ProbabilitySimplex-basis": "Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field."
}
```

## Concept provenance

- [Yen-Chi Chen, STAT 512 Lecture 7: Multinomial distribution](https://faculty.washington.edu/yenchic/20A_stat512/Lec7_Multinomial.html); accessedOn: 2026-12-04; sourceRole: consulted-mathematical-reference

**sourceLocator:** Opening categorical parameter definition and normalization constraint

**sourceNote:** Closed nonnegative probability-vector presentation adapted from categorical probabilities; explicit vertices checked in the local model.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/ProbabilitySimplex",
    "type": "Concept",
    "shortForm": "ProbabilitySimplex",
    "fullName": "Closed finite probability simplex",
    "definition": "The normalized nonnegative weights on a finite labelled category set, including boundary and vertex distributions.",
    "notation": "Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}",
    "synonyms": [
      "Finite probability vector",
      "Closed standard probability simplex"
    ],
    "category": [
      "urn:csabs:category/probability",
      "urn:csabs:category/geometry"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "axiomBasis": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Exact nonnegative reals; zero probabilities allowed, no tolerance. Empty I has no normalized vector; any j∈I supplies a vertex. Coordinates are labelled, not quotient by permutation.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced presentation with separately registered concrete model-satisfaction witness; source correspondence is editorial.",
    "hasOperation": [
      "urn:csabs:op/ProbabilitySimplex-weight",
      "urn:csabs:op/ProbabilitySimplex-vertex"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/ProbabilitySimplex-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/ProbabilitySimplex-model-satisfaction"
    ],
    "requiresConcept": [],
    "relatedConcept": [
      "urn:csabs:concept/MultinomialDistribution"
    ],
    "mathematicalFormulation": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512"
    ],
    "sourceLocator": "Opening categorical parameter definition and normalization constraint",
    "sourceNote": "Closed nonnegative probability-vector presentation adapted from categorical probabilities; explicit vertices checked in the local model.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/FiniteDistribution"
    ],
    "specializationNote": "Take ambient outcome carrier I finite and coerce nonnegative-real coordinates to real masses. All functions have finite support and sum one, giving the parent finite distribution convention. No axioms transfer by the edge.",
    "leanFormulation": "abbrev ProbabilitySimplexModel (I : Type u) [Fintype I] :=\n  {p : I → ℝ≥0 // ∑ i, p i = 1}",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.ProbabilitySimplexModel",
    "formulationScope": "model",
    "leanModelMapping": "Δ(I) ↦ subtype of NNReal functions with finite sum one; weights are .val, vertices are simplexVertex. Equality is pointwise.",
    "leanModelLimitations": "No metric geometry, convex-combination API, topology or statistical estimator; normalization excludes empty I."
  },
  {
    "id": "urn:csabs:op/ProbabilitySimplex-weight",
    "type": "Operation",
    "name": "weight",
    "signature": "Δ(I) × I → ℝ≥0",
    "description": "Total exact coordinate weight.",
    "concept": "urn:csabs:concept/ProbabilitySimplex"
  },
  {
    "id": "urn:csabs:op/ProbabilitySimplex-vertex",
    "type": "Operation",
    "name": "vertex",
    "signature": "I → Δ(I)",
    "description": "Concentrated mass at a supplied category j; no vertex on empty I.",
    "concept": "urn:csabs:concept/ProbabilitySimplex"
  },
  {
    "id": "urn:csabs:axiom/ProbabilitySimplex-basis",
    "type": "Axiom",
    "name": "Closed finite probability simplex defining basis",
    "statement": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "formalStatement": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "assumptions": "Exact nonnegative reals; zero probabilities allowed, no tolerance. Empty I has no normalized vector; any j∈I supplies a vertex. Coordinates are labelled, not quotient by permutation.",
    "appliesTo": [
      "urn:csabs:concept/ProbabilitySimplex"
    ],
    "ruleRole": "defining-constraint",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512"
    ],
    "sourceLocator": "Opening categorical parameter definition and normalization constraint",
    "sourceNote": "Closed nonnegative probability-vector presentation adapted from categorical probabilities; explicit vertices checked in the local model.",
    "provenanceKind": "adapted",
    "reviewStatus": "Editorial defining-basis review; concrete satisfaction is established by the separate model-satisfaction theorem."
  },
  {
    "id": "urn:csabs:theorem/ProbabilitySimplex-model-satisfaction",
    "type": "Theorem",
    "name": "Concrete Closed finite probability simplex model satisfies its selected basis",
    "statement": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "formalStatement": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "assumptions": "Exactly the displayed concept assumptions; no target-law hypotheses.",
    "appliesTo": [
      "urn:csabs:concept/ProbabilitySimplex"
    ],
    "dependsOn": [
      "urn:csabs:axiom/ProbabilitySimplex-basis"
    ],
    "proofSketch": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For finite I, Δ(I)={p:I→ℝ≥0 | Σᵢpᵢ=1}. Equality is coordinate equality. weight(p,i)=pᵢ; vertex(j)ᵢ=1 if i=j, else 0. Normalization and nonnegativity are carrier constraints, and every vertex(j) lies in Δ(I).",
    "source": [
      "urn:csabs:source/multinomial-chen-stat512",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Catalog.probabilitySimplex_basis and Opening categorical parameter definition and normalization constraint",
    "sourceNote": "Concrete model satisfaction; structural carrier restrictions are built into the model type.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} [Fintype I] [DecidableEq I], (∀ p q : Catalog.ProbabilitySimplexModel I, p = q ↔ ∀ i, p.val i = q.val i) ∧\n    (∀ p : Catalog.ProbabilitySimplexModel I, ∑ i, p.val i = 1) ∧\n    (∀ j i : I, (Catalog.simplexVertex j).val i = if i = j then 1 else 0)",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.probabilitySimplex_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Δ(I) ↦ subtype of NNReal functions with finite sum one; weights are .val, vertices are simplexVertex. Equality is pointwise.",
    "leanModelLimitations": "No metric geometry, convex-combination API, topology or statistical estimator; normalization excludes empty I.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/ProbabilitySimplex-basis\": \"Selected basis is a discharged obligation of the concrete carrier and operations, not a law assumed in a structure field.\"}"
  }
]
```
<!-- graph-record:end -->
