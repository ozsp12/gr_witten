import Mathlib

/-!
# Candidate formal checks for Lecture 01

Scope: algebraic identities and inequalities over ℝ in Minkowski 1+1.
This file has not been kernel-checked in the asset-generation environment.
It contains no admitted proofs; run `lake env lean Verification.lean`
in the pinned Mathlib environment before treating it as certified.
-/

namespace Lecture01

-- A closed cone includes the zero vector. Equivalent to t ≥ |x|.
def FutureCone (t x : ℝ) : Prop := x ≤ t ∧ -x ≤ t

-- F01: Eqs. (2.7), (3.7).
theorem cone_convex (t x u y a : ℝ)
    (h₁ : FutureCone t x) (h₂ : FutureCone u y)
    (ha : 0 ≤ a) (hb : a ≤ 1) :
    FutureCone (a*t + (1-a)*u) (a*x + (1-a)*y) := by
  rcases h₁ with ⟨h₁p, h₁m⟩
  rcases h₂ with ⟨h₂p, h₂m⟩
  have hba : 0 ≤ 1-a := by linarith
  have hp := add_le_add (mul_le_mul_of_nonneg_left h₁p ha)
    (mul_le_mul_of_nonneg_left h₂p hba)
  have hm := add_le_add (mul_le_mul_of_nonneg_left h₁m ha)
    (mul_le_mul_of_nonneg_left h₂m hba)
  constructor
  · exact hp
  · nlinarith only [hm]

-- F02: squared integrand estimates in Eqs. (3.6), (3.11).
theorem flat_squared_bounds (v : ℝ) (hv : v^2 ≤ 1) :
    1 ≤ 1+v^2 ∧ 1+v^2 ≤ 2 ∧ 0 ≤ 1-v^2 ∧ 1-v^2 ≤ 1 := by
  have hsq := sq_nonneg v
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

-- F03: algebraic core of the reverse Cauchy-Schwarz inequality.
theorem reverse_cs_identity (a b c d : ℝ) :
    (a*c-b*d)^2 - (a^2-b^2)*(c^2-d^2) = (a*d-b*c)^2 := by
  ring

theorem reverse_cs_squared (a b c d : ℝ) :
    (a^2-b^2)*(c^2-d^2) ≤ (a*c-b*d)^2 := by
  have h := reverse_cs_identity a b c d
  have hsq := sq_nonneg (a*d-b*c)
  nlinarith only [h, hsq]

-- F04: Eq. (4.3), invariance of the nonpositive causal sign.
theorem conformal_causal_sign (g Ω : ℝ) (hΩ : 0 < Ω) :
    Ω^2*g ≤ 0 ↔ g ≤ 0 := by
  have hpos : 0 < Ω^2 := pow_pos hΩ 2
  constructor
  · intro h
    by_contra hn
    have hg : 0 < g := lt_of_not_ge hn
    exact (not_lt_of_ge h) (mul_pos hpos hg)
  · intro h
    exact mul_nonpos_of_nonneg_of_nonpos (le_of_lt hpos) h

end Lecture01
