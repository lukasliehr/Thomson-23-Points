import T23.RefSym

/-! The critical configuration is stationary: the variation of the six parameters that follows the forces is the
force field itself, by equivariance. -/

namespace T23.Ref
open Finset Filter
open scoped RealInnerProductSpace Topology
noncomputable section

/-- The parameters on a line. -/
def lineP (p e : P6) (t : ℝ) : P6 := fun k => p k + t * e k

theorem line_deriv (p e : P6) (k : Fin 6) : HasDerivAt (fun t => lineP p e t k) (e k) 0 :=
  (((hasDerivAt_id' (0:ℝ)).mul_const (e k)).const_add (p k)).congr_deriv (one_mul _)

theorem line_zero (p e : P6) : lineP p e 0 = p := by funext k; simp [lineP]

theorem val_diff (p e : P6) (x : Bool × ℕ) : DifferentiableAt ℝ (fun t => val (lineP p e t) x) 0 := by
  unfold val
  split_ifs with h
  · exact (line_deriv p e _).differentiableAt.const_mul _
  · exact differentiableAt_const _

theorem z_diff (p e : P6) {o m : ℕ} (ho : o < 5) (hm : m < 3) : DifferentiableAt ℝ (fun t => zR (lineP p e t) o m) 0 := by
  have h : (fun t => zR (lineP p e t) o m) = fun t => val (lineP p e t) (syv o m) := funext fun t => (syv_ok _ o ho m hm).symm
  rw [h]; exact val_diff p e _

theorem r_diff (p e : P6) {o : ℕ} (ho : o < 5) : DifferentiableAt ℝ (fun t => rR (lineP p e t) o) 0 := by
  simp only [rR_eq]
  have q := z_pos (lineP p e 0) o ho
  exact ((((z_diff p e ho (by norm_num)).pow 2).add ((z_diff p e ho (by norm_num)).pow 2)).add
    ((z_diff p e ho (by norm_num)).pow 2)).sqrt q.ne' |>.inv (Real.sqrt_pos.mpr q).ne'

theorem conf_diff (p e : P6) (i : Fin 23) : DifferentiableAt ℝ (fun t => conf (lineP p e t) i) 0 := by
  apply (differentiableAt_piLp 2).mpr
  intro m
  simp only [conf_val]
  exact (val_diff p e _).mul (r_diff p e (ob_lt i i.isLt))

/-- The velocities of the parameters that move the points 0, 6, 12 along the field `A`, up to radial parts. -/
def follow (p : P6) (A : Config) : P6 := fun k =>
  (A (Fin.ofNat 23 (6 * (k.val / 2))) (Fin.ofNat 3 (k.val % 2)) - p k * A (Fin.ofNat 23 (6 * (k.val / 2))) 2) / rR p (k.val / 2)

theorem follow0 (p : P6) (A : Config) (o : Fin 3) : follow p A (Fin.ofNat 6 (2 * o)) * rR p o =
    A (Fin.ofNat 23 (6 * o)) 0 - p (Fin.ofNat 6 (2 * o)) * A (Fin.ofNat 23 (6 * o)) 2 := by
  have r := (rR_pos p (show o.val < 5 by omega)).ne'
  fin_cases o <;> exact div_mul_cancel₀ _ r
theorem follow1 (p : P6) (A : Config) (o : Fin 3) : follow p A (Fin.ofNat 6 (2 * o + 1)) * rR p o =
    A (Fin.ofNat 23 (6 * o)) 1 - p (Fin.ofNat 6 (2 * o + 1)) * A (Fin.ofNat 23 (6 * o)) 2 := by
  have r := (rR_pos p (show o.val < 5 by omega)).ne'
  fin_cases o <;> exact div_mul_cancel₀ _ r

theorem _root_.T23.Critical.stationary {p : P6} (hc : Critical p) : stationary (conf p) := by
  have had : admissible (conf p) := hc.admissible
  obtain ⟨hq, g0⟩ := critical_iff.mp hc
  let A := rowForce (conf p)
  let e : P6 := follow p A
  let Z : ℝ → Config := fun t => conf (lineP p e t)
  have zz : Z 0 = conf p := by simp only [Z, line_zero]
  have hD : ∀ i, ∃ v, HasDerivAt (fun t => Z t i) v 0 := fun i => ⟨_, (conf_diff p e i).hasDerivAt⟩
  choose D hd using hD
  have ht (i : Fin 23) : ⟪Z 0 i, D i⟫ = 0 := by
    have eq1 : (fun t => ‖Z t i‖ ^ 2) = fun _ : ℝ => (1:ℝ) := by
      funext t; simp only [Z, conf_unit, one_pow]
    have h := (hd i).norm_sq
    rw [eq1] at h
    have := h.unique (hasDerivAt_const (0:ℝ) (1:ℝ))
    linarith
  have vel (k : Key) (i : Fin 23) : symMap k (D i) = D (perm k i) := by
    have hm : HasDerivAt (fun t => symMap k (Z t i)) (symMap k (D i)) 0 :=
      (symMap k).toContinuousLinearEquiv.toContinuousLinearMap.hasFDerivAt.comp_hasDerivAt 0 (hd i)
    have e' : (fun t => symMap k (Z t i)) = (fun t => Z t (perm k i)) := funext fun t => act _ k i
    rw [e'] at hm
    exact hm.unique (hd _)
  have ds (i : Fin 23) (k : Fin 3) : HasDerivAt (fun t => Z t i k) (D i k) 0 :=
    HasFDerivAt.comp_hasDerivAt (l := fun w : V => w k) (l' := PiLp.proj 2 (fun _ : Fin 3 => ℝ) k)
      (f := fun t => Z t i) (f' := D i) 0 (PiLp.hasFDerivAt_apply (𝕜 := ℝ) (p := 2) (Z 0 i) k) (hd i)
  have l0 (o : ℕ) : rR (lineP p e 0) o = rR p o := by rw [line_zero]
  have l1 (k : Fin 6) : lineP p e 0 k = p k := by rw [line_zero]
  -- the velocities in the charts of the points 0, 6 and 12
  have chart {i : Fin 23} {m n : Fin 3} {k : Fin 6} {o : ℕ} (hm : ∀ q, conf q i m = q k * rR q o) (hn : ∀ q, conf q i n = rR q o) :
      D i m = e k * rR p o + p k * D i n := by
    have h1 : HasDerivAt (fun t => rR (lineP p e t) o) (D i n) 0 := by
      have := ds i n; simp only [Z, hn] at this; exact this
    have h2 := (line_deriv p e k).fun_mul h1
    rw [l0, l1] at h2
    have h3 := ds i m
    simp only [Z, hm] at h3
    exact h3.unique h2
  have wz := field_zero p (fun i => D i - A i)
    (fun k i => by
      show symMap k (D i - A i) = D (perm k i) - A (perm k i)
      rw [map_sub, vel]; exact congrArg _ (force_act p k i))
    (fun i => by
      show ⟪conf p i, D i - rowForce (conf p) i⟫ = 0
      rw [inner_sub_right, rowForce_tangent had, sub_zero]; simpa only [zz] using ht i)
    (fun o => by
      have c := chart (fun q => (conf_first q o).1) (fun q => (conf_first q o).2.2)
      have f := follow0 p A o
      show D _ 0 - A _ 0 = _ * (D _ 2 - A _ 2)
      rw [c, show e (Fin.ofNat 6 (2 * o)) * rR p o = _ from f]; ring)
    (fun o => by
      have c := chart (fun q => (conf_first q o).2.1) (fun q => (conf_first q o).2.2)
      have f := follow1 p A o
      show D _ 1 - A _ 1 = _ * (D _ 2 - A _ 2)
      rw [c, show e (Fin.ofNat 6 (2 * o + 1)) * rR p o = _ from f]; ring)
  have hDA : D = A := funext fun i => sub_eq_zero.mp (wz i)
  have hE := hasDerivAt_energy (Z := Z) (s := 0) (D := D) (zz.symm ▸ had) hd ht
  have hF : HasDerivAt (fun t => energy (Z t)) 0 0 := by
    have w := (curve (wide hq) (lineP p e) e 0 (line_zero p e) (line_deriv p e)).1
    rw [slope_zero g0] at w
    have e' : (fun t => energy (Z t)) = fun t => (E (lineP p e t)).v := funext fun t => F_eq _
    rw [e']; exact w
  have sum0 : ∑ i, ⟪A i, A i⟫ = 0 := by
    have e' := hE.unique hF
    simpa only [zz, hDA, A] using e'
  intro i
  exact inner_self_eq_zero.mp ((sum_eq_zero_iff_of_nonneg fun i _ => real_inner_self_nonneg).mp sum0 i (mem_univ i))

end
end T23.Ref
