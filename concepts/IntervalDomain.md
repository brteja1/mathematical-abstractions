# Integer interval abstract domain (empty and unbounded intervals)

The complete lattice of order-convex subsets of the mathematical integers, including the empty set, ordered by inclusion.

**Notation:** Iℤ={⊥} ∪ {[l,u]∩ℤ | l∈ℤ∪{−∞}, u∈ℤ∪{+∞}, l≤u}; γ(I)=I; I⊑J ⇔ I⊆J.

**Stable ID:** `urn:csabs:concept/IntervalDomain`

**Categories:** Data structures → Intervals, Order and fixed points, Programming-language semantics → Compiler transformations

**Kind:** Mathematical structure

**Prerequisites:** [Mathematical integers](Integer.md), [Set](Set.md)

**Specializes:** [Complete Lattice](CompleteLattice.md)

**Related concepts:** [Nonempty bounded closed interval](ClosedInterval.md), [Sound abstract transfer and inductive dataflow facts](AbstractInterpretation.md), [Monotone dataflow framework (forward join profile)](MonotoneDataflow.md)

**Synonyms:** Integer interval lattice with bottom

## Backlinks

- [Sound abstract transfer and inductive dataflow facts](AbstractInterpretation.md) — `relatedConcept`
- [Nonempty bounded closed interval](ClosedInterval.md) — `relatedConcept`
- [Monotone dataflow framework (forward join profile)](MonotoneDataflow.md) — `relatedConcept`

## Mathematical formulation

Iℤ={⊥} ∪ {[l,u]∩ℤ | l∈ℤ∪{−∞}, u∈ℤ∪{+∞}, l≤u}; γ(I)=I; I⊑J ⇔ I⊆J. Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**Lean formulation** (in its source module context):

```lean
def IntervalDomain :=
  {s : Set Int // ∀ a ∈ s, ∀ b ∈ s, ∀ c : Int, a ≤ c → c ≤ b → c ∈ s}
```

**Source:** [`Catalog.Programs.IntervalDomain`](../lean/Catalog/ProgramStructures.lean); consulted 2026-11-17.

**Scope:** partial

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Order-convex integer subsets; hull abstraction and identity concretization; arbitrary intersection/hull joins; lifted addition.

**basisKind:** extensional-structural-definition

**basisScope:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**specializationNote:** Carrier Iℤ with inclusion; arbitrary meet is intersection (empty-family meet ℤ), arbitrary join is the least integer interval containing the union (empty-family join ∅). No axioms transfer through this edge.

**verificationObligation:** Instantiate carrier, equality, operation definedness and semantic assumptions before application.; Typed links do not transfer axioms; retrieve explicit premises.

**reviewStatus:** Editorial mathematical interface review; Lean models and individual proof witnesses are separate.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-IntervalDomain-abstract"></a>

### abstract

`urn:csabs:operation/IntervalDomain-abstract`

**signature:** α : P(ℤ) → Iℤ

**description:** Return the least interval containing S; α(∅)=⊥; unbounded sets use infinite bounds.

**precondition:** Arguments range over the stated typed carriers.

**postcondition:** Return the least interval containing S; α(∅)=⊥; unbounded sets use infinite bounds.

**totality:** Total on the displayed typed domain.

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-operation-IntervalDomain-concretize"></a>

### concretize

`urn:csabs:operation/IntervalDomain-concretize`

**signature:** γ : Iℤ → P(ℤ)

**description:** Return exactly the represented integer set.

**precondition:** Arguments range over the stated typed carriers.

**postcondition:** Return exactly the represented integer set.

**totality:** Total on the displayed typed domain.

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-operation-IntervalDomain-join"></a>

### join

`urn:csabs:operation/IntervalDomain-join`

**signature:** ⊔ : Iℤ×Iℤ → Iℤ

**description:** I⊔J=α(γ(I)∪γ(J)); gaps between disjoint operands are filled.

**precondition:** Arguments range over the stated typed carriers.

**postcondition:** I⊔J=α(γ(I)∪γ(J)); gaps between disjoint operands are filled.

**totality:** Total on the displayed typed domain.

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-operation-IntervalDomain-meet"></a>

### meet

`urn:csabs:operation/IntervalDomain-meet`

**signature:** ⊓ : Iℤ×Iℤ → Iℤ

**description:** I⊓J=I∩J, including ⊥ for disjoint intervals.

