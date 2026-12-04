import Mathlib

namespace Ldoi

/-- At this weight the two-coordinate filter attains the dual increment. -/
theorem weighted_filter_gain (m : ℝ) (h : 1 / 2 < m) :
    let a := 1 / (2 * m)
    0 < a ∧ a ≤ 1 ∧ a - m * a ^ 2 = 1 / (4 * m) := by
  dsimp
  have hm : 0 < m := by linarith
  refine ⟨by positivity, (div_le_iff₀ (by positivity)).2 (by linarith), ?_⟩
  field_simp
  <;> ring

/-- The comparison certificate for the case of exactly one small column. -/
theorem weighted_filter_dual (m x u : ℝ) (hm : 0 < m) (hx : m ≤ x) :
    (1 / 4 : ℝ) ≤ max u (1 / (4 * m)) * x := by
  have hden : 0 < 4 * m := by positivity
  have hmul : (1 / (4 * m) : ℝ) * m = 1 / 4 := by field_simp
  rw [← hmul]
  have hnonneg : (0 : ℝ) ≤ 1 / (4 * m) := by positivity
  exact mul_le_mul (le_max_right _ _) hx hm.le (hnonneg.trans (le_max_right _ _))

#print axioms weighted_filter_gain
#print axioms weighted_filter_dual

end Ldoi
