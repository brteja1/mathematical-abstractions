module

public import Mathlib.Algebra.Polynomial.Eval.Defs
public import Mathlib.Algebra.Polynomial.Coeff
public import Mathlib.Basic.NNReal.Basic
public import Catalog.StructuredData

@[expose] public section

namespace Catalog
universe u v w
open scoped NNReal

/-- Formal, finitely supported coefficients; equality is not function equality. -/
abbrev PolynomialModel (R : Type u) [CommRing R] := Polynomial R

theorem polynomial_basis {R : Type u} [CommRing R] :
    (∀ p q : Polynomial R, p = q ↔ ∀ n, p.coeff n = q.coeff n) ∧
    (∀ n, (0 : Polynomial R).coeff n = 0) ∧
    (∀ (a : R) n, (Polynomial.C a).coeff n = if n = 0 then a else 0) ∧
    (∀ n, (Polynomial.X : Polynomial R).coeff n = if 1 = n then 1 else 0) ∧
    (∀ (p q : Polynomial R) n, (p + q).coeff n = p.coeff n + q.coeff n) ∧
    (∀ (p : Polynomial R) n, (-p).coeff n = -p.coeff n) ∧
    (∀ (p q : Polynomial R) n, (p * q).coeff n =
      ∑ ij ∈ Finset.antidiagonal n, p.coeff ij.1 * q.coeff ij.2) ∧
    (∀ (p : Polynomial R) x, p.eval x = p.sum fun n a => a * x ^ n) := by
  exact ⟨fun _ _ => Polynomial.ext_iff, Polynomial.coeff_zero,
    fun _ _ => Polynomial.coeff_C, fun _ => Polynomial.coeff_X,
    Polynomial.coeff_add, Polynomial.coeff_neg, Polynomial.coeff_mul,
    fun _ _ => Polynomial.eval_eq_sum⟩

theorem polynomial_eval_hom {R : Type u} [CommRing R]
    (p q : Polynomial R) (x : R) :
    (p + q).eval x = p.eval x + q.eval x ∧
    (p * q).eval x = p.eval x * q.eval x :=
  ⟨Polynomial.eval_add, Polynomial.eval_mul⟩

/-- Pure synchronous UI kernel; view values are observations, not effects. -/
structure ModelViewUpdate (S : Type u) (Msg : Type v) (V : Type w) where
  initial : S
  update : Msg → S → S
  view : S → V

def ModelViewUpdate.run {S : Type u} {Msg : Type v} {V : Type w}
    (ui : ModelViewUpdate S Msg V) (s : S) : List Msg → S
  | [] => s
  | m :: ms => ui.run (ui.update m s) ms

def ModelViewUpdate.step {S : Type u} {Msg : Type v} {V : Type w}
    (ui : ModelViewUpdate S Msg V) (s : S) (m : Msg) (t : S) : Prop :=
  t = ui.update m s

theorem mvu_basis {S : Type u} {Msg : Type v} {V : Type w}
    (ui : ModelViewUpdate S Msg V) :
    (∀ s, ui.run s [] = s) ∧
    (∀ s m ms, ui.run s (m :: ms) = ui.run (ui.update m s) ms) ∧
    (∀ s m, ∃! t, ui.step s m t) := by
  refine ⟨fun _ => rfl, fun _ _ _ => rfl, ?_⟩
  intro s m
  exact ⟨ui.update m s, rfl, fun _ h => h⟩

theorem mvu_run_append {S : Type u} {Msg : Type v} {V : Type w}
    (ui : ModelViewUpdate S Msg V) (s : S) (xs ys : List Msg) :
    ui.run s (xs ++ ys) = ui.run (ui.run s xs) ys := by
  induction xs generalizing s with
  | nil => rfl
  | cons m ms ih => exact ih (ui.update m s)

/-- Ordered widget occurrences, with structural equality and repeated labels. -/
abbrev WidgetTree (W : Type u) := RoseTree W

theorem widget_basis {W : Type u} :
    (∀ (w : W) cs, (RoseTree.node w cs).root = w) ∧
    (∀ (w : W) cs, (RoseTree.node w cs).children = cs) ∧
    (∀ t : WidgetTree W, RoseTree.node t.root t.children = t) ∧
    (∀ (w z : W) cs ds, RoseTree.node w cs = RoseTree.node z ds ↔ w = z ∧ cs = ds) := by
  refine ⟨fun _ _ => rfl, fun _ _ => rfl, ?_, ?_⟩
  · intro t; cases t; rfl
  · intro w z cs ds; simp only [RoseTree.node.injEq]

/-- Used sizes along one axis, with a deliberately nonnegative margin profile. -/
structure UIBoxAxis where
  content : ℝ≥0
  padBefore : ℝ≥0
  padAfter : ℝ≥0
  borderBefore : ℝ≥0
  borderAfter : ℝ≥0
  marginBefore : ℝ≥0
  marginAfter : ℝ≥0

def UIBoxAxis.paddingSize (a : UIBoxAxis) : ℝ≥0 :=
  a.content + a.padBefore + a.padAfter

def UIBoxAxis.borderSize (a : UIBoxAxis) : ℝ≥0 :=
  a.paddingSize + a.borderBefore + a.borderAfter

def UIBoxAxis.outerSize (a : UIBoxAxis) : ℝ≥0 :=
  a.borderSize + a.marginBefore + a.marginAfter

structure UILayoutBox where
  horizontal : UIBoxAxis
  vertical : UIBoxAxis

theorem ui_box_basis (a : UIBoxAxis) :
    a.paddingSize = a.content + a.padBefore + a.padAfter ∧
    a.borderSize = a.paddingSize + a.borderBefore + a.borderAfter ∧
    a.outerSize = a.borderSize + a.marginBefore + a.marginAfter :=
  ⟨rfl, rfl, rfl⟩

theorem ui_box_nested (a : UIBoxAxis) :
    a.content ≤ a.paddingSize ∧ a.paddingSize ≤ a.borderSize ∧
    a.borderSize ≤ a.outerSize := by
  have grow (x y z : ℝ≥0) : x ≤ x + y + z :=
    le_trans (le_add_of_nonneg_right (zero_le : (0 : ℝ≥0) ≤ y))
      (le_add_of_nonneg_right (zero_le : (0 : ℝ≥0) ≤ z))
  exact ⟨grow _ _ _, grow _ _ _, grow _ _ _⟩

end Catalog
