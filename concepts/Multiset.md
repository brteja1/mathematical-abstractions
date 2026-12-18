# Multiset

A finite collection represented by nonnegative multiplicities, with only finitely many nonzero counts.

**Notation:** m:A→ℕ; support(m) finite

**Stable ID:** `urn:csabs:concept/Multiset`

**Categories:** Data structures → Sets and mappings

**Kind:** Abstract data type

**Prerequisites:** [Set](Set.md), [Natural Number](NaturalNumber.md)

**Related concepts:** [Finite set collection](FiniteSet.md), [Ordered collection without duplicates](OrderedSet.md), [Arithmetic mean of a finite real sample](ArithmeticMean.md), [Numeric sample median (midpoint convention)](Median.md), [Empirical mode set (all observed frequency maximizers)](Mode.md), [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md), [Labelled weak composition of a natural total](WeakComposition.md)

**Synonyms:** Bag; Natural multi-index (finite-support multiplicity presentation)

## Backlinks

- [Arithmetic mean of a finite real sample](ArithmeticMean.md) — `requiresConcept`
- [BM25 score model (positive-IDF, normalized single-field profile)](BM25.md) — `relatedConcept`
- [Finite database relation under bag semantics](BagRelation.md) — `requiresConcept`
- [Finite database relation under bag semantics](BagRelation.md) — `specializationOf`
- [Finite database relation under set semantics](DatabaseRelation.md) — `relatedConcept`
- [Finite set collection](FiniteSet.md) — `relatedConcept`
- [Numeric sample median (midpoint convention)](Median.md) — `requiresConcept`
- [Empirical mode set (all observed frequency maximizers)](Mode.md) — `requiresConcept`
- [Formal multivariate polynomial over a commutative ring](MultivariatePolynomial.md) — `requiresConcept`
- [Ordered collection without duplicates](OrderedSet.md) — `relatedConcept`
- [Priority Queue](PriorityQueue.md) — `requiresConcept`
- [Labelled weak composition of a natural total](WeakComposition.md) — `requiresConcept`

## Mathematical formulation

Multiset(A)=List(A)/permutation; equivalently a finite-support multiplicity μ:A→ℕ. Equality is pointwise multiplicity equality; union adds multiplicities and the empty multiset has μ=0.

**Lean formulation** (in its source module context):

```lean
abbrev Multiset (A : Type u) := _root_.Multiset A
```

**Source:** [`Catalog.Multiset`](../lean/Catalog/DataStructures.lean); consulted 2026-11-12.

**Scope:** model

**Interpretation:** Mathlib Multiset A, quotient of lists by permutation, equivalent finite multiplicity representation.

**Limits:** Selected carrier/interface interpretation only. No blanket witness for all recorded operations, axioms, laws or theorems; consult binders and individual witness mappings.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Selected presentation: A finite collection represented by nonnegative multiplicities, with only finitely many nonzero counts. Governing rules: A bag is a natural multiplicity function with finite support. Bags are equal exactly when multiplicities agree. Insertion, removal, and union are defined pointwise.

**basisKind:** defined-structure

**basisScope:** Defining interface and selected derived results for the operations listed in this entry. Not an enumeration of all consequences or all alternative foundations.

**verificationObligation:** Instantiate carrier, equality, and stated semantic conventions before using this entry.; Use the stated carriers, equality, domain restrictions and semantic conventions; alternative conventions require an explicit variant.

**reviewStatus:** editorial basis review; no machine-checked mathematical proof

**coverageStatus:** basis-reviewed

**provenanceStatus:** legacy-source-missing

## Operations

<a id="node-urn-csabs-operation-Multiset-count"></a>

### count

`urn:csabs:operation/Multiset-count`

**signature:** count : Bag(A)×A→ℕ

**description:** Returns multiplicity, zero when absent.

<a id="node-urn-csabs-operation-Multiset-insert"></a>

### insert

`urn:csabs:operation/Multiset-insert`

**signature:** insert : Bag(A)×A→Bag(A)

**description:** Increases the selected element's count by one.

<a id="node-urn-csabs-operation-Multiset-union"></a>

### union

`urn:csabs:operation/Multiset-union`

**signature:** ⊎ : Bag(A)×Bag(A)→Bag(A)

**description:** Adds the multiplicities pointwise.

<a id="node-urn-csabs-operation-Multiset-basis-empty"></a>

### empty

`urn:csabs:operation/Multiset-basis-empty`

**signature:** empty : Bag(A)

**description:** Returns the all-zero multiplicity function.

