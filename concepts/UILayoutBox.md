# UI layout box with nonnegative spacing

An axis-aligned box-size model with independent horizontal and vertical content, padding, border and margin extents, all exact nonnegative real values.

**Notation:** Box=Axis×Axis; Axis=(c,p₋,p₊,b₋,b₊,m₋,m₊)∈(ℝ≥0)⁷

**Stable ID:** `urn:csabs:concept/UILayoutBox`

**Categories:** Behavior and transition systems → User interface design, Geometry and manifolds

**Kind:** semantic-model

**Related concepts:** [Finite ordered widget composition tree](WidgetTree.md)

**Synonyms:** Nonnegative UI box model; Resolved UI box extents

## Backlinks

- [Finite ordered widget composition tree](WidgetTree.md) — `relatedConcept`

## Mathematical formulation

Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.

**Lean formulation** (in its source module context):

```lean
structure UILayoutBox where
  horizontal : UIBoxAxis
  vertical : UIBoxAxis
```

**Source:** [`Catalog.UILayoutBox`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** model

**Interpretation:** A box has horizontal and vertical UIBoxAxis; each of seven fields is NNReal. Derived size functions are exact successive sums.

**Limits:** Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.

**basisKind:** extensional-structural-definition

**basisScope:** Resolved exact sizes only, zero allowed. Nonnegative margins are an explicit restricted profile. No position, negative margins, margin collapse, percentages, auto sizes, fragmentation, box-sizing algorithm, flex/grid, pixel rounding or overflow model.

**reviewStatus:** Sourced profile reviewed; concrete model-satisfaction witness registered separately.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-op-UILayoutBox-box"></a>

### box

`urn:csabs:op/UILayoutBox-box`

**signature:** Axis × Axis → Box

**description:** Construct from horizontal and vertical axis records of seven nonnegative values each.

<a id="node-urn-csabs-op-UILayoutBox-axes"></a>

### axes

`urn:csabs:op/UILayoutBox-axes`

**signature:** Box → Axis × Axis

**description:** Project horizontal and vertical extents; equality is componentwise exact equality.

<a id="node-urn-csabs-op-UILayoutBox-paddingSize"></a>

### paddingSize

`urn:csabs:op/UILayoutBox-paddingSize`

**signature:** Axis → ℝ≥0

**description:** Content plus both paddings; applies to either width or height.

<a id="node-urn-csabs-op-UILayoutBox-borderSize"></a>

### borderSize

`urn:csabs:op/UILayoutBox-borderSize`

**signature:** Axis → ℝ≥0

**description:** Padding size plus both borders.

<a id="node-urn-csabs-op-UILayoutBox-outerSize"></a>

### outerSize

`urn:csabs:op/UILayoutBox-outerSize`

**signature:** Axis → ℝ≥0

**description:** Border size plus both margins.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-UILayoutBox-basis"></a>

### Independent axis layer sums

`urn:csabs:axiom/UILayoutBox-basis`

**statement:** Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.

**formalStatement:** Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.

**assumptions:** All fourteen primitive box dimensions are nonnegative exact real numbers.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [W3C CSS Box Model Module Level 3, Recommendation 11 April 2024](https://www.w3.org/TR/2024/REC-css-box-3-20240411/); accessedOn: 2026-12-02; sourceRole: consulted-box-layer-reference; Mathlib nonnegative real numbers, pinned definitions; citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; NNReal subtype and ordered additive structure; Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Basic/NNReal/Defs.lean; accessedOn: 2026-12-02; sourceRole: consulted-exact-size-carrier-reference

**sourceLocator:** CSS Box §2 and §2.1; NNReal definition

**sourceNote:** Adapts resolved box layers to independent axes, restricting margins to nonnegative values; CSS permits negative margins.

**provenanceKind:** adapted

**ruleRole:** defining-constraint

## Laws

No entries recorded. This does not assert absence of mathematical facts.

## Theorems

<a id="node-urn-csabs-theorem-UILayoutBox-model-satisfaction"></a>

### Nonnegative axis model satisfies box sums

`urn:csabs:theorem/UILayoutBox-model-satisfaction`

**statement:** Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.

**formalStatement:** Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [W3C CSS Box Model Module Level 3, Recommendation 11 April 2024](https://www.w3.org/TR/2024/REC-css-box-3-20240411/); accessedOn: 2026-12-02; sourceRole: consulted-box-layer-reference; Mathlib nonnegative real numbers, pinned definitions; citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; NNReal subtype and ordered additive structure; Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Basic/NNReal/Defs.lean; accessedOn: 2026-12-02; sourceRole: consulted-exact-size-carrier-reference; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** CSS Box §2.1; Catalog.ui_box_basis, Catalog.ui_box_nested

**sourceNote:** Derives successive size inequalities under the explicit nonnegative-margin restriction.

**provenanceKind:** derived

**dependsOn:** [Independent axis layer sums](UILayoutBox.md#node-urn-csabs-axiom-UILayoutBox-basis)

#### Mathematical formulation

Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.

**Lean formulation** (in its source module context):

```lean
∀ (a : Catalog.UIBoxAxis), a.paddingSize = a.content + a.padBefore + a.padAfter ∧
    a.borderSize = a.paddingSize + a.borderBefore + a.borderAfter ∧
    a.outerSize = a.borderSize + a.marginBefore + a.marginAfter
```

**Source:** [`Catalog.ui_box_basis`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** Each primitive field is an actual NNReal; each of the three functions is the selected sum, hence equations hold by reduction.

**Limits:** Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/UILayoutBox-basis": "The three layer equations are proved, not assumed; the carrier is a pair of actual seven-field NNReal records."
}
```

<a id="node-urn-csabs-theorem-UILayoutBox-nested-sizes"></a>

### Nested layer sizes

`urn:csabs:theorem/UILayoutBox-nested-sizes`

**statement:** For either axis, c≤paddingSize≤borderSize≤outerSize.

**formalStatement:** For either axis, c≤paddingSize≤borderSize≤outerSize.

**assumptions:** Exactly the concept profile; no additional target-law assumptions.

**reviewStatus:** Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.

**source:** [W3C CSS Box Model Module Level 3, Recommendation 11 April 2024](https://www.w3.org/TR/2024/REC-css-box-3-20240411/); accessedOn: 2026-12-02; sourceRole: consulted-box-layer-reference; Mathlib nonnegative real numbers, pinned definitions; citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; NNReal subtype and ordered additive structure; Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Basic/NNReal/Defs.lean; accessedOn: 2026-12-02; sourceRole: consulted-exact-size-carrier-reference; Local polynomial and UI mathematical models and proof witnesses; path: lean/Catalog/PolynomialUI.lean; accessedOn: 2026-12-02; sourceRole: local-formulation-and-proof-source

**sourceLocator:** CSS Box §2.1; Catalog.ui_box_basis, Catalog.ui_box_nested

**sourceNote:** Derives successive size inequalities under the explicit nonnegative-margin restriction.

**provenanceKind:** derived

**dependsOn:** [Independent axis layer sums](UILayoutBox.md#node-urn-csabs-axiom-UILayoutBox-basis)

#### Mathematical formulation

For either axis, c≤paddingSize≤borderSize≤outerSize.

**Lean formulation** (in its source module context):

```lean
∀ (a : Catalog.UIBoxAxis), a.content ≤ a.paddingSize ∧ a.paddingSize ≤ a.borderSize ∧
    a.borderSize ≤ a.outerSize
```

**Source:** [`Catalog.ui_box_nested`](../lean/Catalog/PolynomialUI.lean); consulted 2026-12-02.

**Scope:** registered-witness-type

**Interpretation:** Order is NNReal order; each stage adds two nonnegative values, so transitivity gives all three inequalities.

**Limits:** Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

**Direct premise mapping:**

```json
{
  "urn:csabs:axiom/UILayoutBox-basis": "Use the three defining sums and NNReal nonnegativity; no positioning or rectangle-containment claim."
}
```

## Concept provenance

- [W3C CSS Box Model Module Level 3, Recommendation 11 April 2024](https://www.w3.org/TR/2024/REC-css-box-3-20240411/); accessedOn: 2026-12-02; sourceRole: consulted-box-layer-reference
- Mathlib nonnegative real numbers, pinned definitions; citation: Mathlib revision 56a005855ea17e0b0958f73ec801ae140b0a1679; NNReal subtype and ordered additive structure; Apache-2.0.; path: lean/.lake/packages/mathlib/Mathlib/Basic/NNReal/Defs.lean; accessedOn: 2026-12-02; sourceRole: consulted-exact-size-carrier-reference

**sourceLocator:** CSS Box §2 and §2.1; NNReal definition

**sourceNote:** Adapts resolved box layers to independent axes, restricting margins to nonnegative values; CSS permits negative margins.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/UILayoutBox",
    "type": "Concept",
    "shortForm": "UILayoutBox",
    "fullName": "UI layout box with nonnegative spacing",
    "definition": "An axis-aligned box-size model with independent horizontal and vertical content, padding, border and margin extents, all exact nonnegative real values.",
    "notation": "Box=Axis×Axis; Axis=(c,p₋,p₊,b₋,b₊,m₋,m₊)∈(ℝ≥0)⁷",
    "synonyms": [
      "Nonnegative UI box model",
      "Resolved UI box extents"
    ],
    "category": [
      "urn:csabs:category/user-interface",
      "urn:csabs:category/geometry"
    ],
    "kind": "urn:csabs:kind/semantic-model",
    "axiomBasis": "Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.",
    "basisKind": "extensional-structural-definition",
    "basisScope": "Resolved exact sizes only, zero allowed. Nonnegative margins are an explicit restricted profile. No position, negative margins, margin collapse, percentages, auto sizes, fragmentation, box-sizing algorithm, flex/grid, pixel rounding or overflow model.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Sourced profile reviewed; concrete model-satisfaction witness registered separately.",
    "hasOperation": [
      "urn:csabs:op/UILayoutBox-box",
      "urn:csabs:op/UILayoutBox-axes",
      "urn:csabs:op/UILayoutBox-paddingSize",
      "urn:csabs:op/UILayoutBox-borderSize",
      "urn:csabs:op/UILayoutBox-outerSize"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/UILayoutBox-basis"
    ],
    "hasLaw": [],
    "hasTheorem": [
      "urn:csabs:theorem/UILayoutBox-model-satisfaction",
      "urn:csabs:theorem/UILayoutBox-nested-sizes"
    ],
    "mathematicalFormulation": "Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.",
    "source": [
      "urn:csabs:source/css-box-ui-2024-rec",
      "urn:csabs:source/ui-nonnegative-real-mathlib"
    ],
    "sourceLocator": "CSS Box §2 and §2.1; NNReal definition",
    "sourceNote": "Adapts resolved box layers to independent axes, restricting margins to nonnegative values; CSS permits negative margins.",
    "provenanceKind": "adapted",
    "relatedConcept": [
      "urn:csabs:concept/WidgetTree"
    ],
    "leanFormulation": "structure UILayoutBox where\n  horizontal : UIBoxAxis\n  vertical : UIBoxAxis",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.UILayoutBox",
    "formulationScope": "model",
    "leanModelMapping": "A box has horizontal and vertical UIBoxAxis; each of seven fields is NNReal. Derived size functions are exact successive sums.",
    "leanModelLimitations": "Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees."
  },
  {
    "id": "urn:csabs:op/UILayoutBox-box",
    "type": "Operation",
    "name": "box",
    "signature": "Axis × Axis → Box",
    "description": "Construct from horizontal and vertical axis records of seven nonnegative values each.",
    "concept": "urn:csabs:concept/UILayoutBox"
  },
  {
    "id": "urn:csabs:op/UILayoutBox-axes",
    "type": "Operation",
    "name": "axes",
    "signature": "Box → Axis × Axis",
    "description": "Project horizontal and vertical extents; equality is componentwise exact equality.",
    "concept": "urn:csabs:concept/UILayoutBox"
  },
  {
    "id": "urn:csabs:op/UILayoutBox-paddingSize",
    "type": "Operation",
    "name": "paddingSize",
    "signature": "Axis → ℝ≥0",
    "description": "Content plus both paddings; applies to either width or height.",
    "concept": "urn:csabs:concept/UILayoutBox"
  },
  {
    "id": "urn:csabs:op/UILayoutBox-borderSize",
    "type": "Operation",
    "name": "borderSize",
    "signature": "Axis → ℝ≥0",
    "description": "Padding size plus both borders.",
    "concept": "urn:csabs:concept/UILayoutBox"
  },
  {
    "id": "urn:csabs:op/UILayoutBox-outerSize",
    "type": "Operation",
    "name": "outerSize",
    "signature": "Axis → ℝ≥0",
    "description": "Border size plus both margins.",
    "concept": "urn:csabs:concept/UILayoutBox"
  },
  {
    "id": "urn:csabs:axiom/UILayoutBox-basis",
    "type": "Axiom",
    "name": "Independent axis layer sums",
    "statement": "Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.",
    "formalStatement": "Each axis has c,p₋,p₊,b₋,b₊,m₋,m₊∈ℝ≥0. paddingSize=c+p₋+p₊; borderSize=paddingSize+b₋+b₊; outerSize=borderSize+m₋+m₊. A box is an ordered pair of horizontal and vertical axes.",
    "assumptions": "All fourteen primitive box dimensions are nonnegative exact real numbers.",
    "appliesTo": [
      "urn:csabs:concept/UILayoutBox"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/css-box-ui-2024-rec",
      "urn:csabs:source/ui-nonnegative-real-mathlib"
    ],
    "sourceLocator": "CSS Box §2 and §2.1; NNReal definition",
    "sourceNote": "Adapts resolved box layers to independent axes, restricting margins to nonnegative values; CSS permits negative margins.",
    "provenanceKind": "adapted",
    "ruleRole": "defining-constraint"
  },
  {
    "id": "urn:csabs:theorem/UILayoutBox-model-satisfaction",
    "type": "Theorem",
    "name": "Nonnegative axis model satisfies box sums",
    "statement": "Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.",
    "formalStatement": "Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/UILayoutBox"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/css-box-ui-2024-rec",
      "urn:csabs:source/ui-nonnegative-real-mathlib",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "CSS Box §2.1; Catalog.ui_box_basis, Catalog.ui_box_nested",
    "sourceNote": "Derives successive size inequalities under the explicit nonnegative-margin restriction.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/UILayoutBox-basis"
    ],
    "mathematicalFormulation": "Every UIBoxAxis satisfies the three selected layer-sum equations; a UILayoutBox supplies two such axes.",
    "leanFormulation": "∀ (a : Catalog.UIBoxAxis), a.paddingSize = a.content + a.padBefore + a.padAfter ∧\n    a.borderSize = a.paddingSize + a.borderBefore + a.borderAfter ∧\n    a.outerSize = a.borderSize + a.marginBefore + a.marginAfter",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.ui_box_basis",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Each primitive field is an actual NNReal; each of the three functions is the selected sum, hence equations hold by reduction.",
    "leanModelLimitations": "Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/UILayoutBox-basis\": \"The three layer equations are proved, not assumed; the carrier is a pair of actual seven-field NNReal records.\"}"
  },
  {
    "id": "urn:csabs:theorem/UILayoutBox-nested-sizes",
    "type": "Theorem",
    "name": "Nested layer sizes",
    "statement": "For either axis, c≤paddingSize≤borderSize≤outerSize.",
    "formalStatement": "For either axis, c≤paddingSize≤borderSize≤outerSize.",
    "assumptions": "Exactly the concept profile; no additional target-law assumptions.",
    "appliesTo": [
      "urn:csabs:concept/UILayoutBox"
    ],
    "reviewStatus": "Editorial correspondence reviewed; see separately registered compiled witness for proof evidence.",
    "source": [
      "urn:csabs:source/css-box-ui-2024-rec",
      "urn:csabs:source/ui-nonnegative-real-mathlib",
      "urn:csabs:source/polynomial-ui-lean-formulations"
    ],
    "sourceLocator": "CSS Box §2.1; Catalog.ui_box_basis, Catalog.ui_box_nested",
    "sourceNote": "Derives successive size inequalities under the explicit nonnegative-margin restriction.",
    "provenanceKind": "derived",
    "dependsOn": [
      "urn:csabs:axiom/UILayoutBox-basis"
    ],
    "mathematicalFormulation": "For either axis, c≤paddingSize≤borderSize≤outerSize.",
    "leanFormulation": "∀ (a : Catalog.UIBoxAxis), a.content ≤ a.paddingSize ∧ a.paddingSize ≤ a.borderSize ∧\n    a.borderSize ≤ a.outerSize",
    "formulationSource": "urn:csabs:source/polynomial-ui-lean-formulations",
    "formulationLocator": "Catalog.ui_box_nested",
    "formulationScope": "registered-witness-type",
    "leanModelMapping": "Order is NNReal order; each stage adds two nonnegative values, so transitivity gives all three inequalities.",
    "leanModelLimitations": "Exact nonnegative used-size profile only; no negative margins, positioning, margin collapse, browser algorithm or rounding guarantees.",
    "leanPremiseMapping": "{\"urn:csabs:axiom/UILayoutBox-basis\": \"Use the three defining sums and NNReal nonnegativity; no positioning or rectangle-containment claim.\"}"
  }
]
```
<!-- graph-record:end -->
