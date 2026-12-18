import Catalog.Audit
import Catalog.ProgramStructures
import Mathlib.Tactic

namespace IntervalChecker
/-- None endpoints are infinities. Inverted finite bounds denote empty sets. -/
abbrev I := Option Int × Option Int

def lower (l : Option Int) (x : Int) : Prop := match l with
  | none => True
  | some a => a ≤ x

def upper (u : Option Int) (x : Int) : Prop := match u with
  | none => True
  | some b => x ≤ b

def mem (a : I) (x : Int) : Prop := lower a.1 x ∧ upper a.2 x

theorem mem_convex (a : I) (x y z : Int) (hx : mem a x) (hy : mem a y)
    (hlo : x ≤ z) (hhi : z ≤ y) : mem a z := by
  rcases a with ⟨l,u⟩
  cases l <;> cases u <;> simp_all [mem, lower, upper] <;> omega

def toCatalog (a : I) : Catalog.Programs.IntervalDomain :=
  ⟨{x | mem a x}, fun x hx y hy z h1 h2 => mem_convex a x y z hx hy h1 h2⟩
theorem toCatalog_exact (a : I) (x : Int) : x ∈ (toCatalog a).val ↔ mem a x := Iff.rfl

def loOK (a b : Option Int) : Prop := match a, b with
  | _, none => True
  | some x, some y => y ≤ x
  | none, some _ => False

def hiOK (a b : Option Int) : Prop := match a, b with
  | _, none => True
  | some x, some y => x ≤ y
  | none, some _ => False

def empty (a : I) : Prop := match a with
  | (some l, some u) => u < l
  | _ => False

def incl (a b : I) : Prop := empty a ∨ (loOK a.1 b.1 ∧ hiOK a.2 b.2)
instance (a b : I) : Decidable (incl a b) := by
  unfold incl empty loOK hiOK
  split <;> split <;> split <;> infer_instance

theorem incl_sound (a b : I) (h : incl a b) (x : Int) (hx : mem a x) : mem b x := by
  rcases a with ⟨al, au⟩; rcases b with ⟨bl, bu⟩
  cases al <;> cases au <;> cases bl <;> cases bu <;>
    simp_all [incl, empty, loOK, hiOK, mem, lower, upper] <;> omega

def shift (a : I) (k : Int) : I := (a.1.map (· + k), a.2.map (· + k))
def singleton (k : Int) : I := (some k, some k)
def guard (a : I) (k : Int) (yes : Bool) : I :=
  if yes then (a.1, some (match a.2 with | none => k | some u => min u k))
  else (some (match a.1 with | none => k+1 | some l => max l (k+1)), a.2)

theorem shift_sound (a : I) (k x : Int) (hx : mem a x) : mem (shift a k) (x+k) := by
  rcases a with ⟨l,u⟩
  cases l <;> cases u <;> simp_all [mem, lower, upper, shift]

theorem singleton_sound (k : Int) : mem (singleton k) k := by
  simp [singleton, mem, lower, upper]

theorem guard_sound (a : I) (k x : Int) (yes : Bool) (hx : mem a x)
    (hg : if yes then x ≤ k else k < x) : mem (guard a k yes) x := by
  rcases a with ⟨l,u⟩
  cases yes <;> cases l <;> cases u <;>
    simp_all [guard, mem, lower, upper]

abbrev State (v : Nat) := Fin v → Int
abbrev Box (v : Nat) := Fin v → I

def represents {v} (a : Box v) (s : State v) : Prop := ∀ i, mem (a i) (s i)
def boxIncl {v} (a b : Box v) : Prop := ∀ i, incl (a i) (b i)
instance {v} (a b : Box v) : Decidable (boxIncl a b) := by
  unfold boxIncl; infer_instance

theorem boxIncl_sound {v} (a b : Box v) (h : boxIncl a b) (s : State v)
    (hs : represents a s) : represents b s := fun i => incl_sound _ _ (h i) _ (hs i)

theorem update_sound {v} (a : Box v) (s : State v) (i : Fin v) (b : I) (x : Int)
    (hs : represents a s) (hx : mem b x) :
    represents (Function.update a i b) (Function.update s i x) := by
  intro j
  by_cases h : j = i
  · subst j; simpa using hx
  · simpa [Function.update_of_ne h] using hs j

