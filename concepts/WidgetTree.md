# Finite ordered widget composition tree

A finite nonempty rooted composition of widget descriptor occurrences with ordered children. Descriptors and equal subtrees may repeat; equality is structural.

**Notation:** Widget(W)=μT.W×List(T)

**Stable ID:** `urn:csabs:concept/WidgetTree`

**Categories:** Behavior and transition systems → User interface design, Data structures → Tree structures

**Kind:** Abstract data type

**Specializes:** [Finite ordered rose tree](RoseTree.md)

**Related concepts:** [Pure model–view–update UI kernel](ModelViewUpdate.md), [UI layout box with nonnegative spacing](UILayoutBox.md)

**Synonyms:** UI composition tree; Ordered widget occurrence tree

## Backlinks

- [Pure model–view–update UI kernel](ModelViewUpdate.md) — `relatedConcept`
- [UI layout box with nonnegative spacing](UILayoutBox.md) — `relatedConcept`

## Mathematical formulation

Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.

**Lean formulation** (in its source module context):

```lean
abbrev WidgetTree (W : Type u) := RoseTree W
```

**Source:** [`Catalog.WidgetTree`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** WidgetTree W abbreviates the existing inductive RoseTree W. Constructor, root and children retain their parent definitions; equality is structural.

**Limits:** Structural descriptor occurrences only. No DOM identity, layout, traversal API, events, rendering or mutable graph proof.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.

**basisKind:** extensional-structural-definition

**basisScope:** Immutable finite nonempty trees; leaves have no children. Empty descriptor type gives no trees. Occurrences are positions, not object identities; no sharing, cycles, DOM mutation, shadow trees, styling, event propagation or rendering semantics.

**specializationNote:** Instantiate parent labels with widget descriptors W; retain node, root, ordered child list and structural equality unchanged. This UI profile adds interpretation, not extra algebraic laws or DOM object identity.

**reviewStatus:** Sourced profile reviewed; concrete model-satisfaction witness registered separately.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-WidgetTree-node"></a>

### node

`urn:csabs:op/WidgetTree-node`

**signature:** W × List(Widget(W)) → Widget(W)

**description:** Total constructor; repeated labels and equal child values remain separate occurrences.

<a id="node-urn-csabs-op-WidgetTree-root"></a>

### root

`urn:csabs:op/WidgetTree-root`

**signature:** Widget(W) → W

**description:** Total descriptor at the root.

<a id="node-urn-csabs-op-WidgetTree-children"></a>

### children

`urn:csabs:op/WidgetTree-children`

**signature:** Widget(W) → List(Widget(W))

**description:** Total ordered finite list, empty at a leaf.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-WidgetTree-basis"></a>

### Finite constructor and observation rules

`urn:csabs:axiom/WidgetTree-basis`

**statement:** Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.

**formalStatement:** Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.

**assumptions:** Finite least datatype; structural equality on descriptor-labelled trees.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [WHATWG DOM Standard, Trees](https://dom.spec.whatwg.org/#trees); accessedOn: 2026-12-02; sourceRole: consulted-tree-primitives-for-adaptation; Local finite rose-tree datatype used for widget occurrences; path: lean/Catalog/StructuredData.lean; accessedOn: 2026-12-02; sourceRole: consulted-inductive-model-source

**sourceLocator:** DOM §1.1 Trees; Catalog.RoseTree, RoseTree.root, RoseTree.children

**sourceNote:** Adaptation to immutable descriptor-labelled ordered occurrences; excludes DOM identity and mutation.

**provenanceKind:** adapted

**ruleRole:** defining-constraint

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-WidgetTree-model-satisfaction"></a>

### Widget occurrence model satisfies constructors

`urn:csabs:theorem/WidgetTree-model-satisfaction`

**statement:** The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.

**formalStatement:** The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [WHATWG DOM Standard, Trees](https://dom.spec.whatwg.org/#trees); accessedOn: 2026-12-02; sourceRole: consulted-tree-primitives-for-adaptation; Local finite rose-tree datatype used for widget occurrences; path: lean/Catalog/StructuredData.lean; accessedOn: 2026-12-02; sourceRole: consulted-inductive-model-source; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** Catalog.widget_basis; Catalog.RoseTree

**sourceNote:** Derived satisfaction for the immutable occurrence adaptation, not DOM conformance.

**provenanceKind:** derived

**dependsOn:** [Finite constructor and observation rules](WidgetTree.md#node-urn-csabs-axiom-WidgetTree-basis)

#### Mathematical formulation

The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.

**Lean formulation** (in its source module context):

```lean
∀ {W : Type u}, (∀ (w : W) cs, (Catalog.RoseTree.node w cs).root = w) ∧
    (∀ (w : W) cs, (Catalog.RoseTree.node w cs).children = cs) ∧
    (∀ t : Catalog.WidgetTree W, Catalog.RoseTree.node t.root t.children = t) ∧
    (∀ (w z : W) cs ds, Catalog.RoseTree.node w cs = Catalog.RoseTree.node z ds ↔ w = z ∧ cs = ds)
```

**Source:** [`Catalog.widget_basis`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** Widget descriptors become RoseTree labels; constructor equations by reduction/cases and datatype injectivity.

**Limits:** Structural descriptor occurrences only. No DOM identity, layout, traversal API, events, rendering or mutable graph proof.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/WidgetTree-basis": "All four displayed constructor/observation equations are proved; finite least-datatype carrier supplied by RoseTree."
}
```

## Concept provenance

- [WHATWG DOM Standard, Trees](https://dom.spec.whatwg.org/#trees); accessedOn: 2026-12-02; sourceRole: consulted-tree-primitives-for-adaptation
- Local finite rose-tree datatype used for widget occurrences; path: lean/Catalog/StructuredData.lean; accessedOn: 2026-12-02; sourceRole: consulted-inductive-model-source

**sourceLocator:** DOM §1.1 Trees; Catalog.RoseTree, RoseTree.root, RoseTree.children

**sourceNote:** Adaptation to immutable descriptor-labelled ordered occurrences; excludes DOM identity and mutation.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/WidgetTree",
    "type": "Concept",
    "shortForm": "WidgetTree",
    "fullName": "Finite ordered widget composition tree",
    "definition": "A finite nonempty rooted composition of widget descriptor occurrences with ordered children. Descriptors and equal subtrees may repeat; equality is structural.",
    "notation": "Widget(W)=μT.W×List(T)",
    "synonyms": [
      "UI composition tree",
      "Ordered widget occurrence tree"
    ],
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/tree-structures"
    ],
    "kind": "urn:csabs:kind/abstract-data-type",
    "axiomBasis": "Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Immutable finite nonempty trees; leaves have no children. Empty descriptor type gives no trees. Occurrences are positions, not object identities; no sharing, cycles, DOM mutation, shadow trees, styling, event propagation or rendering semantics.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced profile reviewed; concrete model-satisfaction witness registered separately.",
    "hasOperation": [
      "urn:csabs:op/WidgetTree-node",
      "urn:csabs:op/WidgetTree-root",
      "urn:csabs:op/WidgetTree-children"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/WidgetTree-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/WidgetTree-model-satisfaction"
    ],
    "mathematicalFormulation": "Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.",
    "source": [
      "urn:csabs:source/dom-trees-ui-2026-12-02",
      "urn:csabs:source/ui-widget-inductive-model"
    ],
    "sourceLocator": "DOM §1.1 Trees; Catalog.RoseTree, RoseTree.root, RoseTree.children",
    "sourceNote": "Adaptation to immutable descriptor-labelled ordered occurrences; excludes DOM identity and mutation.",
    "provenanceKind": "adapted",
    "specializationOf": [
      "urn:csabs:concept/RoseTree"
    ],
    "specializationNote": "Instantiate parent labels with widget descriptors W; retain node, root, ordered child list and structural equality unchanged. This UI profile adds interpretation, not extra algebraic laws or DOM object identity.",
    "relatedConcept": [
      "urn:csabs:concept/ModelViewUpdate",
      "urn:csabs:concept/UILayoutBox"
    ],
    "leanFormulation": "abbrev WidgetTree (W : Type u) := RoseTree W",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.WidgetTree",
    "formulationScope": "model",
    "leanModelMapping": "WidgetTree W abbreviates the existing inductive RoseTree W. Constructor, root and children retain their parent definitions; equality is structural.",
    "leanModelLimitations": "Structural descriptor occurrences only. No DOM identity, layout, traversal API, events, rendering or mutable graph proof."
  },
  {
    "id": "urn:csabs:op/WidgetTree-node",
    "type": "Operation",
    "name": "node",
    "signature": "W × List(Widget(W)) → Widget(W)",
    "description": "Total constructor; repeated labels and equal child values remain separate occurrences.",
    "concept": "urn:csabs:concept/WidgetTree"
  },
  {
    "id": "urn:csabs:op/WidgetTree-root",
    "type": "Operation",
    "name": "root",
    "signature": "Widget(W) → W",
    "description": "Total descriptor at the root.",
    "concept": "urn:csabs:concept/WidgetTree"
  },
  {
    "id": "urn:csabs:op/WidgetTree-children",
    "type": "Operation",
    "name": "children",
    "signature": "Widget(W) → List(Widget(W))",
    "description": "Total ordered finite list, empty at a leaf.",
    "concept": "urn:csabs:concept/WidgetTree"
  },
  {
    "id": "urn:csabs:axiom/WidgetTree-basis",
    "type": "Axiom",
    "name": "Finite constructor and observation rules",
    "statement": "Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.",
    "formalStatement": "Widget(W) is the least finite datatype node:W×List(Widget(W))→Widget(W). root(node(w,cs))=w; children(node(w,cs))=cs; node(root(t),children(t))=t; node(w,cs)=node(z,ds) iff w=z and cs=ds.",
    "assumptions": "Finite least datatype; structural equality on descriptor-labelled trees.",
    "appliesTo": [
      "urn:csabs:concept/WidgetTree"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/dom-trees-ui-2026-12-02",
      "urn:csabs:source/ui-widget-inductive-model"
    ],
    "sourceLocator": "DOM §1.1 Trees; Catalog.RoseTree, RoseTree.root, RoseTree.children",
    "sourceNote": "Adaptation to immutable descriptor-labelled ordered occurrences; excludes DOM identity and mutation.",
    "provenanceKind": "adapted",
    "ruleRole": "defining-constraint"
  },
  {
    "id": "urn:csabs:theorem/WidgetTree-model-satisfaction",
    "type": "Theorem",
    "name": "Widget occurrence model satisfies constructors",
    "statement": "The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.",
    "formalStatement": "The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/WidgetTree"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/dom-trees-ui-2026-12-02",
      "urn:csabs:source/ui-widget-inductive-model",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "Catalog.widget_basis; Catalog.RoseTree",
    "sourceNote": "Derived satisfaction for the immutable occurrence adaptation, not DOM conformance.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/WidgetTree-basis"
    ],
    "mathematicalFormulation": "The finite RoseTree interpretation satisfies root/children beta equations, eta reconstruction and constructor injectivity.",
    "leanFormulation": "∀ {W : Type u}, (∀ (w : W) cs, (Catalog.RoseTree.node w cs).root = w) ∧\n    (∀ (w : W) cs, (Catalog.RoseTree.node w cs).children = cs) ∧\n    (∀ t : Catalog.WidgetTree W, Catalog.RoseTree.node t.root t.children = t) ∧\n    (∀ (w z : W) cs ds, Catalog.RoseTree.node w cs = Catalog.RoseTree.node z ds ↔ w = z ∧ cs = ds)",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.widget_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Widget descriptors become RoseTree labels; constructor equations by reduction/cases and datatype injectivity.",
    "leanModelLimitations": "Structural descriptor occurrences only. No DOM identity, layout, traversal API, events, rendering or mutable graph proof.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/WidgetTree-basis\": \"All four displayed constructor/observation equations are proved; finite least-datatype carrier supplied by RoseTree.\"}"
  }
]
```
<!-- graph-record:end -->