**precondition:** Arguments range over the stated typed carriers.

**postcondition:** I⊓J=I∩J, including ⊥ for disjoint intervals.

**totality:** Total on the displayed typed domain.

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-operation-IntervalDomain-add"></a>

### add

`urn:csabs:operation/IntervalDomain-add`

**signature:** +♯ : Iℤ×Iℤ → Iℤ

**description:** I+♯J=α({x+y | x∈γ(I), y∈γ(J)}); bottom is absorbing. Avoid undefined extended arithmetic by this set definition.

**precondition:** Arguments range over the stated typed carriers.

**postcondition:** I+♯J=α({x+y | x∈γ(I), y∈γ(J)}); bottom is absorbing. Avoid undefined extended arithmetic by this set definition.

**totality:** Total on the displayed typed domain.

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

## Axioms and defining rules

<a id="node-urn-csabs-axiom-IntervalDomain-convex-carrier"></a>

### convex-carrier

`urn:csabs:axiom/IntervalDomain-convex-carrier`

**description:** Defining rule for Integer interval abstract domain (empty and unbounded intervals)

**statement:** I∈Iℤ ⇔ I⊆ℤ ∧ ∀a,b∈I, ∀c∈ℤ, a≤c≤b ⇒ c∈I; I=J ⇔ γ(I)=γ(J).

**formalStatement:** I∈Iℤ ⇔ I⊆ℤ ∧ ∀a,b∈I, ∀c∈ℤ, a≤c≤b ⇒ c∈I; I=J ⇔ γ(I)=γ(J).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**ruleRole:** defining-rule

**reviewStatus:** Editorial statement; no registered Lean proof witness.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-IntervalDomain-hull"></a>

### hull

`urn:csabs:axiom/IntervalDomain-hull`

**description:** Defining rule for Integer interval abstract domain (empty and unbounded intervals)

**statement:** α(S) is the intersection of all integer intervals containing S; γ(I)=I. In particular S⊆α(S), and S⊆I ⇒ α(S)⊆I.

**formalStatement:** α(S) is the intersection of all integer intervals containing S; γ(I)=I. In particular S⊆α(S), and S⊆I ⇒ α(S)⊆I.

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**ruleRole:** defining-rule

**reviewStatus:** Editorial statement; no registered Lean proof witness.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-IntervalDomain-lattice-operations"></a>

### lattice-operations

`urn:csabs:axiom/IntervalDomain-lattice-operations`

**description:** Defining rule for Integer interval abstract domain (empty and unbounded intervals)

**statement:** ⊥=∅; ⊤=ℤ; ⋀K=⋂K (⋂∅=ℤ); ⋁K=α(⋃K), with ⋁∅=⊥.

**formalStatement:** ⊥=∅; ⊤=ℤ; ⋀K=⋂K (⋂∅=ℤ); ⋁K=α(⋃K), with ⋁∅=⊥.

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**ruleRole:** defining-rule

**reviewStatus:** Editorial statement; no registered Lean proof witness.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-IntervalDomain-abstract-addition"></a>

### abstract-addition

`urn:csabs:axiom/IntervalDomain-abstract-addition`

**description:** Defining rule for Integer interval abstract domain (empty and unbounded intervals)

**statement:** I+♯J=α({x+y | x∈γ(I), y∈γ(J)}).

**formalStatement:** I+♯J=α({x+y | x∈γ(I), y∈γ(J)}).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**ruleRole:** defining-rule

**reviewStatus:** Editorial statement; no registered Lean proof witness.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

## Laws

<a id="node-urn-csabs-law-IntervalDomain-hull-adjunction"></a>

### hull-adjunction

`urn:csabs:law/IntervalDomain-hull-adjunction`

**description:** α(S)⊑I ⇔ S⊆γ(I).

**statement:** α(S)⊑I ⇔ S⊆γ(I).

**formalStatement:** α(S)⊑I ⇔ S⊆γ(I).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [convex-carrier](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-convex-carrier); [hull](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-hull)

**proofSketch:** The forward implication uses S⊆α(S). Conversely I is among the intervals containing S, so their intersection α(S) is contained in I.

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Derived from the linked premises by the supplied editorial proof sketch.

**provenanceKind:** derived

#### Mathematical formulation

α(S)⊑I ⇔ S⊆γ(I).

**Lean formulation** (in its source module context):