inductive Node (v n : Nat) where
  | const (dst : Fin v) (k : Int) (next : Fin n)
  | add (dst src : Fin v) (k : Int) (next : Fin n)
  | branch (src : Fin v) (k : Int) (yes no : Fin n)
  | assert (src : Fin v) (k : Int) (next : Fin n)
  | halt

def edges {v n} (node : Node v n) (a : Box v) : List (Fin n × Box v) := match node with
  | .const d k t => [(t, Function.update a d (singleton k))]
  | .add d s k t => [(t, Function.update a d (shift (a s) k))]
  | .branch s k t f => [(t, Function.update a s (guard (a s) k true)),
                        (f, Function.update a s (guard (a s) k false))]
  | .assert s k t => [(t, Function.update a s (guard (a s) k true))]
  | .halt => []

def localSafe {v n} (node : Node v n) (a : Box v) : Prop := match node with
  | .assert s k _ => empty (a s) ∨ hiOK (a s).2 (some k)
  | _ => True
instance (a : I) : Decidable (empty a) := by
  rcases a with ⟨l,u⟩
  cases l <;> cases u <;> unfold empty <;> infer_instance
instance (a b : Option Int) : Decidable (hiOK a b) := by
  cases a <;> cases b <;> unfold hiOK <;> infer_instance
instance {v n} (node : Node v n) (a : Box v) : Decidable (localSafe node a) := by
  cases node <;> dsimp [localSafe] <;> infer_instance

def safeAt {v n} (node : Node v n) (s : State v) : Prop := match node with
  | .assert i k _ => s i ≤ k
  | _ => True

theorem localSafe_sound {v n} (node : Node v n) (a : Box v) (s : State v)
    (h : localSafe node a) (hs : represents a s) : safeAt node s := by
  cases node with
  | assert i k t =>
    have hx := hs i
    rcases h with h | h
    · rcases he : a i with ⟨l,u⟩
      cases l <;> cases u <;> simp_all [empty, mem, lower, upper]; omega
    · rcases he : a i with ⟨l,u⟩
      cases u <;> simp_all [hiOK, mem, upper, safeAt]; omega
  | _ => trivial

/-- Independent concrete transition relation, including the successful assertion guard. -/
inductive Step {v n} (p : Fin n → Node v n) : (Fin n × State v) → (Fin n × State v) → Prop where
  | const {pc s d k t} : p pc = .const d k t →
      Step p (pc,s) (t,Function.update s d k)
  | add {pc s d src k t} : p pc = .add d src k t →
      Step p (pc,s) (t,Function.update s d (s src+k))
  | yes {pc s src k t f} : p pc = .branch src k t f → s src ≤ k → Step p (pc,s) (t,s)
  | no {pc s src k t f} : p pc = .branch src k t f → k < s src → Step p (pc,s) (f,s)
  | assert {pc s src k t} : p pc = .assert src k t → s src ≤ k → Step p (pc,s) (t,s)

/-- A finite and executable check. It does not trust a fixed-point solver. -/
def accepted {v n} (p : Fin n → Node v n) (entry : Fin n) (init : Box v)
    (cert : Fin n → Box v) : Prop :=
  boxIncl init (cert entry) ∧ ∀ pc,
    localSafe (p pc) (cert pc) ∧ ∀ edge ∈ edges (p pc) (cert pc), boxIncl edge.2 (cert edge.1)
instance {v n} (p : Fin n → Node v n) (entry : Fin n) (init : Box v)
    (cert : Fin n → Box v) : Decidable (accepted p entry init cert) := by
  unfold accepted; infer_instance

def check {v n} (p : Fin n → Node v n) (entry : Fin n) (init : Box v)
    (cert : Fin n → Box v) : Bool := decide (accepted p entry init cert)

