module

public import Mathlib.Data.Bool.Basic

@[expose] public section

namespace Catalog

universe u v w z

/-- Synchronous MVC: controller selects a domain action; view reads the model. -/
structure ModelViewController (M : Type u) (E : Type v) (A : Type w) (V : Type z) where
  initial : M
  control : E → M → A
  change : A → M → M
  observe : M → V

def ModelViewController.next {M E A V} (ui : ModelViewController M E A V)
    (e : E) (m : M) : M := ui.change (ui.control e m) m

def ModelViewController.step {M E A V} (ui : ModelViewController M E A V)
    (e : E) (m : M) : M × V := (ui.next e m, ui.observe (ui.next e m))

theorem mvc_basis {M E A V} (ui : ModelViewController M E A V) :
    (∀ e m, ui.next e m = ui.change (ui.control e m) m) ∧
    (∀ e m, ui.step e m = (ui.next e m, ui.observe (ui.next e m))) := by
  exact ⟨fun _ _ => rfl, fun _ _ => rfl⟩

theorem mvc_action_equivalence {M E A V} (ui : ModelViewController M E A V)
    (e f : E) (m : M) (h : ui.control e m = ui.control f m) :
    ui.step e m = ui.step f m := by
  simp only [ModelViewController.step, ModelViewController.next, h]

/-- Passive-view MVP with explicit input observation and display replacement. -/
structure ModelViewPresenter (M : Type u) (E : Type v) (I : Type w) (D : Type z) where
  initial : M
  present : E → I → M → M × D

def ModelViewPresenter.step {M E I D} (ui : ModelViewPresenter M E I D)
    (e : E) (m : M) (view : I × D) : M × (I × D) :=
  let result := ui.present e view.1 m
  (result.1, (view.1, result.2))

theorem mvp_basis {M E I D} (ui : ModelViewPresenter M E I D) :
    ∀ e m i d, ui.step e m (i, d) =
      ((ui.present e i m).1, (i, (ui.present e i m).2)) := by
  intros
  rfl

theorem mvp_input_preservation {M E I D} (ui : ModelViewPresenter M E I D)
    (e : E) (m : M) (view : I × D) :
    (ui.step e m view).2.1 = view.1 ∧
    (ui.step e m view).2.2 = (ui.present e view.1 m).2 := by
  exact ⟨rfl, rfl⟩

/-- MVVM command/property profile with synchronous one-way binding. -/
structure ModelViewViewModel (M : Type u) (P : Type v) (C : Type w) (B : Type z) where
  initial : M × P
  command : C → (M × P) → (M × P)
  properties : (M × P) → B

def ModelViewViewModel.step {M P C B V} (ui : ModelViewViewModel M P C B)
    (render : B → V) (c : C) (s : M × P) : (M × P) × V :=
  let next := ui.command c s
  (next, render (ui.properties next))

theorem mvvm_basis {M P C B V} (ui : ModelViewViewModel M P C B) (render : B → V) :
    ∀ c s, ui.step render c s =
      (ui.command c s, render (ui.properties (ui.command c s))) := by
  intros
  rfl

theorem mvvm_binding_extensionality {M P C B V} (ui : ModelViewViewModel M P C B)
    (render : B → V) (s t : M × P) (h : ui.properties s = ui.properties t) :
    render (ui.properties s) = render (ui.properties t) := by
  rw [h]

/-- Nonconstant reachable observations for each profile. -/
def mvcToggle : ModelViewController Bool Unit Unit Bool where
  initial := false
  control := fun _ _ => ()
  change := fun _ m => !m
  observe := id

def mvpToggle : ModelViewPresenter Bool Unit Unit Bool where
  initial := false
  present := fun _ _ m => (!m, !m)

def mvvmToggle : ModelViewViewModel Bool Unit Unit Bool where
  initial := (false, ())
  command := fun _ s => (!s.1, s.2)
  properties := Prod.fst

theorem ui_patterns_nonvacuous :
    (mvcToggle.step () mvcToggle.initial).2 = true ∧
    (mvpToggle.step () mvpToggle.initial ((), false)).2.2 = true ∧
    (mvvmToggle.step id () mvvmToggle.initial).2 = true := by
  decide

end Catalog
