# First-order formula syntax with named variables

Finite raw first-order formulas over a single-sorted signature, using the existing term algebra for terms and named quantifier binders. Free variables and capture-free substitution are syntactic interfaces.

**Notation:** t∈T_F(V); φ ::= R(t₁,…,tₙ) | t=u | ⊥ | ¬φ | φ∧ψ | ∀x φ; ∃x φ:=¬∀x¬φ

**Stable ID:** `urn:csabs:concept/FirstOrderFormula`

**Categories:** Logic and proof

**Kind:** Abstract data type

**Prerequisites:** [Single-sorted first-order signature](FirstOrderSignature.md), [Free ranked term algebra with variables](TermAlgebra.md)

**Related concepts:** [Finite propositional formula syntax](PropositionalFormula.md), [Predicate Logic](PredicateLogic.md)

**Synonyms:** First-order logical formula syntax

## Backlinks

- [Classical first-order natural deduction with equality](FirstOrderNaturalDeduction.md) — `requiresConcept`
- [Predicate Logic](PredicateLogic.md) — `requiresConcept`

## Mathematical formulation

For arity-indexed Fn,Pred and named variables in ℕ, terms are var(x) or app(f,t₁,…,t\_n); formulas are atom(p,t₁,…,t\_n), t=u, ⊥, ¬φ, φ∧ψ or ∀x.φ. Equality retains binder names. Substitution φ[t/x] requires the free-for predicate to exclude capture; no alpha quotient is imposed.

**Lean formulation** (in its source module context):

```lean
inductive NamedFirstOrderFormula (Fn : Nat → Type u) (Pred : Nat → Type v) where
  | atom (n : Nat) : Pred n → (Fin n → FirstOrderTerm Fn) → NamedFirstOrderFormula Fn Pred
  | equal : FirstOrderTerm Fn → FirstOrderTerm Fn → NamedFirstOrderFormula Fn Pred
  | bottom : NamedFirstOrderFormula Fn Pred
  | neg : NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred
  | conj : NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred
  | all : Nat → NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred
```

**Source:** [`Catalog.NamedFirstOrderFormula`](../lean/Catalog/LogicSyntax.lean); consulted 2026-11-12.

**Scope:** model

**Interpretation:** Nat names provide the countably infinite variable supply. Arity-indexed Fn/Pred instantiate the signature; terms reuse FirstOrderTerm, a ranked term algebra. Raw named binders preserve syntactic identity. freeVariables and term variables are Set-valued supports (finite by syntax, without a registered finiteness witness). Public substitute requires freeFor; rawSubstitute alone has no capture-free contract.

**Limits:** Compiled carrier and selected interface only. No new graph law or metatheorem is registered as a proof witness. In particular substitution-support, semantic correspondence, soundness, completeness, compactness and normal-form existence are editorial claims here; grammar/rule declarations do not prove them.

Read with the linked module’s imports, namespaces, universes and section variables. Proof status requires a fresh Lean verification report; this formulation does not close historical bibliographic source gaps.

## Interface and scope

**axiomBasis:** Free finite relation/equality/⊥/¬/∧/∀ syntax with named binders; structural induction; recursive free-variable support; substitution defined only for terms free for the substituted name.

**basisKind:** inductive-definition

**basisScope:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.

**verificationObligation:** Distinguish raw syntactic equality, alpha equivalence, semantic equivalence and derivability. Retrieve explicitly linked premises; prerequisite links do not inherit axioms.; Lean model bindings may expose only a partial interface; consult their limitations.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**coverageStatus:** basis-reviewed

## Operations

<a id="node-urn-csabs-operation-FirstOrderFormula-construct"></a>

### construct

`urn:csabs:operation/FirstOrderFormula-construct`

**signature:** rel:R_n×Termⁿ→Form; equal:Term²→Form; bottom:1→Form; neg:Form→Form; conj:Form²→Form; all:V×Form→Form

**description:** Constructs a well-formed formula; relation applications require exactly their declared arity.

**precondition:** Inputs belong to the indicated carriers.

**totality:** Total on the stated domain.

**outcome:** Constructs a well-formed formula; relation applications require exactly their declared arity.

<a id="node-urn-csabs-operation-FirstOrderFormula-free-variables"></a>

### free-variables

`urn:csabs:operation/FirstOrderFormula-free-variables`

**signature:** FV:Form→FiniteSet(V); vars:Term→FiniteSet(V)

**description:** Returns variables occurring freely in formulas or occurring in binder-free terms.