```lean
∀ (s : Set Int) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.hull s) ⊆ IntervalProofs.gamma i ↔ s ⊆ IntervalProofs.gamma i
```

**Source:** [`IntervalProofs.hull_adjunction`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-convex-carrier": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:axiom/IntervalDomain-hull": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

<a id="node-urn-csabs-law-IntervalDomain-addition-sound"></a>

### addition-sound

`urn:csabs:law/IntervalDomain-addition-sound`

**description:** {x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).

**statement:** {x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).

**formalStatement:** {x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [hull](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-hull); [abstract-addition](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-abstract-addition)

**proofSketch:** Apply the hull upper-bound rule to the concrete result set and unfold the definition of +♯.

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

**notationLanguage:** informal mathematical Unicode

**source:** [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Derived from the linked premises by the supplied editorial proof sketch.

**provenanceKind:** derived

#### Mathematical formulation

{x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).

**Lean formulation** (in its source module context):

```lean
∀ (i j : IntervalProofs.Interval) (x y : Int) (_hx : x ∈ IntervalProofs.gamma i)
    (_hy : y ∈ IntervalProofs.gamma j), x + y ∈ IntervalProofs.gamma (IntervalProofs.add i j)
```

**Source:** [`IntervalProofs.add_sound`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-abstract-addition": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:axiom/IntervalDomain-hull": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

## Theorems

<a id="node-urn-csabs-theorem-IntervalDomain-model-satisfaction"></a>

### model-satisfaction

`urn:csabs:theorem/IntervalDomain-model-satisfaction`

**description:** Selected interval model basis satisfaction

**statement:** For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.

**formalStatement:** For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [convex-carrier](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-convex-carrier); [hull](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-hull); [lattice-operations](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-lattice-operations); [abstract-addition](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-abstract-addition)

**ruleRole:** derived-result

**proofSketch:** Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.

**source:** [Cousot: Abstract Interpretation, semantic approximation and interval analysis](https://www.di.ens.fr/~cousot/AI/); accessedOn: 2026-12-18; sourceRole: mathematical-reference

**sourceLocator:** Sections 3.4–3.8 and 4.2; derived construction in local Lean module

**sourceNote:** Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.

**provenanceKind:** derived

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

#### Mathematical formulation

For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.

**Lean formulation** (in its source module context):

```lean
(∀ (s : Set Int) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.hull s) ⊆ IntervalProofs.gamma i ↔ s ⊆ IntervalProofs.gamma i) ∧
    (∀ (f : Set IntervalProofs.Interval) x, x ∈ IntervalProofs.gamma (IntervalProofs.infimum f) ↔ ∀ i ∈ f, x ∈ IntervalProofs.gamma i) ∧
    (∀ (f : Set IntervalProofs.Interval) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.supremum f) ⊆ IntervalProofs.gamma i ↔
      ∀ j ∈ f, IntervalProofs.gamma j ⊆ IntervalProofs.gamma i) ∧
    (∀ i j, IntervalProofs.gamma (IntervalProofs.add i j) = IntervalProofs.gamma (IntervalProofs.hull {z | ∃ x ∈ IntervalProofs.gamma i, ∃ y ∈ IntervalProofs.gamma j, z = x + y}))
```

**Source:** [`IntervalProofs.basis_satisfaction`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-abstract-addition": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:axiom/IntervalDomain-convex-carrier": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:axiom/IntervalDomain-hull": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:axiom/IntervalDomain-lattice-operations": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

<a id="node-urn-csabs-theorem-IntervalDomain-join-spec"></a>

### join-spec

`urn:csabs:theorem/IntervalDomain-join-spec`

**description:** Interval hull join universal property

**statement:** γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).

**formalStatement:** γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [hull](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-hull); [hull-adjunction](IntervalDomain.md#node-urn-csabs-law-IntervalDomain-hull-adjunction)

**ruleRole:** derived-result

**proofSketch:** Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.

**source:** [Cousot: Abstract Interpretation, semantic approximation and interval analysis](https://www.di.ens.fr/~cousot/AI/); accessedOn: 2026-12-18; sourceRole: mathematical-reference

**sourceLocator:** Sections 3.4–3.8 and 4.2; derived construction in local Lean module

**sourceNote:** Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.

**provenanceKind:** derived

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

#### Mathematical formulation

γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).

**Lean formulation** (in its source module context):

```lean
∀ (i j k : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.join i j) ⊆ IntervalProofs.gamma k ↔ IntervalProofs.gamma i ⊆ IntervalProofs.gamma k ∧ IntervalProofs.gamma j ⊆ IntervalProofs.gamma k
```

**Source:** [`IntervalProofs.join_spec`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-hull": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.",
  "urn:csabs:law/IntervalDomain-hull-adjunction": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

<a id="node-urn-csabs-theorem-IntervalDomain-meet-exact"></a>

### meet-exact

`urn:csabs:theorem/IntervalDomain-meet-exact`

**description:** Interval meet is exact intersection

**statement:** γ(meet(I,J)) = γ(I) ∩ γ(J).

**formalStatement:** γ(meet(I,J)) = γ(I) ∩ γ(J).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [lattice-operations](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-lattice-operations)

**ruleRole:** derived-result

**proofSketch:** Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.

**source:** [Cousot: Abstract Interpretation, semantic approximation and interval analysis](https://www.di.ens.fr/~cousot/AI/); accessedOn: 2026-12-18; sourceRole: mathematical-reference

**sourceLocator:** Sections 3.4–3.8 and 4.2; derived construction in local Lean module

**sourceNote:** Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.

**provenanceKind:** derived

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

#### Mathematical formulation

γ(meet(I,J)) = γ(I) ∩ γ(J).

**Lean formulation** (in its source module context):

```lean
∀ (i j : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.meet i j) = IntervalProofs.gamma i ∩ IntervalProofs.gamma j
```

**Source:** [`IntervalProofs.meet_exact`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-lattice-operations": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

<a id="node-urn-csabs-theorem-IntervalDomain-guard-exact"></a>

### guard-exact

`urn:csabs:theorem/IntervalDomain-guard-exact`

**description:** Integer half-line guard exactness

**statement:** x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).

**formalStatement:** x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).

**assumptions:** Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.

**dependsOn:** [convex-carrier](IntervalDomain.md#node-urn-csabs-axiom-IntervalDomain-convex-carrier)

**ruleRole:** derived-result

**proofSketch:** Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.

**source:** [Cousot: Abstract Interpretation, semantic approximation and interval analysis](https://www.di.ens.fr/~cousot/AI/); accessedOn: 2026-12-18; sourceRole: mathematical-reference

**sourceLocator:** Sections 3.4–3.8 and 4.2; derived construction in local Lean module

**sourceNote:** Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.

**provenanceKind:** derived

**reviewStatus:** Registered Lean witness with explicit expected type; fresh compiler evidence is required.

#### Mathematical formulation

x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).

**Lean formulation** (in its source module context):

```lean
∀ (i : IntervalProofs.Interval) (k x : Int) (yes : Bool), x ∈ IntervalProofs.gamma (IntervalProofs.guard i k yes) ↔ x ∈ IntervalProofs.gamma i ∧ (if yes then x ≤ k else k < x)
```

**Source:** [`IntervalProofs.guard_exact`](../lean/Catalog/IntervalDomain.lean); consulted 2026-12-18.

**Scope:** registered-witness-type

**Interpretation:** Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.

**Limits:** No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/IntervalDomain-convex-carrier": "Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom."
}
```

## Concept provenance

- [Anders Møller and Michael I. Schwartzbach: Static Program Analysis (15 October 2026)](https://cs.au.dk/~amoeller/spa/spa.pdf); accessedOn: 2026-11-17; sourceRole: consulted-author-textbook

**sourceLocator:** §6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.

**sourceNote:** Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/IntervalDomain",
    "type": "Concept",
    "shortForm": "IntervalDomain",
    "fullName": "Integer interval abstract domain (empty and unbounded intervals)",
    "definition": "The complete lattice of order-convex subsets of the mathematical integers, including the empty set, ordered by inclusion.",
    "notation": "Iℤ={⊥} ∪ {[l,u]∩ℤ | l∈ℤ∪{−∞}, u∈ℤ∪{+∞}, l≤u}; γ(I)=I; I⊑J ⇔ I⊆J.",
    "category": [
      "urn:csabs:category/interval-structures",
      "urn:csabs:category/order",
      "urn:csabs:category/compiler-transformations"
    ],
    "kind": "urn:csabs:kind/mathematical-structure",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.",
    "axiomBasis": "Order-convex integer subsets; hull abstraction and identity concretization; arbitrary intersection/hull joins; lifted addition.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Editorial mathematical interface review; Lean models and individual proof witnesses are separate.",
    "verificationObligation": [
      "Instantiate carrier, equality, operation definedness and semantic assumptions before application.",
      "Typed links do not transfer axioms; retrieve explicit premises."
    ],
    "mathematicalFormulation": "Iℤ={⊥} ∪ {[l,u]∩ℤ | l∈ℤ∪{−∞}, u∈ℤ∪{+∞}, l≤u}; γ(I)=I; I⊑J ⇔ I⊆J. Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist.",
    "requiresConcept": [
      "urn:csabs:concept/MathematicalInteger",
      "urn:csabs:concept/Set"
    ],
    "relatedConcept": [
      "urn:csabs:concept/ClosedInterval",
      "urn:csabs:concept/AbstractInterpretation",
      "urn:csabs:concept/MonotoneDataflow"
    ],
    "hasOperation": [
      "urn:csabs:operation/IntervalDomain-abstract",
      "urn:csabs:operation/IntervalDomain-concretize",
      "urn:csabs:operation/IntervalDomain-join",
      "urn:csabs:operation/IntervalDomain-meet",
      "urn:csabs:operation/IntervalDomain-add"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/IntervalDomain-convex-carrier",
      "urn:csabs:axiom/IntervalDomain-hull",
      "urn:csabs:axiom/IntervalDomain-lattice-operations",
      "urn:csabs:axiom/IntervalDomain-abstract-addition"
    ],
    "hasLaw": [
      "urn:csabs:law/IntervalDomain-hull-adjunction",
      "urn:csabs:law/IntervalDomain-addition-sound"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/IntervalDomain-model-satisfaction",
      "urn:csabs:theorem/IntervalDomain-join-spec",
      "urn:csabs:theorem/IntervalDomain-meet-exact",
      "urn:csabs:theorem/IntervalDomain-guard-exact"
    ],
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/CompleteLattice"
    ],
    "specializationNote": "Carrier Iℤ with inclusion; arbitrary meet is intersection (empty-family meet ℤ), arbitrary join is the least integer interval containing the union (empty-family join ∅). No axioms transfer through this edge.",
    "leanFormulation": "def IntervalDomain :=\n  {s : Set Int // ∀ a ∈ s, ∀ b ∈ s, ∀ c : Int, a ≤ c → c ≤ b → c ∈ s}",
    "formulationSource": "urn:csabs:source/local-lean-ProgramStructures",
    "formulationLocator": "Catalog.Programs.IntervalDomain",
    "formulationScope": "partial",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "synonyms": [
      "Integer interval lattice with bottom"
    ]
  },
  {
    "id": "urn:csabs:operation/IntervalDomain-abstract",
    "type": "Operation",
    "name": "abstract",
    "signature": "α : P(ℤ) → Iℤ",
    "description": "Return the least interval containing S; α(∅)=⊥; unbounded sets use infinite bounds.",
    "concept": "urn:csabs:concept/IntervalDomain",
    "precondition": "Arguments range over the stated typed carriers.",
    "postcondition": "Return the least interval containing S; α(∅)=⊥; unbounded sets use infinite bounds.",
    "totality": "Total on the displayed typed domain.",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:operation/IntervalDomain-concretize",
    "type": "Operation",
    "name": "concretize",
    "signature": "γ : Iℤ → P(ℤ)",
    "description": "Return exactly the represented integer set.",
    "concept": "urn:csabs:concept/IntervalDomain",
    "precondition": "Arguments range over the stated typed carriers.",
    "postcondition": "Return exactly the represented integer set.",
    "totality": "Total on the displayed typed domain.",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:operation/IntervalDomain-join",
    "type": "Operation",
    "name": "join",
    "signature": "⊔ : Iℤ×Iℤ → Iℤ",
    "description": "I⊔J=α(γ(I)∪γ(J)); gaps between disjoint operands are filled.",
    "concept": "urn:csabs:concept/IntervalDomain",
    "precondition": "Arguments range over the stated typed carriers.",
    "postcondition": "I⊔J=α(γ(I)∪γ(J)); gaps between disjoint operands are filled.",
    "totality": "Total on the displayed typed domain.",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:operation/IntervalDomain-meet",
    "type": "Operation",
    "name": "meet",
    "signature": "⊓ : Iℤ×Iℤ → Iℤ",
    "description": "I⊓J=I∩J, including ⊥ for disjoint intervals.",
    "concept": "urn:csabs:concept/IntervalDomain",
    "precondition": "Arguments range over the stated typed carriers.",
    "postcondition": "I⊓J=I∩J, including ⊥ for disjoint intervals.",
    "totality": "Total on the displayed typed domain.",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:operation/IntervalDomain-add",
    "type": "Operation",
    "name": "add",
    "signature": "+♯ : Iℤ×Iℤ → Iℤ",
    "description": "I+♯J=α({x+y | x∈γ(I), y∈γ(J)}); bottom is absorbing. Avoid undefined extended arithmetic by this set definition.",
    "concept": "urn:csabs:concept/IntervalDomain",
    "precondition": "Arguments range over the stated typed carriers.",
    "postcondition": "I+♯J=α({x+y | x∈γ(I), y∈γ(J)}); bottom is absorbing. Avoid undefined extended arithmetic by this set definition.",
    "totality": "Total on the displayed typed domain.",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/IntervalDomain-convex-carrier",
    "type": "Axiom",
    "name": "convex-carrier",
    "description": "Defining rule for Integer interval abstract domain (empty and unbounded intervals)",
    "statement": "I∈Iℤ ⇔ I⊆ℤ ∧ ∀a,b∈I, ∀c∈ℤ, a≤c≤b ⇒ c∈I; I=J ⇔ γ(I)=γ(J).",
    "formalStatement": "I∈Iℤ ⇔ I⊆ℤ ∧ ∀a,b∈I, ∀c∈ℤ, a≤c≤b ⇒ c∈I; I=J ⇔ γ(I)=γ(J).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "Editorial statement; no registered Lean proof witness.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/IntervalDomain-hull",
    "type": "Axiom",
    "name": "hull",
    "description": "Defining rule for Integer interval abstract domain (empty and unbounded intervals)",
    "statement": "α(S) is the intersection of all integer intervals containing S; γ(I)=I. In particular S⊆α(S), and S⊆I ⇒ α(S)⊆I.",
    "formalStatement": "α(S) is the intersection of all integer intervals containing S; γ(I)=I. In particular S⊆α(S), and S⊆I ⇒ α(S)⊆I.",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "Editorial statement; no registered Lean proof witness.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/IntervalDomain-lattice-operations",
    "type": "Axiom",
    "name": "lattice-operations",
    "description": "Defining rule for Integer interval abstract domain (empty and unbounded intervals)",
    "statement": "⊥=∅; ⊤=ℤ; ⋀K=⋂K (⋂∅=ℤ); ⋁K=α(⋃K), with ⋁∅=⊥.",
    "formalStatement": "⊥=∅; ⊤=ℤ; ⋀K=⋂K (⋂∅=ℤ); ⋁K=α(⋃K), with ⋁∅=⊥.",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "Editorial statement; no registered Lean proof witness.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/IntervalDomain-abstract-addition",
    "type": "Axiom",
    "name": "abstract-addition",
    "description": "Defining rule for Integer interval abstract domain (empty and unbounded intervals)",
    "statement": "I+♯J=α({x+y | x∈γ(I), y∈γ(J)}).",
    "formalStatement": "I+♯J=α({x+y | x∈γ(I), y∈γ(J)}).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "ruleRole": "defining-rule",
    "reviewStatus": "Editorial statement; no registered Lean proof witness.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Adapted to the explicitly stated catalog profile, carriers, equality and definedness; additional restrictions are identified in basisScope.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:law/IntervalDomain-hull-adjunction",
    "type": "Law",
    "name": "hull-adjunction",
    "description": "α(S)⊑I ⇔ S⊆γ(I).",
    "statement": "α(S)⊑I ⇔ S⊆γ(I).",
    "formalStatement": "α(S)⊑I ⇔ S⊆γ(I).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-convex-carrier",
      "urn:csabs:axiom/IntervalDomain-hull"
    ],
    "proofSketch": "The forward implication uses S⊆α(S). Conversely I is among the intervals containing S, so their intersection α(S) is contained in I.",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Derived from the linked premises by the supplied editorial proof sketch.",
    "provenanceKind": "derived",
    "mathematicalFormulation": "α(S)⊑I ⇔ S⊆γ(I).",
    "leanFormulation": "∀ (s : Set Int) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.hull s) ⊆ IntervalProofs.gamma i ↔ s ⊆ IntervalProofs.gamma i",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.hull_adjunction",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-convex-carrier\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:axiom/IntervalDomain-hull\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  },
  {
    "id": "urn:csabs:law/IntervalDomain-addition-sound",
    "type": "Law",
    "name": "addition-sound",
    "description": "{x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).",
    "statement": "{x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).",
    "formalStatement": "{x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-hull",
      "urn:csabs:axiom/IntervalDomain-abstract-addition"
    ],
    "proofSketch": "Apply the hull upper-bound rule to the concrete result set and unfold the definition of +♯.",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "notationLanguage": "informal mathematical Unicode",
    "source": [
      "urn:csabs:source/moller-schwartzbach-spa-2026"
    ],
    "sourceLocator": "§6.1 pp.79–81, lattice, inclusion order, lifted empty value and abstract operator formula; §6.2 for convergence limitations.",
    "sourceNote": "Derived from the linked premises by the supplied editorial proof sketch.",
    "provenanceKind": "derived",
    "mathematicalFormulation": "{x+y | x∈γ(I), y∈γ(J)} ⊆ γ(I+♯J).",
    "leanFormulation": "∀ (i j : IntervalProofs.Interval) (x y : Int) (_hx : x ∈ IntervalProofs.gamma i)\n    (_hy : y ∈ IntervalProofs.gamma j), x + y ∈ IntervalProofs.gamma (IntervalProofs.add i j)",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.add_sound",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-abstract-addition\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:axiom/IntervalDomain-hull\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  },
  {
    "id": "urn:csabs:theorem/IntervalDomain-model-satisfaction",
    "type": "Theorem",
    "name": "model-satisfaction",
    "description": "Selected interval model basis satisfaction",
    "statement": "For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.",
    "formalStatement": "For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-convex-carrier",
      "urn:csabs:axiom/IntervalDomain-hull",
      "urn:csabs:axiom/IntervalDomain-lattice-operations",
      "urn:csabs:axiom/IntervalDomain-abstract-addition"
    ],
    "ruleRole": "derived-result",
    "proofSketch": "Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.",
    "source": [
      "urn:csabs:source/interval-cousot-context"
    ],
    "sourceLocator": "Sections 3.4–3.8 and 4.2; derived construction in local Lean module",
    "sourceNote": "Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.",
    "provenanceKind": "derived",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "mathematicalFormulation": "For every integer set S and convex interval I, hull(S) ⊆ I iff S ⊆ I. Arbitrary interval meets are intersections; arbitrary interval joins are hulls of unions with the least-upper-bound property. Lifted addition is the hull of pairwise sums.",
    "leanFormulation": "(∀ (s : Set Int) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.hull s) ⊆ IntervalProofs.gamma i ↔ s ⊆ IntervalProofs.gamma i) ∧\n    (∀ (f : Set IntervalProofs.Interval) x, x ∈ IntervalProofs.gamma (IntervalProofs.infimum f) ↔ ∀ i ∈ f, x ∈ IntervalProofs.gamma i) ∧\n    (∀ (f : Set IntervalProofs.Interval) (i : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.supremum f) ⊆ IntervalProofs.gamma i ↔\n      ∀ j ∈ f, IntervalProofs.gamma j ⊆ IntervalProofs.gamma i) ∧\n    (∀ i j, IntervalProofs.gamma (IntervalProofs.add i j) = IntervalProofs.gamma (IntervalProofs.hull {z | ∃ x ∈ IntervalProofs.gamma i, ∃ y ∈ IntervalProofs.gamma j, z = x + y}))",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.basis_satisfaction",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-abstract-addition\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:axiom/IntervalDomain-convex-carrier\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:axiom/IntervalDomain-hull\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:axiom/IntervalDomain-lattice-operations\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  },
  {
    "id": "urn:csabs:theorem/IntervalDomain-join-spec",
    "type": "Theorem",
    "name": "join-spec",
    "description": "Interval hull join universal property",
    "statement": "γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).",
    "formalStatement": "γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-hull",
      "urn:csabs:law/IntervalDomain-hull-adjunction"
    ],
    "ruleRole": "derived-result",
    "proofSketch": "Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.",
    "source": [
      "urn:csabs:source/interval-cousot-context"
    ],
    "sourceLocator": "Sections 3.4–3.8 and 4.2; derived construction in local Lean module",
    "sourceNote": "Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.",
    "provenanceKind": "derived",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "mathematicalFormulation": "γ(join(I,J)) ⊆ γ(K) iff γ(I) ⊆ γ(K) and γ(J) ⊆ γ(K).",
    "leanFormulation": "∀ (i j k : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.join i j) ⊆ IntervalProofs.gamma k ↔ IntervalProofs.gamma i ⊆ IntervalProofs.gamma k ∧ IntervalProofs.gamma j ⊆ IntervalProofs.gamma k",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.join_spec",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-hull\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\", \"urn:csabs:law/IntervalDomain-hull-adjunction\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  },
  {
    "id": "urn:csabs:theorem/IntervalDomain-meet-exact",
    "type": "Theorem",
    "name": "meet-exact",
    "description": "Interval meet is exact intersection",
    "statement": "γ(meet(I,J)) = γ(I) ∩ γ(J).",
    "formalStatement": "γ(meet(I,J)) = γ(I) ∩ γ(J).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-lattice-operations"
    ],
    "ruleRole": "derived-result",
    "proofSketch": "Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.",
    "source": [
      "urn:csabs:source/interval-cousot-context"
    ],
    "sourceLocator": "Sections 3.4–3.8 and 4.2; derived construction in local Lean module",
    "sourceNote": "Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.",
    "provenanceKind": "derived",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "mathematicalFormulation": "γ(meet(I,J)) = γ(I) ∩ γ(J).",
    "leanFormulation": "∀ (i j : IntervalProofs.Interval), IntervalProofs.gamma (IntervalProofs.meet i j) = IntervalProofs.gamma i ∩ IntervalProofs.gamma j",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.meet_exact",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-lattice-operations\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  },
  {
    "id": "urn:csabs:theorem/IntervalDomain-guard-exact",
    "type": "Theorem",
    "name": "guard-exact",
    "description": "Integer half-line guard exactness",
    "statement": "x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).",
    "formalStatement": "x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).",
    "assumptions": [
      "Exact unbounded integers with extensional set equality; infinite endpoints are bounds, not integer values. All empty encodings are the single ⊥; ⊤=ℤ. Singleton and one-sided unbounded intervals are valid. Join is convex hull, not generally set union; meet is intersection. Arithmetic here is mathematical integer addition with no overflow or rounding. Machine wrapping, poison, NaN and floating-point rounding need separate models. This extends rather than specializes ClosedInterval, whose carrier excludes emptiness and unboundedness. Infinite ascending chains exist."
    ],
    "appliesTo": [
      "urn:csabs:concept/IntervalDomain"
    ],
    "dependsOn": [
      "urn:csabs:axiom/IntervalDomain-convex-carrier"
    ],
    "ruleRole": "derived-result",
    "proofSketch": "Use convexity of intersections and the universal property of the intersection of containing intervals; guards are exact intersections. See the compiled declaration and its explicit expected proposition.",
    "source": [
      "urn:csabs:source/interval-cousot-context"
    ],
    "sourceLocator": "Sections 3.4–3.8 and 4.2; derived construction in local Lean module",
    "sourceNote": "Derived for the catalog integer-convex-set profile. The cited page supplies semantic approximation and interval context; the exact construction and derivation are supplied here.",
    "provenanceKind": "derived",
    "reviewStatus": "Registered Lean witness with explicit expected type; fresh compiler evidence is required.",
    "mathematicalFormulation": "x ∈ γ(guard(I,k,b)) iff x ∈ γ(I) and (x ≤ k if b is true, k < x otherwise).",
    "leanFormulation": "∀ (i : IntervalProofs.Interval) (k x : Int) (yes : Bool), x ∈ IntervalProofs.gamma (IntervalProofs.guard i k yes) ↔ x ∈ IntervalProofs.gamma i ∧ (if yes then x ≤ k else k < x)",
    "formulationSource": "urn:csabs:source/local-lean-IntervalDomain",
    "formulationLocator": "IntervalProofs.guard_exact",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order-convex subsets of Int with extensional equality; gamma is identity, hull intersects all containing intervals, join is hull of union, meet is intersection, addition is hull of pairwise sums, and guards intersect integer half-lines.",
    "leanModelLimitations": "No CompleteLattice typeclass instance, executable endpoint hull, widening, verified solver, termination or Python refinement. Semantic hull and lifted addition are set constructions.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/IntervalDomain-convex-carrier\": \"Constructed in the concrete convex-subset model; the cited defining condition is proved by the local definitions and convexity, not introduced as a global Lean axiom.\"}"
  }
]
```
<!-- graph-record:end -->
