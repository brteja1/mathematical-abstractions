module

public import Mathlib.Algebra.MvPolynomial.Eval
public import Mathlib.Data.Nat.Choose.Multinomial
public import Mathlib.Basic.NNReal.Basic

@[expose] public section

open scoped BigOperators NNReal
namespace Catalog
universe u v
abbrev MultiIndexModel (I : Type u) := I →₀ ℕ
abbrev WeakCompositionModel (I : Type u) [Fintype I] (n : ℕ) :=
  {a : I → ℕ // ∑ i, a i = n}
abbrev MultinomialCoefficientModel {I : Type u} [Fintype I] (a : I → ℕ) :=
  Nat.multinomial Finset.univ a
abbrev MultivariatePolynomialModel (I : Type u) (R : Type v) [CommRing R] :=
  MvPolynomial I R
abbrev ProbabilitySimplexModel (I : Type u) [Fintype I] :=
  {p : I → ℝ≥0 // ∑ i, p i = 1}
noncomputable def simplexVertex {I : Type u} [Fintype I] [DecidableEq I]
    (j : I) : ProbabilitySimplexModel I :=
  ⟨fun i => if i = j then 1 else 0, by simp⟩
noncomputable def MultinomialDistributionModel {I : Type u} [Fintype I]
    (n : ℕ) (p : ProbabilitySimplexModel I) (a : I → ℕ) : ℝ≥0 :=
  if ∑ i, a i = n then (MultinomialCoefficientModel a : ℝ≥0) * ∏ i, p.val i ^ a i else 0

theorem multiIndex_basis {I : Type u} [DecidableEq I] :
    (∀ a b : MultiIndexModel I, a = b ↔ ∀ i, a i = b i) ∧
    (∀ i : I, (0 : MultiIndexModel I) i = 0) ∧
    (∀ (a b : MultiIndexModel I) i, (a + b) i = a i + b i) ∧
    (∀ (j : I) (k : ℕ) i, Finsupp.single j k i = if j = i then k else 0) := by
  exact ⟨fun _ _ => ⟨fun h i => congrArg (fun a : MultiIndexModel I => a i) h, Finsupp.ext⟩,
    fun _ => rfl, fun _ _ _ => rfl, fun _ _ _ => Finsupp.single_apply⟩

theorem weakComposition_basis {I : Type u} [Fintype I] [DecidableEq I] (n : ℕ) :
    (∀ a : WeakCompositionModel I n, ∑ i, a.val i = n) ∧
    (∀ a b : WeakCompositionModel I n, a = b ↔ ∀ i, a.val i = b.val i) ∧
    (∀ a : I → ℕ, a ∈ Finset.piAntidiag Finset.univ n ↔ ∑ i, a i = n) ∧
    Finset.piAntidiag (Finset.univ : Finset I) 0 = {0} := by
  refine ⟨fun a => a.property, ?_, fun _ => by simp, Finset.piAntidiag_zero _⟩
  intro a b
  exact ⟨fun h i => congrArg (fun a : WeakCompositionModel I n => a.val i) h,
    fun h => Subtype.ext (funext h)⟩

theorem multinomialCoefficient_basis {I : Type u} [Fintype I] (a : I → ℕ) :
    MultinomialCoefficientModel a = (∑ i, a i).factorial / ∏ i, (a i).factorial ∧
    0 < MultinomialCoefficientModel a ∧
    (∏ i, (a i).factorial) * MultinomialCoefficientModel a = (∑ i, a i).factorial :=
  ⟨rfl, Nat.multinomial_pos _ _, Nat.multinomial_spec _ _⟩

theorem multivariatePolynomial_basis {I : Type u} {R : Type v} [DecidableEq I] [CommRing R] :
    (∀ p q : MvPolynomial I R, p = q ↔ ∀ a, p.coeff a = q.coeff a) ∧
    (∀ a, (0 : MvPolynomial I R).coeff a = 0) ∧
    (∀ (r : R) a, (MvPolynomial.C r : MvPolynomial I R).coeff a = if 0 = a then r else 0) ∧
    (∀ (i : I) a, (MvPolynomial.X i : MvPolynomial I R).coeff a =
      if Finsupp.single i 1 = a then 1 else 0) ∧
    (∀ (p q : MvPolynomial I R) a, (p + q).coeff a = p.coeff a + q.coeff a) ∧
    (∀ (p : MvPolynomial I R) a, (-p).coeff a = -p.coeff a) ∧
    (∀ (p q : MvPolynomial I R) a, (p * q).coeff a =
      ∑ b ∈ Finset.antidiagonal a, p.coeff b.1 * q.coeff b.2) ∧
    (∀ (p : MvPolynomial I R) (x : I → R), MvPolynomial.eval x p =
      ∑ a ∈ p.support, p.coeff a * ∏ i ∈ a.support, x i ^ a i) := by
  refine ⟨fun _ _ => ⟨fun h a => congrArg (fun p : MvPolynomial I R => p.coeff a) h, MvPolynomial.ext _ _⟩,
    ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro a; simp
  · exact fun r a => MvPolynomial.coeff_C a r
  · exact fun i a => MvPolynomial.coeff_X i a
  · intro p q a; simp
  · intro p a; simp
  · exact MvPolynomial.coeff_mul
  · exact fun p x => MvPolynomial.eval_eq x p

theorem probabilitySimplex_basis {I : Type u} [Fintype I] [DecidableEq I] :
    (∀ p q : ProbabilitySimplexModel I, p = q ↔ ∀ i, p.val i = q.val i) ∧
    (∀ p : ProbabilitySimplexModel I, ∑ i, p.val i = 1) ∧
    (∀ j i : I, (simplexVertex j).val i = if i = j then 1 else 0) := by
  refine ⟨?_, fun p => p.property, fun _ _ => rfl⟩
  intro p q
  exact ⟨fun h i => congrArg (fun p : ProbabilitySimplexModel I => p.val i) h, fun h => Subtype.ext (funext h)⟩

theorem multinomial_expansion {I : Type u} {R : Type v} [Fintype I] [DecidableEq I]
    [CommSemiring R] (x : I → R) (n : ℕ) :
    (∑ i, x i)^n = ∑ a ∈ Finset.piAntidiag Finset.univ n,
      (MultinomialCoefficientModel a : R) * ∏ i, x i ^ a i :=
  Finset.sum_pow_eq_sum_piAntidiag _ _ _

theorem multinomialDistribution_basis {I : Type u} [Fintype I] [DecidableEq I]
    (n : ℕ) (p : ProbabilitySimplexModel I) :
    (∀ a : I → ℕ, MultinomialDistributionModel n p a =
      if ∑ i, a i = n then (MultinomialCoefficientModel a : ℝ≥0) * ∏ i, p.val i ^ a i else 0) ∧
    (∀ a : I → ℕ, (∑ i, a i) ≠ n → MultinomialDistributionModel n p a = 0) ∧
    (∑ a ∈ Finset.piAntidiag Finset.univ n, MultinomialDistributionModel n p a) = 1 := by
  refine ⟨fun _ => rfl, fun a h => by simp [MultinomialDistributionModel, h], ?_⟩
  have h := multinomial_expansion p.val n
  rw [p.property, one_pow] at h
  rw [h]
  apply Finset.sum_congr rfl
  intro a ha
  have ha' : ∑ i, a i = n := (weakComposition_basis n).2.2.1 a |>.mp ha
  simp [MultinomialDistributionModel, ha']


theorem multivariatePolynomial_eval_hom {I : Type u} {R : Type v} [CommRing R]
    (p q : MvPolynomial I R) (x : I → R) :
    MvPolynomial.eval x (p + q) = MvPolynomial.eval x p + MvPolynomial.eval x q ∧
    MvPolynomial.eval x (p * q) = MvPolynomial.eval x p * MvPolynomial.eval x q :=
  ⟨map_add _ _ _, map_mul _ _ _⟩

end Catalog