**precondition:** Inputs belong to the indicated carriers.

**totality:** Total on the stated domain.

**outcome:** Returns variables occurring freely in formulas or occurring in binder-free terms.

<a id="node-urn-csabs-operation-FirstOrderFormula-substitute"></a>

### substitute

`urn:csabs:operation/FirstOrderFormula-substitute`

**signature:** subTerm:Term×Term×V→Term; subFormula:Form×Term×V⇀Form

**description:** Replaces free x occurrences by t, stopping below a binder for x. Terms reuse TermAlgebra with variables V and function symbols F.

**precondition:** For subFormula, t is free for x in φ: no free x occurrence lies under a binder for a variable of t.

**totality:** subTerm is total; subFormula is defined exactly on the stated free-for domain. No binder renaming is implicit.

**outcome:** Replaces free x occurrences by t, stopping below a binder for x. Terms reuse TermAlgebra with variables V and function symbols F.

## Axioms and defining rules

<a id="node-urn-csabs-axiom-FirstOrderFormula-free-syntax"></a>

### free-syntax

`urn:csabs:axiom/FirstOrderFormula-free-syntax`

**statement:** Finite formulas have disjoint, injective primitive constructors and structural induction.

**formalStatement:** Form is the least set generated by the displayed grammar; constructor forms are disjoint and injective; a property true of atomic/equality/bottom forms and preserved by negation, conjunction and each ∀x holds for all formulas.

**assumptions:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**notationLanguage:** informal mathematical Unicode

**ruleRole:** defining-rule