<a id="node-urn-csabs-operation-Multiset-basis-remove"></a>

### remove

`urn:csabs:operation/Multiset-basis-remove`

**signature:** remove : Bag(A)×A→Bag(A)

**description:** Subtracts one occurrence if present, leaving absent counts at zero.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-Multiset-finite-support"></a>

### finite-support

`urn:csabs:axiom/Multiset-finite-support`

**statement:** A bag is a natural multiplicity function with finite support.

**formalStatement:** Bag(A)={m:A→ℕ:support(m)={x:m(x)>0} is finite}

**assumptions:** All variables range over the carriers and semantic conventions specified in this concept.

**ruleRole:** defining-rule

**reviewStatus:** editorial-summary; not machine-proved

**notationLanguage:** informal mathematical Unicode

**provenanceStatus:** legacy-source-missing

<a id="node-urn-csabs-axiom-Multiset-count-extensionality"></a>

### count-extensionality

`urn:csabs:axiom/Multiset-count-extensionality`

**statement:** Bags are equal exactly when multiplicities agree.

**formalStatement:** m=n iff ∀x:count(m,x)=count(n,x)

**assumptions:** All variables range over the carriers and semantic conventions specified in this concept.

**ruleRole:** defining-rule

**reviewStatus:** editorial-summary; not machine-proved

**notationLanguage:** informal mathematical Unicode

**provenanceStatus:** legacy-source-missing

<a id="node-urn-csabs-axiom-Multiset-operations"></a>

### operations

`urn:csabs:axiom/Multiset-operations`

**statement:** Insertion, removal, and union are defined pointwise.

**formalStatement:** count(empty,x)=0; count(insert(m,a),x)=count(m,x)+[x=a]; count(remove(m,a),x)=max(0,count(m,x)−[x=a]); count(m⊎n,x)=count(m,x)+count(n,x)

**assumptions:** All variables range over the carriers and semantic conventions specified in this concept.

**ruleRole:** defining-rule

**reviewStatus:** editorial-summary; not machine-proved

**notationLanguage:** informal mathematical Unicode

**provenanceStatus:** legacy-source-missing

## Laws

<a id="node-urn-csabs-law-Multiset-core"></a>

### law/Multiset-core

`urn:csabs:law/Multiset-core`

**statement:** Multiset union adds multiplicities and is commutative.

**formalStatement:** (m⊎n)(x)=m(x)+n(x); m⊎n=n⊎m

**reviewStatus:** editorial-summary; not machine-proved

**assumptions:** Use the carrier and semantic convention in the linked concept definition.

**notationLanguage:** informal mathematical Unicode