theorem step_closed {v n} (p : Fin n → Node v n) (cert : Fin n → Box v)
    (hc : ∀ pc, ∀ edge ∈ edges (p pc) (cert pc), boxIncl edge.2 (cert edge.1))
    {a b} (h : Step p a b) (ha : represents (cert a.1) a.2) : represents (cert b.1) b.2 := by
  cases h with
  | @const pc s d k t hp =>
    exact boxIncl_sound _ _ (hc pc (t, Function.update (cert pc) d (singleton k))
      (by simp [edges, hp])) _ (update_sound _ _ _ _ _ ha (singleton_sound k))
  | @add pc s d src k t hp =>
    exact boxIncl_sound _ _ (hc pc (t, Function.update (cert pc) d (shift (cert pc src) k))
      (by simp [edges, hp])) _ (update_sound _ _ _ _ _ ha (shift_sound _ _ _ (ha src)))
  | @yes pc s src k t f hp hg =>
    apply boxIncl_sound _ _ (hc pc (t, Function.update (cert pc) src (guard (cert pc src) k true))
      (by simp [edges, hp])) _
    have hu := update_sound (cert pc) s src _ (s src) ha (guard_sound _ _ _ true (ha src) hg)
    simpa using hu
  | @no pc s src k t f hp hg =>
    apply boxIncl_sound _ _ (hc pc (f, Function.update (cert pc) src (guard (cert pc src) k false))
      (by simp [edges, hp])) _
    have hu := update_sound (cert pc) s src _ (s src) ha (guard_sound _ _ _ false (ha src) hg)
    simpa using hu
  | @assert pc s src k t hp hg =>
    apply boxIncl_sound _ _ (hc pc (t, Function.update (cert pc) src (guard (cert pc src) k true))
      (by simp [edges, hp])) _
    have hu := update_sound (cert pc) s src _ (s src) ha (guard_sound _ _ _ true (ha src) hg)
    simpa using hu

theorem checker_sound {v n} (p : Fin n → Node v n) (entry : Fin n) (init : Box v)
    (cert : Fin n → Box v) (h : check p entry init cert = true)
    (s : State v) (hs : represents init s) (pc : Fin n) (t : State v)
    (reach : Relation.ReflTransGen (Step p) (entry,s) (pc,t)) : safeAt (p pc) t := by
  have hc : accepted p entry init cert := of_decide_eq_true h
  have allInv : ∀ q, Relation.ReflTransGen (Step p) (entry,s) q → represents (cert q.1) q.2 := by
    intro q hq
    induction hq with
    | refl => exact boxIncl_sound _ _ hc.1 _ hs
    | tail _ step ih => exact step_closed p cert (fun pc => (hc.2 pc).2) step ih
  have inv := allInv (pc,t) reach
  exact localSafe_sound _ _ _ (hc.2 pc).1 inv

/-- Explicit expected-type check, separate from the proof body. -/
example {v n} (p : Fin n → Node v n) (entry : Fin n) (init : Box v)
    (cert : Fin n → Box v) :
    check p entry init cert = true → ∀ s, represents init s → ∀ pc t,
    Relation.ReflTransGen (Step p) (entry,s) (pc,t) → safeAt (p pc) t :=
  checker_sound p entry init cert

def demo : Fin 4 → Node 1 4 := fun pc => match pc.val with
  | 0 => .branch 0 9 1 2
  | 1 => .add 0 0 1 0
  | 2 => .assert 0 10 3
  | _ => .halt

def initial : Box 1 := fun _ => singleton 0
def certificate : Fin 4 → Box 1 := fun pc _ => match pc.val with
  | 0 => (some 0, some 10)
  | 1 => (some 0, some 9)
  | _ => (some 10, some 10)

theorem demo_accept : check demo 0 initial certificate = true := by decide
example : represents initial (fun _ => 0) := by
  intro i; simp [initial, singleton, mem, lower, upper]
example : check demo 0 (fun _ => singleton 11) certificate = false := by decide
example : check demo 0 initial
    (Function.update certificate 0 (fun _ => (some 0, some 9))) = false := by decide
example : check (Function.update demo 2 (.assert 0 9 3)) 0 initial certificate = false := by decide
/-- Nontermination is permitted: all states satisfy this self-loop certificate. -/
example : check (fun (_ : Fin 1) => Node.add 0 0 1 0) 0 initial
    (fun _ _ => (none,none)) = true := by decide
example : check (fun (_ : Fin 1) => Node.assert 0 0 0) 0 initial
    (fun _ _ => (none,none)) = false := by decide
example : incl (some 1, some 0) (some 10, some 10) := by decide
example : mem (guard (none,none) 9 false) 10 := by
  simp [guard, mem, lower, upper]
#eval check demo 0 initial certificate
#catalog_witness mem_convex
#catalog_witness toCatalog_exact
#catalog_witness demo_accept

#catalog_witness incl_sound
#catalog_witness shift_sound
#catalog_witness singleton_sound
#catalog_witness guard_sound
#catalog_witness boxIncl_sound
#catalog_witness update_sound
#catalog_witness localSafe_sound
#catalog_witness step_closed
#catalog_witness checker_sound
end IntervalChecker
