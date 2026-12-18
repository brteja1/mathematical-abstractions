module

public import Catalog.ProgramStructures
public import Catalog.Audit
public import Mathlib.Tactic

@[expose] public section

namespace IntervalProofs
abbrev Interval := Catalog.Programs.IntervalDomain

def gamma (i : Interval) : Set Int := i.val

def hull (s : Set Int) : Interval :=
  ⟨{z | ∀ i : Interval, s ⊆ gamma i → z ∈ gamma i}, by
    intro a ha b hb c hac hcb i hi
    exact i.property a (ha i hi) b (hb i hi) c hac hcb⟩

theorem hull_contains (s : Set Int) : s ⊆ gamma (hull s) := by
  intro x hx i hi
  exact hi hx

theorem hull_least (s : Set Int) (i : Interval) (h : s ⊆ gamma i) :
    gamma (hull s) ⊆ gamma i := fun _ hx => hx i h

theorem hull_adjunction (s : Set Int) (i : Interval) :
    gamma (hull s) ⊆ gamma i ↔ s ⊆ gamma i :=
  ⟨fun h _ hx => h (hull_contains s hx), hull_least s i⟩

def join (i j : Interval) : Interval := hull (gamma i ∪ gamma j)

theorem join_spec (i j k : Interval) :
    gamma (join i j) ⊆ gamma k ↔ gamma i ⊆ gamma k ∧ gamma j ⊆ gamma k := by
  rw [join, hull_adjunction]
  exact Set.union_subset_iff

def meet (i j : Interval) : Interval :=
  ⟨gamma i ∩ gamma j, by
    intro a ha b hb c hac hcb
    exact ⟨i.property a ha.1 b hb.1 c hac hcb, j.property a ha.2 b hb.2 c hac hcb⟩⟩

theorem meet_exact (i j : Interval) : gamma (meet i j) = gamma i ∩ gamma j := rfl

def add (i j : Interval) : Interval :=
  hull {z | ∃ x ∈ gamma i, ∃ y ∈ gamma j, z = x + y}

theorem add_sound (i j : Interval) (x y : Int) (hx : x ∈ gamma i)
    (hy : y ∈ gamma j) : x + y ∈ gamma (add i j) :=
  hull_contains _ ⟨x, hx, y, hy, rfl⟩

/-- Intersection with a guard is exact, including empty results. -/
def guard (i : Interval) (k : Int) (yes : Bool) : Interval :=
  ⟨{x | x ∈ gamma i ∧ (if yes then x ≤ k else k < x)}, by
    intro a ha b hb c hac hcb
    refine ⟨i.property a ha.1 b hb.1 c hac hcb, ?_⟩
    cases yes <;> simp_all <;> omega⟩

theorem guard_exact (i : Interval) (k x : Int) (yes : Bool) :
    x ∈ gamma (guard i k yes) ↔ x ∈ gamma i ∧ (if yes then x ≤ k else k < x) := Iff.rfl

/-- Full selected basis, including arbitrary meets/joins through hull. -/
def infimum (family : Set Interval) : Interval :=
  ⟨{x | ∀ i ∈ family, x ∈ gamma i}, by
    intro a ha b hb c hac hcb i hi
    exact i.property a (ha i hi) b (hb i hi) c hac hcb⟩
def supremum (family : Set Interval) : Interval :=
  hull {x | ∃ i ∈ family, x ∈ gamma i}

theorem basis_satisfaction :
    (∀ (s : Set Int) (i : Interval), gamma (hull s) ⊆ gamma i ↔ s ⊆ gamma i) ∧
    (∀ (f : Set Interval) x, x ∈ gamma (infimum f) ↔ ∀ i ∈ f, x ∈ gamma i) ∧
    (∀ (f : Set Interval) (i : Interval), gamma (supremum f) ⊆ gamma i ↔
      ∀ j ∈ f, gamma j ⊆ gamma i) ∧
    (∀ i j, gamma (add i j) = gamma (hull {z | ∃ x ∈ gamma i, ∃ y ∈ gamma j, z = x + y})) := by
  refine ⟨hull_adjunction, fun _ _ => Iff.rfl, ?_, fun _ _ => rfl⟩
  intro f i
  rw [supremum, hull_adjunction]
  constructor
  · intro h j hj x hx
    exact h ⟨j, hj, hx⟩
  · rintro h x ⟨j, hj, hx⟩
    exact h j hj hx

def bottom : Interval := ⟨∅, by simp⟩
def top : Interval := ⟨Set.univ, by simp⟩
theorem hull_empty : gamma (hull ∅) = gamma bottom := by
  apply Set.Subset.antisymm
  · exact hull_least _ bottom (Set.empty_subset _)
  · exact Set.empty_subset _
theorem hull_fixed (i : Interval) : gamma (hull (gamma i)) = gamma i :=
  Set.Subset.antisymm (hull_least _ i (Set.Subset.refl _)) (hull_contains _)
theorem carrier_ext (i j : Interval) : i = j ↔ gamma i = gamma j :=
  ⟨fun h => congrArg gamma h, Subtype.ext⟩
end IntervalProofs