**dependsOn:** [finite-support](Multiset.md#node-urn-csabs-axiom-Multiset-finite-support); [count-extensionality](Multiset.md#node-urn-csabs-axiom-Multiset-count-extensionality); [operations](Multiset.md#node-urn-csabs-axiom-Multiset-operations)

**provenanceStatus:** legacy-source-missing

## Theorems

<a id="node-urn-csabs-theorem-Multiset-union-identity"></a>

### union-identity

`urn:csabs:theorem/Multiset-union-identity`

**statement:** The empty multiset is an identity for multiset union.

**formalStatement:** m⊎empty=m=empty⊎m

**proofSketch:** Every element count is its original count plus zero; use count extensionality.

**assumptions:** The explicit basis, carriers, and side conditions stated for Multiset apply.

**dependsOn:** [finite-support](Multiset.md#node-urn-csabs-axiom-Multiset-finite-support); [count-extensionality](Multiset.md#node-urn-csabs-axiom-Multiset-count-extensionality); [operations](Multiset.md#node-urn-csabs-axiom-Multiset-operations)

**reviewStatus:** editorial-summary; not machine-proved

**notationLanguage:** informal mathematical Unicode

**provenanceStatus:** legacy-source-missing

<a id="node-urn-csabs-theorem-Multiset-exponent-presentation"></a>

### Finite-support exponent presentation of natural multiplicities

`urn:csabs:theorem/Multiset-exponent-presentation`

**statement:** For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.

**formalStatement:** For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.

**assumptions:** I arbitrary, natural multiplicities of finite support. Coordinate count is function application, empty is Finsupp.zero, union is addition, and single(j,k) represents k copies of j. DecidableEq I for displayed conditional.

**dependsOn:** [finite-support](Multiset.md#node-urn-csabs-axiom-Multiset-finite-support); [count-extensionality](Multiset.md#node-urn-csabs-axiom-Multiset-count-extensionality); [operations](Multiset.md#node-urn-csabs-axiom-Multiset-operations)

**proofSketch:** Use Finsupp.ext and the definitional zero/addition equations; single_apply gives a single-coordinate natural exponent. Finite support is enforced by the carrier. This proves the displayed presentation, not all Multiset operations or a compiled equivalence with the list-quotient model.

**reviewStatus:** Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.

**source:** [Mathlib pinned definitions: Data/Finsupp/Defs.lean](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Data/Finsupp/Defs.lean); accessedOn: 2026-11-07; sourceRole: consulted-definition-and-interface-reference; [Mathlib pinned multivariate polynomial coefficient and evaluation presentation](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/Algebra/MvPolynomial/Basic.lean); citation: Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679, Algebra/MvPolynomial/Basic.lean and Algebra/MvPolynomial/Eval.lean; accessedOn: 2026-12-04; sourceRole: consulted-definition-and-theorem-reference; Local multinomial models and compiled basis witnesses; path: lean/Catalog/Multinomial.lean; accessedOn: 2026-12-04; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Data/Finsupp/Defs.lean: Finsupp, ext; Data/Finsupp/Single.lean: single_apply; Algebra/Group/Finsupp.lean: pointwise addition; Catalog.multiIndex_basis

**sourceNote:** Use Finsupp.ext and the definitional zero/addition equations; single_apply gives a single-coordinate natural exponent. Finite support is enforced by the carrier. This proves the displayed presentation, not all Multiset operations or a compiled equivalence with the list-quotient model.

**provenanceKind:** derived

#### Mathematical formulation

For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.

**Lean formulation** (in its source module context):

```lean
∀ {I : Type u} [DecidableEq I], (∀ a b : Catalog.MultiIndexModel I, a = b ↔ ∀ i, a i = b i) ∧
    (∀ i : I, (0 : Catalog.MultiIndexModel I) i = 0) ∧
    (∀ (a b : Catalog.MultiIndexModel I) i, (a + b) i = a i + b i) ∧
    (∀ (j : I) (k : ℕ) i, Finsupp.single j k i = if j = i then k else 0)
```

**Source:** [`Catalog.multiIndex_basis`](../lean/Catalog/Multinomial.lean); consulted 2026-12-04.

**Scope:** registered-witness-type

**Interpretation:** Alternative finite-support function presentation of existing Multiset(I); MultiIndexModel is a local alias I →₀ ℕ, count is application, empty is zero, union is addition and single(j,k) is k repetitions at one label. No new concept or inherited axioms.

**Limits:** Selected exponent/count presentation only. Does not prove insertion/removal, all Multiset laws, or a Lean equivalence with its existing list-quotient binding. Legacy provenance gaps on existing premises are retained.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/Multiset-count-extensionality": "Coordinate extensionality proved by Finsupp.ext.",
  "urn:csabs:axiom/Multiset-finite-support": "Concrete Finsupp I ℕ carrier provides exactly finite-support natural multiplicities.",
  "urn:csabs:axiom/Multiset-operations": "Only empty and union equations used: zero and addition are pointwise. Single(j,k) is a direct finite-support function; removal and insertion laws are outside this witness."
}
```

## Concept provenance

Historical source gap retained; see `provenanceStatus` and the frozen baseline.

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/Multiset",
    "type": "Concept",
    "shortForm": "Multiset",
    "fullName": "Multiset",
    "category": [
      "urn:csabs:category/associative-collections"
    ],
    "kind": "urn:csabs:kind/abstract-data-type",
    "definition": "A finite collection represented by nonnegative multiplicities, with only finitely many nonzero counts.",
    "notation": "m:A→ℕ; support(m) finite",
    "hasOperation": [
      "urn:csabs:operation/Multiset-count",
      "urn:csabs:operation/Multiset-insert",
      "urn:csabs:operation/Multiset-union",
      "urn:csabs:operation/Multiset-basis-empty",
      "urn:csabs:operation/Multiset-basis-remove"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/Multiset-finite-support",
      "urn:csabs:axiom/Multiset-count-extensionality",
      "urn:csabs:axiom/Multiset-operations"
    ],
    "hasLaw": [
      "urn:csabs:law/Multiset-core"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/Multiset-union-identity",
      "urn:csabs:theorem/Multiset-exponent-presentation"
    ],
    "requiresConcept": [
      "urn:csabs:concept/Set",
      "urn:csabs:concept/NaturalNumber"
    ],
    "coverageStatus": "basis-reviewed",
    "verificationObligation": [
      "Instantiate carrier, equality, and stated semantic conventions before using this entry.",
      "Use the stated carriers, equality, domain restrictions and semantic conventions; alternative conventions require an explicit variant."
    ],
    "axiomBasis": "Selected presentation: A finite collection represented by nonnegative multiplicities, with only finitely many nonzero counts. Governing rules: A bag is a natural multiplicity function with finite support. Bags are equal exactly when multiplicities agree. Insertion, removal, and union are defined pointwise.",
    "basisKind": "defined-structure",
    "basisScope": "Defining interface and selected derived results for the operations listed in this entry. Not an enumeration of all consequences or all alternative foundations.",
    "reviewStatus": "editorial basis review; no machine-checked mathematical proof",
    "provenanceStatus": "legacy-source-missing",
    "relatedConcept": [
      "urn:csabs:concept/FiniteSet",
      "urn:csabs:concept/OrderedSet",
      "urn:csabs:concept/ArithmeticMean",
      "urn:csabs:concept/Median",
      "urn:csabs:concept/Mode",
      "urn:csabs:concept/MultivariatePolynomial",
      "urn:csabs:concept/WeakComposition"
    ],
    "leanFormulation": "abbrev Multiset (A : Type u) := _root_.Multiset A",
    "formulationSource": "urn:csabs:source/local-lean-DataStructures",
    "formulationLocator": "Catalog.Multiset",
    "formulationScope": "model",
    "leanModelMapping": "Mathlib Multiset A, quotient of lists by permutation, equivalent finite multiplicity representation.",
    "leanModelLimitations": "Selected carrier/interface interpretation only. No blanket witness for all recorded operations, axioms, laws or theorems; consult binders and individual witness mappings.",
    "mathematicalFormulation": "Multiset(A)=List(A)/permutation; equivalently a finite-support multiplicity μ:A→ℕ. Equality is pointwise multiplicity equality; union adds multiplicities and the empty multiset has μ=0.",
    "synonyms": [
      "Bag",
      "Natural multi-index (finite-support multiplicity presentation)"
    ]
  },
  {
    "id": "urn:csabs:operation/Multiset-count",
    "type": "Operation",
    "name": "count",
    "signature": "count : Bag(A)×A→ℕ",
    "description": "Returns multiplicity, zero when absent.",
    "concept": "urn:csabs:concept/Multiset"
  },
  {
    "id": "urn:csabs:operation/Multiset-insert",
    "type": "Operation",
    "name": "insert",
    "signature": "insert : Bag(A)×A→Bag(A)",
    "description": "Increases the selected element's count by one.",
    "concept": "urn:csabs:concept/Multiset"
  },
  {
    "id": "urn:csabs:operation/Multiset-union",
    "type": "Operation",
    "name": "union",
    "signature": "⊎ : Bag(A)×Bag(A)→Bag(A)",
    "description": "Adds the multiplicities pointwise.",
    "concept": "urn:csabs:concept/Multiset"
  },
  {
    "id": "urn:csabs:operation/Multiset-basis-empty",
    "type": "Operation",
    "name": "empty",
    "signature": "empty : Bag(A)",
    "description": "Returns the all-zero multiplicity function.",
    "concept": "urn:csabs:concept/Multiset"
  },
  {
    "id": "urn:csabs:operation/Multiset-basis-remove",
    "type": "Operation",
    "name": "remove",
    "signature": "remove : Bag(A)×A→Bag(A)",
    "description": "Subtracts one occurrence if present, leaving absent counts at zero.",
    "concept": "urn:csabs:concept/Multiset"
  },
  {
    "id": "urn:csabs:law/Multiset-core",
    "type": "Law",
    "statement": "Multiset union adds multiplicities and is commutative.",
    "formalStatement": "(m⊎n)(x)=m(x)+n(x); m⊎n=n⊎m",
    "appliesTo": [
      "urn:csabs:concept/Multiset"
    ],
    "reviewStatus": "editorial-summary; not machine-proved",
    "assumptions": [
      "Use the carrier and semantic convention in the linked concept definition."
    ],
    "notationLanguage": "informal mathematical Unicode",
    "dependsOn": [
      "urn:csabs:axiom/Multiset-finite-support",
      "urn:csabs:axiom/Multiset-count-extensionality",
      "urn:csabs:axiom/Multiset-operations"
    ],
    "provenanceStatus": "legacy-source-missing"
  },
  {
    "id": "urn:csabs:theorem/Multiset-union-identity",
    "type": "Theorem",
    "name": "union-identity",
    "statement": "The empty multiset is an identity for multiset union.",
    "formalStatement": "m⊎empty=m=empty⊎m",
    "proofSketch": "Every element count is its original count plus zero; use count extensionality.",
    "assumptions": [
      "The explicit basis, carriers, and side conditions stated for Multiset apply."
    ],
    "appliesTo": [
      "urn:csabs:concept/Multiset"
    ],
    "dependsOn": [
      "urn:csabs:axiom/Multiset-finite-support",
      "urn:csabs:axiom/Multiset-count-extensionality",
      "urn:csabs:axiom/Multiset-operations"
    ],
    "reviewStatus": "editorial-summary; not machine-proved",
    "notationLanguage": "informal mathematical Unicode",
    "provenanceStatus": "legacy-source-missing"
  },
  {
    "id": "urn:csabs:theorem/Multiset-exponent-presentation",
    "type": "Theorem",
    "name": "Finite-support exponent presentation of natural multiplicities",
    "statement": "For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.",
    "formalStatement": "For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.",
    "assumptions": "I arbitrary, natural multiplicities of finite support. Coordinate count is function application, empty is Finsupp.zero, union is addition, and single(j,k) represents k copies of j. DecidableEq I for displayed conditional.",
    "appliesTo": [
      "urn:csabs:concept/Multiset"
    ],
    "dependsOn": [
      "urn:csabs:axiom/Multiset-finite-support",
      "urn:csabs:axiom/Multiset-count-extensionality",
      "urn:csabs:axiom/Multiset-operations"
    ],
    "proofSketch": "Use Finsupp.ext and the definitional zero/addition equations; single_apply gives a single-coordinate natural exponent. Finite support is enforced by the carrier. This proves the displayed presentation, not all Multiset operations or a compiled equivalence with the list-quotient model.",
    "reviewStatus": "Editorial statement-to-Lean correspondence reviewed; compiler status is separately reported.",
    "mathematicalFormulation": "For I arbitrary, the concrete finitely supported natural-function presentation of Multiset(I) has coordinate extensionality, all-zero empty multiplicities, pointwise-additive union, and single(j,k) with value k at j and zero elsewhere. These are the natural exponent-vector operations; negative exponents and ordering are excluded.",
    "source": [
      "urn:csabs:source/mathlib-finsupp-core",
      "urn:csabs:source/multivariate-polynomial-mathlib-pinned",
      "urn:csabs:source/multinomial-lean-formulations"
    ],
    "sourceLocator": "Data/Finsupp/Defs.lean: Finsupp, ext; Data/Finsupp/Single.lean: single_apply; Algebra/Group/Finsupp.lean: pointwise addition; Catalog.multiIndex_basis",
    "sourceNote": "Use Finsupp.ext and the definitional zero/addition equations; single_apply gives a single-coordinate natural exponent. Finite support is enforced by the carrier. This proves the displayed presentation, not all Multiset operations or a compiled equivalence with the list-quotient model.",
    "provenanceKind": "derived",
    "leanFormulation": "∀ {I : Type u} [DecidableEq I], (∀ a b : Catalog.MultiIndexModel I, a = b ↔ ∀ i, a i = b i) ∧\n    (∀ i : I, (0 : Catalog.MultiIndexModel I) i = 0) ∧\n    (∀ (a b : Catalog.MultiIndexModel I) i, (a + b) i = a i + b i) ∧\n    (∀ (j : I) (k : ℕ) i, Finsupp.single j k i = if j = i then k else 0)",
    "formulationSource": "urn:csabs:source/multinomial-lean-formulations",
    "formulationLocator": "Catalog.multiIndex_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Alternative finite-support function presentation of existing Multiset(I); MultiIndexModel is a local alias I →₀ ℕ, count is application, empty is zero, union is addition and single(j,k) is k repetitions at one label. No new concept or inherited axioms.",
    "leanModelLimitations": "Selected exponent/count presentation only. Does not prove insertion/removal, all Multiset laws, or a Lean equivalence with its existing list-quotient binding. Legacy provenance gaps on existing premises are retained.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/Multiset-count-extensionality\": \"Coordinate extensionality proved by Finsupp.ext.\", \"urn:csabs:axiom/Multiset-finite-support\": \"Concrete Finsupp I ℕ carrier provides exactly finite-support natural multiplicities.\", \"urn:csabs:axiom/Multiset-operations\": \"Only empty and union equations used: zero and addition are pointwise. Single(j,k) is a direct finite-support function; removal and insertion laws are outside this witness.\"}"
  }
]
```
<!-- graph-record:end -->
