import T23.RefJet
import T23.Model

/-! The points of the reference family through orbit, turn and kind; its inner products and energy. -/

namespace T23.Ref
open Finset
open scoped RealInnerProductSpace
noncomputable section

def zR (p : P6) (o m : ℕ) : ℝ := (jz realO (envR p) o m).v
def rR (p : P6) (o : ℕ) : ℝ := (jrad realO (envR p) o).v
def dotR (p : P6) (o r t s : ℕ) : ℝ := (jdot realO (envR p) o r t s).v
/-- The sign of the kind `s`. -/
def sgR (s : ℕ) : ℝ := cond (Nat.beq s 1) (-1) 1

/-- The point of the orbit `o` with the turn `t` and the kind `s`. -/
def pt (p : P6) (o t s : ℕ) : V := WithLp.toLp 2 fun m => sgR s * zR p o (pl m t s) * rR p o

theorem pt_apply (p : P6) (o t s : ℕ) (m : Fin 3) : pt p o t s m = sgR s * zR p o (pl m t s) * rR p o := rfl

theorem inner_xyz (x y : V) : ⟪x, y⟫ = x 0 * y 0 + x 1 * y 1 + x 2 * y 2 := by
  rw [PiLp.inner_apply, Fin.sum_univ_three]
  simp only [Real.inner_apply]

theorem ext3 {x y : V} (h0 : x 0 = y 0) (h1 : x 1 = y 1) (h2 : x 2 = y 2) : x = y := by
  ext i; fin_cases i <;> assumption

theorem norm_sq3 (x : V) : ‖x‖ ^ 2 = x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2 := by
  rw [← real_inner_self_eq_norm_sq, inner_xyz]; ring

section
variable (p : P6)
theorem z00 : zR p 0 0 = p 0 := rfl
theorem z01 : zR p 0 1 = p 1 := rfl
theorem z02 : zR p 0 2 = 1 := Nat.cast_one
theorem z10 : zR p 1 0 = p 2 := rfl
theorem z11 : zR p 1 1 = p 3 := rfl
theorem z12 : zR p 1 2 = 1 := Nat.cast_one
theorem z20 : zR p 2 0 = p 4 := rfl
theorem z21 : zR p 2 1 = p 5 := rfl
theorem z22 : zR p 2 2 = 1 := Nat.cast_one
theorem z30 : zR p 3 0 = 1 := Nat.cast_one
theorem z31 : zR p 3 1 = -1 := by
  change ((0 : ℕ) : ℝ) - ((1 : ℕ) : ℝ) = -1
  norm_num
theorem z32 : zR p 3 2 = 0 := Nat.cast_zero
theorem z40 : zR p 4 0 = 1 := Nat.cast_one
theorem z41 : zR p 4 1 = 1 := Nat.cast_one
theorem z42 : zR p 4 2 = 1 := Nat.cast_one

theorem rR_eq (o : ℕ) : rR p o = (Real.sqrt (zR p o 0 ^ 2 + zR p o 1 ^ 2 + zR p o 2 ^ 2))⁻¹ := by
  simp only [pow_two]; rfl

theorem z_pos : ∀ o < 5, 0 < zR p o 0 ^ 2 + zR p o 1 ^ 2 + zR p o 2 ^ 2 := by
  intro o ho
  interval_cases o
  · rw [z00, z01, z02]; positivity
  · rw [z10, z11, z12]; positivity
  · rw [z20, z21, z22]; positivity
  · rw [z30, z31, z32]; norm_num
  · rw [z40, z41, z42]; norm_num

