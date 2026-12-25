import T23.TwoStep
import T23.TwoS19
import T23.TwoNA0
import T23.TwoNA1
import T23.TwoNA2
import T23.TwoNA3
import T23.TwoNA4
import T23.TwoNA5
import T23.TwoNA6

/-! S16: three points in a supporting plane do not have three distances of at least 0.98. -/
noncomputable section
namespace T23.Two
open Finset
open scoped RealInnerProductSpace

/-- Three points of the sphere in a plane at the height `d`. -/
theorem sides_le {n p q r : V} {d : ℝ} (hn : ‖n‖ = 1) (hp : ‖p‖ = 1) (hq : ‖q‖ = 1) (hr : ‖r‖ = 1)
    (np : ⟪n, p⟫ = d) (nq : ⟪n, q⟫ = d) (nr : ⟪n, r⟫ = d) :
    ‖p - q‖^2 + ‖q - r‖^2 + ‖r - p‖^2 ≤ 9 - 9 * d^2 := by
  have h := sq_nonneg ‖p + q + r - (3 * d) • n‖
  rw [norm_sub_sq_real, norm_add_sq_real, norm_add_sq_real, inner_add_left, inner_smul_right, inner_add_left, inner_add_left,
    norm_smul, hn, hp, hq, hr, Real.norm_eq_abs, mul_one, sq_abs, real_inner_comm n p, real_inner_comm n q, real_inner_comm n r,
    np, nq, nr] at h
  rw [norm_sub_sq_real, norm_sub_sq_real, norm_sub_sq_real, hp, hq, hr, real_inner_comm p r]
  linarith

theorem sA1 : stepOK nodeA1 nodeA0 (60/100) (98/100) (2007/125000) (210911322110906 / 2^60) (7729) 1024 1602 (13934) 1024 1602 = true := by
  decide +kernel

theorem sA2 : stepOK nodeA2 nodeA1 (60/100) (98/100) (8549/500000) (210911322110906 / 2^60) (3816) 1024 1635 (7729) 1024 1602 = true := by
  decide +kernel

theorem sA3 : stepOK nodeA3 nodeA2 (60/100) (98/100) (767/62500) (104102480507730 / 2^60) (3180) 1024 1672 (3816) 1024 1635 = true := by
  decide +kernel

theorem sA4 : stepOK nodeA4 nodeA3 (60/100) (98/100) (11827/1000000) (104102480507730 / 2^60) (3411) 1024 1700 (3180) 1024 1672 = true := by
  decide +kernel

theorem sA5 : stepOK nodeA5 nodeA4 (60/100) (98/100) (5193/500000) (100545402735190 / 2^60) (4968) 1024 1728 (3411) 1024 1700 = true := by
  decide +kernel

theorem sA6 : stepOK nodeA6 nodeA5 (60/100) (98/100) (6013/500000) (100545402735190 / 2^60) (5018) 1024 1754 (4968) 1024 1728 = true := by
  decide +kernel

theorem s16 (h7 : S07) : S16 := by
  intro Y hY n d hn top i j k ij jk ki ni nj nk
  by_contra no
  push Not at no
  obtain ⟨c1, c2, c3⟩ := no
  obtain ⟨hU, sp⟩ := h7 Y hY
  have hy := hY.1.2
  have sep : ∀ i j, i ≠ j → ((60/100 : ℚ) : ℝ) ≤ ‖Y i - Y j‖ := fun i j h => by
    have := (sp i j h).le; rw [chord] at this; push_cast; norm_num at this ⊢; exact this
  obtain ⟨l, hl⟩ := s19 h7 Y hY n hn
  have d0 : 0.78 < d := hl.trans_le (top l)
  have d1 : d ≤ 0.8246 := by
    have h := sides_le hn (hy i) (hy j) (hy k) ni nj nk
    rw [chord] at c1 c2 c3
    have := pow_le_pow_left₀ (by norm_num) c1 2
    have := pow_le_pow_left₀ (by norm_num) c2 2
    have := pow_le_pow_left₀ (by norm_num) c3 2
    nlinarith
  set a : Fin 3 → Label := ![i, j, k] with ha
  have inj : Function.Injective a := by
    intro x y hxy
    fin_cases x <;> fin_cases y <;> simp_all [eq_comm]
  have ht : ∀ x, ⟪n, Y (a x)⟫ = d := fun x => by fin_cases x <;> simp [ha, ni, nj, nk]
  have side : ∀ x, ((98/100 : ℚ) : ℝ) ≤ ‖Y (a x) - Y (a (x+1))‖ := fun x => by
    rw [chord] at c1 c2 c3
    push_cast
    fin_cases x <;> [skip; skip; skip] <;> simp [ha] <;> linarith
  have S := @step Y hY hU.le (60/100) sep n hn a inj d top ht (98/100)
  rcases le_total d (nodeA1.h / nodeA1.N) with u1 | l1
  · refine S side (.of2 nodeA1_fst nodeA1_snd) (.of2 nodeA0_fst nodeA0_snd) nodeA1_side nodeA0_side sA1 ?_ u1
    rw [show nodeA0.h = 2555 from rfl, show nodeA0.N = 3277 from rfl]; norm_num at d0 ⊢; linarith
  rcases le_total d (nodeA2.h / nodeA2.N) with u2 | l2
  · exact S side (.of2 nodeA2_fst nodeA2_snd) (.of2 nodeA1_fst nodeA1_snd) nodeA2_side nodeA1_side sA2 l1 u2
  rcases le_total d (nodeA3.h / nodeA3.N) with u3 | l3
  · exact S side (.of2 nodeA3_fst nodeA3_snd) (.of2 nodeA2_fst nodeA2_snd) nodeA3_side nodeA2_side sA3 l2 u3
  rcases le_total d (nodeA4.h / nodeA4.N) with u4 | l4
  · exact S side (.of2 nodeA4_fst nodeA4_snd) (.of2 nodeA3_fst nodeA3_snd) nodeA4_side nodeA3_side sA4 l3 u4
  rcases le_total d (nodeA5.h / nodeA5.N) with u5 | l5
  · exact S side (.of2 nodeA5_fst nodeA5_snd) (.of2 nodeA4_fst nodeA4_snd) nodeA5_side nodeA4_side sA5 l4 u5
  refine S side (.of2 nodeA6_fst nodeA6_snd) (.of2 nodeA5_fst nodeA5_snd) nodeA6_side nodeA5_side sA6 l5 (d1.trans ?_)
  rw [show nodeA6.h = 459 from rfl, show nodeA6.N = 555 from rfl]; norm_num

end T23.Two
