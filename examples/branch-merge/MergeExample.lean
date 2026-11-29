-- Synthetic branch presentations over the same carrier and designated operation.
namespace MergeExample

def IdempotentMap {α : Type} (f : α → α) : Prop :=
  ∀ x, f (f x) = f x

def FixesImage {α : Type} (f : α → α) : Prop :=
  ∀ y, (∃ x, f x = y) → f y = y

theorem presentations_agree {α : Type} (f : α → α) :
    IdempotentMap f ↔ FixesImage f := by
  constructor
  · intro h y ⟨x, hx⟩
    subst y
    exact h x
  · intro h x
    exact h (f x) ⟨x, rfl⟩

-- Adding a named fixed-point predicate admits a unique expansion of each model.
theorem fixed_predicate_extension {α : Type} (f : α → α) :
    ∃ p : α → Prop, (∀ x, p x ↔ f x = x) ∧
      ∀ q : α → Prop, (∀ x, q x ↔ f x = x) → q = p := by
  refine ⟨fun x => f x = x, fun _ => Iff.rfl, ?_⟩
  intro q h
  exact funext (fun x => propext (h x))

-- Requiring every input to be fixed would exclude an existing model.
theorem stronger_basis_excludes_model :
    IdempotentMap (fun _ : Bool => false) ∧ ¬ (∀ x : Bool, false = x) := by
  exact ⟨fun _ => rfl, fun h => Bool.noConfusion (h true)⟩

#print axioms presentations_agree
#print axioms fixed_predicate_extension
#print axioms stronger_basis_excludes_model
end MergeExample