theorem rz_sq {o : ℕ} (ho : o < 5) : (zR p o 0 ^ 2 + zR p o 1 ^ 2 + zR p o 2 ^ 2) * rR p o ^ 2 = 1 := by
  rw [rR_eq, inv_pow, Real.sq_sqrt (z_pos p o ho).le, mul_inv_cancel₀ (z_pos p o ho).ne']

theorem rR_pos {o : ℕ} (ho : o < 5) : 0 < rR p o := by
  rw [rR_eq]; exact inv_pos.mpr (Real.sqrt_pos.mpr (z_pos p o ho))
end

private theorem b0 : Nat.beq 0 1 = false := rfl
private theorem b1 : Nat.beq 1 1 = true := rfl
theorem pl_def (m t s : ℕ) : pl m t s = cond (Nat.beq s 1) ((t + 3 - m) % 3) ((m + 3 - t) % 3) := rfl
theorem pl_even : ∀ m t : Fin 3, pl m t 0 = (m - t : Fin 3).val := by decide
theorem pl_odd : ∀ m t : Fin 3, pl m t 1 = (t - m : Fin 3).val := by decide
theorem ob_lt : ∀ i < 23, ob i < 5 := by decide
theorem tn_lt (i : ℕ) : tn i < 3 := Nat.mod_lt _ (by norm_num)
theorem sn_lt (i : ℕ) : sn i < 2 := Nat.mod_lt _ (by norm_num)
theorem pl_lt (m t s : ℕ) : pl m t s < 3 := by
  unfold pl; cases Nat.beq s 1 <;> exact Nat.mod_lt _ (by norm_num)

private theorem ob_eq : ∀ i : Fin 23, (i.val < 6 → ob i = 0) ∧ (¬ i.val < 6 → i.val < 12 → ob i = 1) ∧
    (¬ i.val < 12 → i.val < 18 → ob i = 2) ∧ (¬ i.val < 18 → i.val < 21 → ob i = 3) ∧ (¬ i.val < 21 → ob i = 4) := by
  decide +kernel

private theorem first (p : P6) (i : Fin 23) (m : Fin 3) :
    (if i.val < 6 then ![p 0, p 1, 1] else if i.val < 12 then ![p 2, p 3, 1] else
      if i.val < 18 then ![p 4, p 5, 1] else if i.val < 21 then ![1, -1, 0] else ![1, 1, 1] : Fin 3 → ℝ) m = zR p (ob i) m := by
  obtain ⟨h0, h1, h2, h3, h4⟩ := ob_eq i
  split_ifs with c0 c1 c2 c3
  · rw [h0 c0]; fin_cases m
    exacts [rfl, rfl, (z02 p).symm]
  · rw [h1 c0 c1]; fin_cases m
    exacts [rfl, rfl, (z12 p).symm]
  · rw [h2 c1 c2]; fin_cases m
    exacts [rfl, rfl, (z22 p).symm]
  · rw [h3 c2 c3]; fin_cases m
    exacts [(z30 p).symm, (z31 p).symm, (z32 p).symm]
  · rw [h4 c3]; fin_cases m
    exacts [(z40 p).symm, (z41 p).symm, (z42 p).symm]

/-- The configuration in the form that the kernel uses. -/
theorem conf_eq (p : P6) (i : Fin 23) : conf p i = pt p (ob i) (tn i) (sn i) := by
  have tk : ((Fin.ofNat 3 (i.val / 2) : Fin 3) : ℕ) = tn i := rfl
  have n0 := first p i 0
  have n1 := first p i 1
  have n2 := first p i 2
  ext m
  rw [pt_apply, rR_eq, ← div_eq_mul_inv]
  change (if i.val % 2 = 0 then _ else -_) / Real.sqrt _ = _
  rw [n0, n1, n2]
  change _ / Real.sqrt (zR p (ob i) 0 ^ 2 + zR p (ob i) 1 ^ 2 + zR p (ob i) 2 ^ 2) = _
  congr 1
  rcases Nat.mod_two_eq_zero_or_one i.val with h | h
  · have hs : sn i = 0 := h
    rw [if_pos h, hs, first, ← tk, pl_even]
    exact (one_mul _).symm
  · have hs : sn i = 1 := h
    rw [if_neg (by omega), hs, first, ← tk, pl_odd]
    exact (neg_one_mul _).symm

theorem sgR_sq (s : ℕ) : sgR s * sgR s = 1 := by unfold sgR; cases Nat.beq s 1 <;> simp

theorem dotR_eq (p : P6) (o r t s : ℕ) : dotR p o r t s = rR p o * rR p r *
    (sgR s * (zR p o 0 * zR p r (pl 0 t s) + zR p o 1 * zR p r (pl 1 t s) + zR p o 2 * zR p r (pl 2 t s))) := by
  unfold dotR jdot sgR jsg
  cases Nat.beq s 1
  · change _ * _ = _ * (1 * _); rw [one_mul]; rfl
  · change _ * (((0 : ℕ) : ℝ) - _) = _ * (-1 * _); rw [Nat.cast_zero, zero_sub, neg_one_mul]; rfl

/-- The turn and the kind of a pair, from those of its points. -/
def turn2 (k h l g : ℕ) : ℕ := cond (Nat.beq h 1) ((k + 3 - l) % 3) ((l + 3 - k) % 3)

theorem inner_pt (p : P6) {o r k l h g : ℕ} (hk : k < 3) (hl : l < 3) (hh : h < 2) (hg : g < 2) :
    ⟪pt p o k h, pt p r l g⟫ = dotR p o r (turn2 k h l g) ((h + g) % 2) := by
  rw [inner_xyz, dotR_eq]
  simp only [pt_apply]
  interval_cases h <;> interval_cases g <;> interval_cases k <;> interval_cases l <;>
    simp [pl_def, turn2, sgR, b0, b1] <;> ring

theorem inner_conf (p : P6) (i j : Fin 23) : ⟪conf p i, conf p j⟫ = dotR p (ob i) (ob j) (tn2 i j) (sg2 i j) := by
  rw [conf_eq, conf_eq, inner_pt p (tn_lt i) (tn_lt j) (sn_lt i) (sn_lt j)]
  rfl

theorem conf_unit (p : P6) (i : Fin 23) : ‖conf p i‖ = 1 := by
  have h : ‖conf p i‖ ^ 2 = 1 := by
    have z := rz_sq p (ob_lt i i.isLt)
    have hk := tn_lt i
    have hs := sn_lt i
    rw [conf_eq, norm_sq3, ← z]
    simp only [pt_apply]
    generalize ob i = o
    generalize tn i = k at *
    generalize sn i = s at *
    interval_cases s <;> interval_cases k <;> simp [pl_def, sgR, b0, b1] <;> ring
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) two_ne_zero).mp h