**source:** [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §2.3 Definition 2.5, Lemma 2.8; §2.4 Proposition 2.13

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-FirstOrderFormula-free-variables"></a>

### free-variables

`urn:csabs:axiom/FirstOrderFormula-free-variables`

**statement:** Quantifiers remove exactly their bound name from free support.

**formalStatement:** vars(x)={x}; vars(f(ts))=⋃i vars(ts_i); FV(R(ts))=⋃i vars(ts_i); FV(t=u)=vars(t)∪vars(u); FV(⊥)=∅; FV(¬φ)=FV(φ); FV(φ∧ψ)=FV(φ)∪FV(ψ); FV(∀x φ)=FV(φ)∖{x}.

**assumptions:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**notationLanguage:** informal mathematical Unicode

**ruleRole:** defining-rule

**source:** [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §2.8 Definitions 2.32–2.36

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** adapted

<a id="node-urn-csabs-axiom-FirstOrderFormula-substitution"></a>

### substitution

`urn:csabs:axiom/FirstOrderFormula-substitution`

**statement:** Capture-free substitution acts recursively and respects shadowing.

**formalStatement:** x[t/x]=t; y[t/x]=y if y≠x; f(ss)[t/x]=f(ss[t/x]); atomic arguments substitute termwise; ⊥[t/x]=⊥; (¬φ)[t/x]=¬φ[t/x]; (φ∧ψ)[t/x]=φ[t/x]∧ψ[t/x]; (∀x φ)[t/x]=∀x φ; (∀y φ)[t/x]=∀y(φ[t/x]) for y≠x, provided t is free for x in ∀y φ.

**assumptions:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**notationLanguage:** informal mathematical Unicode

**ruleRole:** defining-rule

**source:** [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §2.9 Definitions 2.37–2.40

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** adapted

## Laws

<a id="node-urn-csabs-law-FirstOrderFormula-vacuous-substitution"></a>

### vacuous-substitution

`urn:csabs:law/FirstOrderFormula-vacuous-substitution`

**statement:** Substitution for a name absent from free support changes nothing.

**formalStatement:** x∉FV(φ) ⇒ φ[t/x]=φ (and t is free for x in φ)

**assumptions:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**notationLanguage:** informal mathematical Unicode

**dependsOn:** [free-syntax](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-free-syntax); [free-variables](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-free-variables); [substitution](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-substitution)

**proofSketch:** Induct on the formula. The quantifier for x stops substitution; other quantifiers recurse; atomic cases use term recursion.

**source:** [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §2.9 discussion following Definition 2.40

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** derived

## Theorems

<a id="node-urn-csabs-theorem-FirstOrderFormula-substitution-support"></a>

### substitution-support

`urn:csabs:theorem/FirstOrderFormula-substitution-support`

**statement:** Capture-free substitution has precisely the expected free-variable support.

**formalStatement:** FV(φ[t/x])=(FV(φ)∖{x}) ∪ (vars(t) if x∈FV(φ) else ∅)

**assumptions:** V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.; t is free for x in φ.

**reviewStatus:** Editorial source and mathematical interface review; no compiled proof witness asserted.

**notationLanguage:** informal mathematical Unicode

**dependsOn:** [free-syntax](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-free-syntax); [free-variables](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-free-variables); [substitution](FirstOrderFormula.md#node-urn-csabs-axiom-FirstOrderFormula-substitution); [induction](TermAlgebra.md#node-urn-csabs-axiom-TermAlgebra-induction)

**proofSketch:** First prove the analogous term statement by induction. Then induct on φ. At ∀y with y≠x and x free in its body, the free-for condition excludes y from vars(t), permitting removal of y to commute with the union.

**source:** [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §§2.8–2.9 free variables and substitution

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** derived

## Concept provenance

- [Open Logic Text: First-order Logic (revision 9620cc7, 2026-07-12)](https://builds.openlogicproject.org/content/first-order-logic/first-order-logic.pdf); accessedOn: 2026-11-08; sourceRole: Definitions, inference rules and metatheory; individual records specify exact locators and adaptations.

**sourceLocator:** §2.3 Definitions 2.4–2.6; §§2.8–2.9 Definitions 2.32–2.40

**sourceNote:** Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.

**provenanceKind:** adapted

## Structured record

Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.

<!-- graph-record:start -->
```json
[
  {
    "id": "urn:csabs:concept/FirstOrderFormula",
    "type": "Concept",
    "shortForm": "FirstOrderFormula",
    "fullName": "First-order formula syntax with named variables",
    "category": [
      "urn:csabs:category/logic"
    ],
    "kind": "urn:csabs:kind/abstract-data-type",
    "definition": "Finite raw first-order formulas over a single-sorted signature, using the existing term algebra for terms and named quantifier binders. Free variables and capture-free substitution are syntactic interfaces.",
    "notation": "t∈T_F(V); φ ::= R(t₁,…,tₙ) | t=u | ⊥ | ¬φ | φ∧ψ | ∀x φ; ∃x φ:=¬∀x¬φ",
    "axiomBasis": "Free finite relation/equality/⊥/¬/∧/∀ syntax with named binders; structural induction; recursive free-variable support; substitution defined only for terms free for the substituted name.",
    "basisKind": "inductive-definition",
    "basisScope": "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.",
    "coverageStatus": "basis-reviewed",
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "verificationObligation": [
      "Distinguish raw syntactic equality, alpha equivalence, semantic equivalence and derivability. Retrieve explicitly linked premises; prerequisite links do not inherit axioms.",
      "Lean model bindings may expose only a partial interface; consult their limitations."
    ],
    "requiresConcept": [
      "urn:csabs:concept/FirstOrderSignature",
      "urn:csabs:concept/TermAlgebra"
    ],
    "relatedConcept": [
      "urn:csabs:concept/PropositionalFormula",
      "urn:csabs:concept/PredicateLogic"
    ],
    "hasOperation": [
      "urn:csabs:operation/FirstOrderFormula-construct",
      "urn:csabs:operation/FirstOrderFormula-free-variables",
      "urn:csabs:operation/FirstOrderFormula-substitute"
    ],
    "hasAxiom": [
      "urn:csabs:axiom/FirstOrderFormula-free-syntax",
      "urn:csabs:axiom/FirstOrderFormula-free-variables",
      "urn:csabs:axiom/FirstOrderFormula-substitution"
    ],
    "hasLaw": [
      "urn:csabs:law/FirstOrderFormula-vacuous-substitution"
    ],
    "hasTheorem": [
      "urn:csabs:theorem/FirstOrderFormula-substitution-support"
    ],
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§2.3 Definitions 2.4–2.6; §§2.8–2.9 Definitions 2.32–2.40",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "adapted",
    "leanFormulation": "inductive NamedFirstOrderFormula (Fn : Nat → Type u) (Pred : Nat → Type v) where\n  | atom (n : Nat) : Pred n → (Fin n → FirstOrderTerm Fn) → NamedFirstOrderFormula Fn Pred\n  | equal : FirstOrderTerm Fn → FirstOrderTerm Fn → NamedFirstOrderFormula Fn Pred\n  | bottom : NamedFirstOrderFormula Fn Pred\n  | neg : NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred\n  | conj : NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred\n  | all : Nat → NamedFirstOrderFormula Fn Pred → NamedFirstOrderFormula Fn Pred",
    "formulationSource": "urn:csabs:source/local-lean-LogicSyntax",
    "formulationLocator": "Catalog.NamedFirstOrderFormula",
    "formulationScope": "model",
    "leanModelMapping": "Nat names provide the countably infinite variable supply. Arity-indexed Fn/Pred instantiate the signature; terms reuse FirstOrderTerm, a ranked term algebra. Raw named binders preserve syntactic identity. freeVariables and term variables are Set-valued supports (finite by syntax, without a registered finiteness witness). Public substitute requires freeFor; rawSubstitute alone has no capture-free contract.",
    "leanModelLimitations": "Compiled carrier and selected interface only. No new graph law or metatheorem is registered as a proof witness. In particular substitution-support, semantic correspondence, soundness, completeness, compactness and normal-form existence are editorial claims here; grammar/rule declarations do not prove them.",
    "mathematicalFormulation": "For arity-indexed Fn,Pred and named variables in ℕ, terms are var(x) or app(f,t₁,…,t_n); formulas are atom(p,t₁,…,t_n), t=u, ⊥, ¬φ, φ∧ψ or ∀x.φ. Equality retains binder names. Substitution φ[t/x] requires the free-for predicate to exclude capture; no alpha quotient is imposed.",
    "synonyms": [
      "First-order logical formula syntax"
    ]
  },
  {
    "id": "urn:csabs:operation/FirstOrderFormula-construct",
    "type": "Operation",
    "name": "construct",
    "signature": "rel:R_n×Termⁿ→Form; equal:Term²→Form; bottom:1→Form; neg:Form→Form; conj:Form²→Form; all:V×Form→Form",
    "description": "Constructs a well-formed formula; relation applications require exactly their declared arity.",
    "concept": "urn:csabs:concept/FirstOrderFormula",
    "precondition": "Inputs belong to the indicated carriers.",
    "totality": "Total on the stated domain.",
    "outcome": "Constructs a well-formed formula; relation applications require exactly their declared arity."
  },
  {
    "id": "urn:csabs:operation/FirstOrderFormula-free-variables",
    "type": "Operation",
    "name": "free-variables",
    "signature": "FV:Form→FiniteSet(V); vars:Term→FiniteSet(V)",
    "description": "Returns variables occurring freely in formulas or occurring in binder-free terms.",
    "concept": "urn:csabs:concept/FirstOrderFormula",
    "precondition": "Inputs belong to the indicated carriers.",
    "totality": "Total on the stated domain.",
    "outcome": "Returns variables occurring freely in formulas or occurring in binder-free terms."
  },
  {
    "id": "urn:csabs:operation/FirstOrderFormula-substitute",
    "type": "Operation",
    "name": "substitute",
    "signature": "subTerm:Term×Term×V→Term; subFormula:Form×Term×V⇀Form",
    "description": "Replaces free x occurrences by t, stopping below a binder for x. Terms reuse TermAlgebra with variables V and function symbols F.",
    "concept": "urn:csabs:concept/FirstOrderFormula",
    "precondition": "For subFormula, t is free for x in φ: no free x occurrence lies under a binder for a variable of t.",
    "totality": "subTerm is total; subFormula is defined exactly on the stated free-for domain. No binder renaming is implicit.",
    "outcome": "Replaces free x occurrences by t, stopping below a binder for x. Terms reuse TermAlgebra with variables V and function symbols F."
  },
  {
    "id": "urn:csabs:axiom/FirstOrderFormula-free-syntax",
    "type": "Axiom",
    "name": "free-syntax",
    "statement": "Finite formulas have disjoint, injective primitive constructors and structural induction.",
    "formalStatement": "Form is the least set generated by the displayed grammar; constructor forms are disjoint and injective; a property true of atomic/equality/bottom forms and preserved by negation, conjunction and each ∀x holds for all formulas.",
    "assumptions": [
      "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅."
    ],
    "appliesTo": [
      "urn:csabs:concept/FirstOrderFormula"
    ],
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "notationLanguage": "informal mathematical Unicode",
    "ruleRole": "defining-rule",
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§2.3 Definition 2.5, Lemma 2.8; §2.4 Proposition 2.13",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/FirstOrderFormula-free-variables",
    "type": "Axiom",
    "name": "free-variables",
    "statement": "Quantifiers remove exactly their bound name from free support.",
    "formalStatement": "vars(x)={x}; vars(f(ts))=⋃i vars(ts_i); FV(R(ts))=⋃i vars(ts_i); FV(t=u)=vars(t)∪vars(u); FV(⊥)=∅; FV(¬φ)=FV(φ); FV(φ∧ψ)=FV(φ)∪FV(ψ); FV(∀x φ)=FV(φ)∖{x}.",
    "assumptions": [
      "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅."
    ],
    "appliesTo": [
      "urn:csabs:concept/FirstOrderFormula"
    ],
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "notationLanguage": "informal mathematical Unicode",
    "ruleRole": "defining-rule",
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§2.8 Definitions 2.32–2.36",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:axiom/FirstOrderFormula-substitution",
    "type": "Axiom",
    "name": "substitution",
    "statement": "Capture-free substitution acts recursively and respects shadowing.",
    "formalStatement": "x[t/x]=t; y[t/x]=y if y≠x; f(ss)[t/x]=f(ss[t/x]); atomic arguments substitute termwise; ⊥[t/x]=⊥; (¬φ)[t/x]=¬φ[t/x]; (φ∧ψ)[t/x]=φ[t/x]∧ψ[t/x]; (∀x φ)[t/x]=∀x φ; (∀y φ)[t/x]=∀y(φ[t/x]) for y≠x, provided t is free for x in ∀y φ.",
    "assumptions": [
      "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅."
    ],
    "appliesTo": [
      "urn:csabs:concept/FirstOrderFormula"
    ],
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "notationLanguage": "informal mathematical Unicode",
    "ruleRole": "defining-rule",
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§2.9 Definitions 2.37–2.40",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "adapted"
  },
  {
    "id": "urn:csabs:law/FirstOrderFormula-vacuous-substitution",
    "type": "Law",
    "name": "vacuous-substitution",
    "statement": "Substitution for a name absent from free support changes nothing.",
    "formalStatement": "x∉FV(φ) ⇒ φ[t/x]=φ (and t is free for x in φ)",
    "assumptions": [
      "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅."
    ],
    "appliesTo": [
      "urn:csabs:concept/FirstOrderFormula"
    ],
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "notationLanguage": "informal mathematical Unicode",
    "dependsOn": [
      "urn:csabs:axiom/FirstOrderFormula-free-syntax",
      "urn:csabs:axiom/FirstOrderFormula-free-variables",
      "urn:csabs:axiom/FirstOrderFormula-substitution"
    ],
    "proofSketch": "Induct on the formula. The quantifier for x stops substitution; other quantifiers recurse; atomic cases use term recursion.",
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§2.9 discussion following Definition 2.40",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "derived"
  },
  {
    "id": "urn:csabs:theorem/FirstOrderFormula-substitution-support",
    "type": "Theorem",
    "name": "substitution-support",
    "statement": "Capture-free substitution has precisely the expected free-variable support.",
    "formalStatement": "FV(φ[t/x])=(FV(φ)∖{x}) ∪ (vars(t) if x∈FV(φ) else ∅)",
    "assumptions": [
      "V is a countably infinite variable supply; symbols have the arities in FirstOrderSignature. Raw tree equality includes binder names. Alpha equivalence and semantic equivalence are distinct relations. Substitution φ[t/x] is partial: t must be free for x in φ; bound renaming may prepare a representative but is not silently performed. Sentences have FV=∅.",
      "t is free for x in φ."
    ],
    "appliesTo": [
      "urn:csabs:concept/FirstOrderFormula"
    ],
    "reviewStatus": "Editorial source and mathematical interface review; no compiled proof witness asserted.",
    "notationLanguage": "informal mathematical Unicode",
    "dependsOn": [
      "urn:csabs:axiom/FirstOrderFormula-free-syntax",
      "urn:csabs:axiom/FirstOrderFormula-free-variables",
      "urn:csabs:axiom/FirstOrderFormula-substitution",
      "urn:csabs:axiom/TermAlgebra-induction"
    ],
    "proofSketch": "First prove the analogous term statement by induction. Then induct on φ. At ∀y with y≠x and x free in its body, the free-for condition excludes y from vars(t), permitting removal of y to commute with the union.",
    "source": [
      "urn:csabs:source/open-logic-first-order-2026"
    ],
    "sourceLocator": "§§2.8–2.9 free variables and substitution",
    "sourceNote": "Selected presentation in catalog notation; finite raw syntax and the stated primitive basis are explicit choices. No executable proof is implied.",
    "provenanceKind": "derived"
  }
]
```
<!-- graph-record:end -->
