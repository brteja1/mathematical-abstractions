module

public import Mathlib.Logic.Relation
public import Mathlib.Data.Set.Basic

@[expose] public section

namespace Catalog.Translation

universe u v w x y

inductive Direction where
  | forward
  | backward

/-- Q always takes the source observation first, independently of coverage direction. -/
def TranslationRefinement {I : Type u} {OS : Type v} {OT : Type w}
    (d : Direction) (bs : I → Set OS) (bt : I → Set OT) (Q : OS → OT → Prop) : Prop :=
  match d with
  | .forward => ∀ i os, bs i os → ∃ ot, bt i ot ∧ Q os ot
  | .backward => ∀ i ot, bt i ot → ∃ os, bs i os ∧ Q os ot

/-- Final observations are designated, not inferred from absence of successors. -/
structure Semantics (I : Type u) (S : Type v) (O : Type w) where
  initial : I → S → Prop
  step : S → S → Prop
  final : S → O → Prop

def finalBehaviors {I : Type u} {S : Type v} {O : Type w}
    (s : Semantics I S O) (i : I) (o : O) : Prop :=
  ∃ a b, s.initial i a ∧ Relation.ReflTransGen s.step a b ∧ s.final b o

structure ForwardSimulation {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)
    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where
  initial : ∀ i a, s.initial i a → ∃ b, t.initial i b ∧ R a b
  step : ∀ a b, R a b → ∀ a', s.step a a' → ∃ b', t.step b b' ∧ R a' b'
  final : ∀ a b, R a b → ∀ os, s.final a os → ∃ ot, t.final b ot ∧ Q os ot

structure BackwardSimulation {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} (s : Semantics I S OS) (t : Semantics I T OT)
    (Q : OS → OT → Prop) (R : S → T → Prop) : Prop where
  initial : ∀ i b, t.initial i b → ∃ a, s.initial i a ∧ R a b
  step : ∀ a b, R a b → ∀ b', t.step b b' → ∃ a', s.step a a' ∧ R a' b'
  final : ∀ a b, R a b → ∀ ot, t.final b ot → ∃ os, s.final a os ∧ Q os ot

theorem forward_adequacy {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} {s : Semantics I S OS} {t : Semantics I T OT}
    {Q : OS → OT → Prop} {R : S → T → Prop} (h : ForwardSimulation s t Q R) :
    TranslationRefinement .forward (finalBehaviors s) (finalBehaviors t) Q := by
  intro i os ⟨a, a', hi, hp, hf⟩
  obtain ⟨b, hb, hr⟩ := h.initial i a hi
  have lift : ∀ {c c'}, Relation.ReflTransGen s.step c c' →
      ∀ {d}, R c d → ∃ d', Relation.ReflTransGen t.step d d' ∧ R c' d' := by
    intro c c' path
    induction path with
    | refl => intro d hd; exact ⟨d, .refl, hd⟩
    | @tail e f path he ih =>
      intro d hd
      obtain ⟨e', hpath, hrel⟩ := ih hd
      obtain ⟨f', hstep, hrel'⟩ := h.step e e' hrel f he
      exact ⟨f', hpath.tail hstep, hrel'⟩
  obtain ⟨b', hpath, hrel⟩ := lift hp hr
  obtain ⟨ot, hfinal, hQ⟩ := h.final a' b' hrel os hf
  exact ⟨ot, ⟨b, b', hb, hpath, hfinal⟩, hQ⟩

theorem backward_adequacy {I : Type u} {S : Type v} {T : Type w}
    {OS : Type x} {OT : Type y} {s : Semantics I S OS} {t : Semantics I T OT}
    {Q : OS → OT → Prop} {R : S → T → Prop} (h : BackwardSimulation s t Q R) :
    TranslationRefinement .backward (finalBehaviors s) (finalBehaviors t) Q := by
  intro i ot ⟨b, b', hi, hp, hf⟩
  obtain ⟨a, ha, hr⟩ := h.initial i b hi
  have lift : ∀ {d d'}, Relation.ReflTransGen t.step d d' →
      ∀ {c}, R c d → ∃ c', Relation.ReflTransGen s.step c c' ∧ R c' d' := by
    intro d d' path
    induction path with
    | refl => intro c hc; exact ⟨c, .refl, hc⟩
    | @tail e f path he ih =>
      intro c hc
      obtain ⟨e', hpath, hrel⟩ := ih hc
      obtain ⟨f', hstep, hrel'⟩ := h.step e' e hrel f he
      exact ⟨f', hpath.tail hstep, hrel'⟩
  obtain ⟨a', hpath, hrel⟩ := lift hp hr
  obtain ⟨os, hfinal, hQ⟩ := h.final a' b' hrel ot hf
  exact ⟨os, ⟨a, a', ha, hpath, hfinal⟩, hQ⟩

def unitSemantics : Semantics Unit Unit Unit where
  initial := fun _ _ => True
  step := fun _ _ => True
  final := fun _ _ => True

theorem translation_model :
    (∀ d, TranslationRefinement d (fun (_ : Unit) => {o : Unit | o = ()})
      (fun (_ : Unit) => {o : Unit | o = ()}) Eq) ∧ (∃ o : Unit, o = ()) := by
  constructor
  · intro d; cases d <;> intro i o ho <;> exact ⟨o, ho, rfl⟩
  · exact ⟨(), rfl⟩

theorem forward_model :
    ForwardSimulation unitSemantics unitSemantics Eq Eq ∧
    finalBehaviors unitSemantics () () := by
  constructor
  · constructor
    · intro i a _; exact ⟨a, trivial, rfl⟩
    · intro a b _ a' _; exact ⟨a', trivial, rfl⟩
    · intro a b _ os _; exact ⟨os, trivial, rfl⟩
  · exact ⟨(), (), trivial, .refl, trivial⟩

theorem backward_model :
    BackwardSimulation unitSemantics unitSemantics Eq Eq ∧
    finalBehaviors unitSemantics () () := by
  constructor
  · constructor
    · intro i b _; exact ⟨b, trivial, rfl⟩
    · intro a b _ b' _; exact ⟨b', trivial, rfl⟩
    · intro a b _ ot _; exact ⟨ot, trivial, rfl⟩
  · exact ⟨(), (), trivial, .refl, trivial⟩

theorem forward_not_backward :
    TranslationRefinement .forward (fun (_ : Unit) => {b : Bool | b = false})
      (fun (_ : Unit) => Set.univ) Eq ∧
    ¬ TranslationRefinement .backward (fun (_ : Unit) => {b : Bool | b = false})
      (fun (_ : Unit) => Set.univ) Eq := by
  constructor
  · intro i b hb; exact ⟨b, Set.mem_univ b, rfl⟩
  · intro h
    obtain ⟨b, hb, he⟩ := h () true (Set.mem_univ true)
    change b = false at hb
    cases he
    cases hb

end Catalog.Translation