theorem conf_chord (p : P6) (i j : Fin 23) :
    ‖conf p i - conf p j‖ = Real.sqrt (2 - 2 * dotR p (ob i) (ob j) (tn2 i j) (sg2 i j)) := by
  have e : ‖conf p i - conf p j‖ ^ 2 = 2 - 2 * dotR p (ob i) (ob j) (tn2 i j) (sg2 i j) := by
    rw [← inner_conf, norm_sub_sq_real, conf_unit, conf_unit]; ring
  rw [← e, Real.sqrt_sq (norm_nonneg _)]

theorem jsum_v (t : ℕ → J ℝ) (n : ℕ) : (jsum realO t n).v = ∑ k ∈ range n, (t k).v := by
  induction n with
  | zero => simp [jsum, jnat, jcst, realO]
  | succ n ih => rw [sum_range_succ, ← ih]; rfl

theorem F_eq (p : P6) : F p = (jsum realO (fun i => jsum realO (pairR p i) 23) 23).v := by
  rw [jsum_v, F, energy, ← Fin.sum_univ_eq_sum_range (fun i => (jsum realO (pairR p i) 23).v)]
  refine sum_congr rfl fun i _ => ?_
  rw [jsum_v, ← Fin.sum_univ_eq_sum_range (fun j => (pairR p i j).v)]
  refine sum_congr rfl fun j _ => ?_
  rw [conf_chord]
  by_cases h : i < j
  · have h' : Nat.blt i j = true := by rw [Nat.blt_eq]; exact h
    rw [if_pos h, pairR, h']
    simp only [cond_true, dotR, jterm, jinv, jinvAux, jsqrt, jsqrtAux, jsub, jmap, jmul, jnat, jcst, realO, Nat.cast_ofNat]
  · have h' : Nat.blt i j = false := by
      rw [← Bool.not_eq_true, Nat.blt_eq]; exact h
    rw [if_neg h, pairR, h']
    simp [jnat, jcst, realO]

end
end T23.Ref
