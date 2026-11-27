module

public import Catalog.Graphs
public import Mathlib.Data.Finset.Card

@[expose] public section

namespace Catalog
universe u v

abbrev Command (S : Type u) := S → S → Prop

def HoareTriple {S : Type u} (P : S → Prop) (C : Command S) (Q : S → Prop) : Prop :=
  ∀ s t, P s → C s t → Q t

def seq {S : Type u} (C D : Command S) : Command S :=
  fun s t => ∃ m, C s m ∧ D m t

structure LoopInvariant {S : Type u} (P guard : S → Prop) (C : Command S)
    (I : S → Prop) : Prop where
  initial : ∀ s, P s → I s
  preserved : ∀ s t, I s → guard s → C s t → I t

structure TerminationVariant {S : Type u} {W : Type v} (C : Command S)
    (r : W → W → Prop) where
  measure : S → W
  wellFounded : WellFounded r
  decreasing : ∀ s t, C s t → r (measure t) (measure s)

/-- All normal outcomes and an explicit operational termination/no-fault predicate.
The client must connect this predicate to its own execution/scheduler semantics. -/
structure TotalCommand (S : Type u) where
  normal : Command S
  allTerminateNormally : S → Prop
  hasOutcome : ∀ s, allTerminateNormally s → ∃ t, normal s t

def WeakestPrecondition {S : Type u} (C : TotalCommand S) (Q : S → Prop) (s : S) : Prop :=
  C.allTerminateNormally s ∧ ∀ t, C.normal s t → Q t

def extendsPrefix {A : Type u} (word : List A) (trace : Nat → A) : Prop :=
  ∀ i : Fin word.length, trace i.val = word[i]

def SafetyProperty {A : Type u} (P : (Nat → A) → Prop) : Prop :=
  ∀ trace, ¬ P trace → ∃ n, ∀ other,
    (∀ i, i < n → other i = trace i) → ¬ P other

def LivenessProperty {A : Type u} (P : (Nat → A) → Prop) : Prop :=
  ∀ word : List A, ∃ trace, extendsPrefix word trace ∧ P trace

structure HappensBefore (E : Type u) where
  processOrder : E → E → Prop
  sendReceive : E → E → Prop
  acyclic : ∀ e, ¬ Relation.TransGen (fun a b => processOrder a b ∨ sendReceive a b) e e

def HappensBefore.rel {E : Type u} (h : HappensBefore E) :=
  Relation.TransGen (fun a b => h.processOrder a b ∨ h.sendReceive a b)

def ConsistentCut {E : Type u} (h : HappensBefore E) (cut : Set E) : Prop :=
  ∀ ⦃a b⦄, h.rel a b → b ∈ cut → a ∈ cut

def principalCut {E : Type u} (h : HappensBefore E) (e : E) : Set E :=
  { a | a = e ∨ h.rel a e }

theorem principalCut_consistent {E : Type u} (h : HappensBefore E) (e : E) :
    ConsistentCut h (principalCut h e) := by
  intro a b hab hb
  change b = e ∨ h.rel b e at hb
  change a = e ∨ h.rel a e
  rcases hb with rfl | hbe
  · exact Or.inr hab
  · exact Or.inr (hab.trans hbe)

/-- A nonempty family of subsets of U with pairwise nonempty intersections. -/
def QuorumSystem {A : Type u} [DecidableEq A] (U : Finset A)
    (Q : Finset A → Prop) : Prop :=
  (∃ q, Q q) ∧ (∀ q, Q q → q ⊆ U) ∧
    ∀ q r, Q q → Q r → (q ∩ r).Nonempty

/-- Fixed membership, unit weights, and strict majority. -/
def majorityQuorum {A : Type u} (U q : Finset A) : Prop :=
  q ⊆ U ∧ U.card < 2 * q.card

theorem majorityQuorum_system {A : Type u} [DecidableEq A] (U : Finset A)
    (hU : U.Nonempty) : QuorumSystem U (majorityQuorum U) := by
  refine ⟨⟨U, Finset.Subset.rfl, ?_⟩, fun _ h => h.1, ?_⟩
  · have := Finset.card_pos.mpr hU
    omega
  · intro q r hq hr
    have bound := Finset.card_le_card (Finset.union_subset hq.1 hr.1)
    have count := Finset.card_union_add_card_inter q r
    have hqcard := hq.2
    have hrcard := hr.2
    apply Finset.card_pos.mp
    omega

theorem byzantineQuorum_honest_intersection {A : Type u} [DecidableEq A]
    (U q r F : Finset A) (f : Nat) (hU : U.card = 3 * f + 1)
    (hq : q ⊆ U) (hr : r ⊆ U) (hqcard : 2 * f + 1 ≤ q.card)
    (hrcard : 2 * f + 1 ≤ r.card) (hF : F.card ≤ f) :
    ((q ∩ r) \ F).Nonempty := by
  have bound := Finset.card_le_card (Finset.union_subset hq hr)
  have count := Finset.card_union_add_card_inter q r
  by_contra h
  have incl : q ∩ r ⊆ F := by
    intro x hx
    by_contra hxF
    exact h ⟨x, Finset.mem_sdiff.mpr ⟨hx, hxF⟩⟩
  have := Finset.card_le_card incl
  omega

/-- Abstract history interface: clients supply well-formedness, projections,
completion, legality and real-time order. No scheduler policy is implicit. -/
structure HistoryModel (H S : Type u) where
  wellFormed : H → Prop
  completed : H → Prop
  legal : S → Prop
  equivalent : H → S → Prop
  processOrderPreserved : H → S → Prop
  realTimePreserved : H → S → Prop
  permissibleCompletion : H → H → Prop

def SequentialConsistency {H S : Type u} (m : HistoryModel H S) (h : H) : Prop :=
  m.wellFormed h ∧ m.completed h ∧ ∃ s,
    m.legal s ∧ m.equivalent h s ∧ m.processOrderPreserved h s

def Linearizability {H S : Type u} (m : HistoryModel H S) (h : H) : Prop :=
  m.wellFormed h ∧ ∃ completed s,
    m.permissibleCompletion h completed ∧ m.completed completed ∧
    m.legal s ∧ m.equivalent completed s ∧ m.processOrderPreserved completed s ∧
    m.realTimePreserved h s

end Catalog
