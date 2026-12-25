import T23.RefPairs
import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Analysis.Calculus.FDeriv.WithLp

/-! The six symmetry maps of the reference family, and the vanishing of equivariant tangent fields. -/

namespace T23.Ref
open Finset Filter
open scoped RealInnerProductSpace Topology
noncomputable section

/-- The map with the turn `k.1`, of the second kind if `k.2` holds. -/
abbrev Key := Fin 3 × Bool

def symFun (k : Key) (v : V) : V := WithLp.toLp 2 fun m => cond k.2 (-v (k.1 - m)) (v (m - k.1))

private def symLin (k : Key) : V →ₗ[ℝ] V where
  toFun := symFun k
  map_add' x y := by
    ext m; obtain ⟨j, s⟩ := k
    cases s
    · rfl
    · exact neg_add _ _
  map_smul' c x := by
    ext m; obtain ⟨j, s⟩ := k
    cases s
    · rfl
    · exact (mul_neg c _).symm

private def symIso (k : Key) : V →ₗᵢ[ℝ] V where
  toLinearMap := symLin k
  norm_map' x := by
    apply (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp
    change ‖symFun k x‖ ^ 2 = ‖x‖ ^ 2
    rw [norm_sq3, norm_sq3]
    obtain ⟨j, s⟩ := k
    cases s
    · change x (0 - j) ^ 2 + x (1 - j) ^ 2 + x (2 - j) ^ 2 = _
      fin_cases j
      · rfl
      · change x 2 ^ 2 + x 0 ^ 2 + x 1 ^ 2 = _; ring
      · change x 1 ^ 2 + x 2 ^ 2 + x 0 ^ 2 = _; ring
    · change (-x (j - 0)) ^ 2 + (-x (j - 1)) ^ 2 + (-x (j - 2)) ^ 2 = _
      fin_cases j
      · change (-x 0) ^ 2 + (-x 2) ^ 2 + (-x 1) ^ 2 = _; ring
      · change (-x 1) ^ 2 + (-x 0) ^ 2 + (-x 2) ^ 2 = _; ring
      · change (-x 2) ^ 2 + (-x 1) ^ 2 + (-x 0) ^ 2 = _; ring

def symMap (k : Key) : V ≃ₗᵢ[ℝ] V := (symIso k).toLinearIsometryEquiv rfl

theorem symMap_apply (k : Key) (v : V) : symMap k v = symFun k v := rfl
theorem symMap_coord (k : Key) (v : V) (m : Fin 3) : symMap k v m = cond k.2 (-v (k.1 - m)) (v (m - k.1)) := rfl

/-- The action on the labels. -/
def perm (k : Key) (i : Fin 23) : Fin 23 :=
  let t := cond k.2 ((k.1.val + 3 - tn i) % 3) ((k.1.val + tn i) % 3)
  let s := (sn i + cond k.2 1 0) % 2
  Fin.ofNat 23 (cond (Nat.blt i 18) (6 * (i.val / 6) + 2 * t + s) (cond (Nat.blt i 21) (18 + (2 * t + s) % 3) (22 - s)))

/-- The coordinate `m` of the first point of the orbit `o` in the form sign and symbol: the symbols are 0, 1 and the parameters. -/
def syv (o m : ℕ) : Bool × ℕ :=
  if o < 3 then (false, if m = 2 then 1 else 2 * o + m + 2) else if o = 3 then (m == 1, if m = 2 then 0 else 1) else (false, 1)
def flip (b : Bool) (x : Bool × ℕ) : Bool × ℕ := (cond (x.2 == 0) false (b ^^ x.1), x.2)
/-- The coordinate `m` of the point `i`, before the scaling. -/
def syc (i : ℕ) (m : ℕ) : Bool × ℕ := flip (Nat.beq (sn i) 1) (syv (ob i) (pl m (tn i) (sn i)))
/-- The value of a symbol. -/
def val (p : P6) (x : Bool × ℕ) : ℝ :=
  cond x.1 (-1) 1 * if h : 2 ≤ x.2 ∧ x.2 < 8 then p ⟨x.2 - 2, by omega⟩ else (x.2 : ℝ)

theorem val_flip (p : P6) (b : Bool) (x : Bool × ℕ) : val p (flip b x) = cond b (-1) 1 * val p x := by
  obtain ⟨c, n⟩ := x
  rcases Nat.eq_zero_or_pos n with rfl | h
  · simp [val, flip]
  · have : (n == 0) = false := by simp; omega
    unfold val flip
    simp only [this, cond_false]
    cases b <;> cases c <;> simp

theorem syv_ok (p : P6) : ∀ o < 5, ∀ m < 3, val p (syv o m) = zR p o m := by
  intro o ho m hm
  have g : ∀ k (h : k < 6), val p (false, k + 2) = p ⟨k, h⟩ := fun k h => by
    unfold val; rw [dif_pos (by constructor <;> simp; omega)]; simp
  have g1 : val p (false, 1) = 1 := by norm_num [val]
  interval_cases o <;> interval_cases m
  · exact (g 0 (by norm_num)).trans (z00 p).symm
  · exact (g 1 (by norm_num)).trans (z01 p).symm
  · exact g1.trans (z02 p).symm
  · exact (g 2 (by norm_num)).trans (z10 p).symm
  · exact (g 3 (by norm_num)).trans (z11 p).symm
  · exact g1.trans (z12 p).symm
  · exact (g 4 (by norm_num)).trans (z20 p).symm
  · exact (g 5 (by norm_num)).trans (z21 p).symm
  · exact g1.trans (z22 p).symm
  · exact g1.trans (z30 p).symm
  · refine Eq.trans ?_ (z31 p).symm
    change val p (true, 1) = -1
    norm_num [val]
  · refine Eq.trans ?_ (z32 p).symm
    change val p (false, 0) = 0
    norm_num [val]
  · exact g1.trans (z40 p).symm
  · exact g1.trans (z41 p).symm
  · exact g1.trans (z42 p).symm

theorem conf_val (p : P6) (i : Fin 23) (m : Fin 3) : conf p i m = val p (syc i m) * rR p (ob i) := by
  rw [conf_eq, pt_apply, syc, val_flip, syv_ok p _ (ob_lt i i.isLt) _ (pl_lt _ _ _)]
  rfl

theorem perm_ok : ∀ (k : Key) (i : Fin 23), ob (perm k i) = ob i ∧ ∀ m : Fin 3,
    syc (perm k i) m = flip k.2 (syc i (cond k.2 (k.1 - m) (m - k.1) : Fin 3).val) := by decide +kernel
theorem perm_inj : ∀ k : Key, Function.Injective (perm k) := by decide +kernel

/-- The symmetry maps permute the points of every configuration of the family. -/
theorem act (p : P6) (k : Key) (i : Fin 23) : symMap k (conf p i) = conf p (perm k i) := by
  obtain ⟨ho, h⟩ := perm_ok k i
  ext m
  rw [conf_val, h m, val_flip, ho, symMap_coord]
  obtain ⟨j, s⟩ := k
  cases s
  · change conf p i (m - j) = 1 * _ * _
    rw [conf_val, one_mul]; rfl
  · change -conf p i (j - m) = -1 * _ * _
    rw [conf_val]; change -(val p (syc i (j - m : Fin 3).val) * _) = -1 * val p (syc i (j - m : Fin 3).val) * _
    ring

/-! ## Equivariant fields -/

theorem force_act (p : P6) (k : Key) (i : Fin 23) :
    symMap k (rowForce (conf p) i) = rowForce (conf p) (perm k i) := by
  let e := Equiv.ofBijective (perm k) ⟨perm_inj k, Finite.injective_iff_surjective.mp (perm_inj k)⟩
  have tr (x y : V) : symMap k (forceTerm x y) = forceTerm (symMap k x) (symMap k y) := by
    rw [forceTerm, forceTerm, map_smul, map_sub, map_smul, ← (symMap k).map_sub x y, (symMap k).norm_map,
      (symMap k).inner_map_map]
  calc
    _ = ∑ j, symMap k (forceTerm (conf p i) (conf p j)) := map_sum _ _ _
    _ = ∑ j, forceTerm (conf p (perm k i)) (conf p (e j)) :=
      sum_congr rfl fun j _ => by rw [tr, act, act]; rfl
    _ = _ := e.sum_comp fun j => forceTerm (conf p (perm k i)) (conf p j)

theorem field_reaches : ∀ i : Fin 23, ∃ (k : Key) (r : Fin 23), (r = 0 ∨ r = 6 ∨ r = 12 ∨ r = 18 ∨ r = 22) ∧ perm k r = i := by
  decide +kernel

/-- The first points of the three orbits with parameters. -/
theorem conf_first (p : P6) (o : Fin 3) : conf p (Fin.ofNat 23 (6 * o)) 0 = p (Fin.ofNat 6 (2 * o)) * rR p o ∧
    conf p (Fin.ofNat 23 (6 * o)) 1 = p (Fin.ofNat 6 (2 * o + 1)) * rR p o ∧ conf p (Fin.ofNat 23 (6 * o)) 2 = rR p o := by
  have one : val p (false, 1) = 1 := by norm_num [val]
  have g : ∀ k (h : k < 6), val p (false, k + 2) = p ⟨k, h⟩ := fun k h => by
    unfold val; rw [dif_pos (by constructor <;> simp; omega)]; simp
  fin_cases o
  · refine ⟨(conf_val p 0 0).trans ?_, (conf_val p 0 1).trans ?_, (conf_val p 0 2).trans ?_⟩
    exacts [congrArg (· * _) (g 0 (by norm_num)), congrArg (· * _) (g 1 (by norm_num)), (congrArg (· * _) one).trans (one_mul _)]
  · refine ⟨(conf_val p 6 0).trans ?_, (conf_val p 6 1).trans ?_, (conf_val p 6 2).trans ?_⟩
    exacts [congrArg (· * _) (g 2 (by norm_num)), congrArg (· * _) (g 3 (by norm_num)), (congrArg (· * _) one).trans (one_mul _)]
  · refine ⟨(conf_val p 12 0).trans ?_, (conf_val p 12 1).trans ?_, (conf_val p 12 2).trans ?_⟩
    exacts [congrArg (· * _) (g 4 (by norm_num)), congrArg (· * _) (g 5 (by norm_num)), (congrArg (· * _) one).trans (one_mul _)]

theorem conf18 (p : P6) : conf p 18 0 = rR p 3 ∧ conf p 18 1 = -rR p 3 ∧ conf p 18 2 = 0 := by
  refine ⟨(conf_val p 18 0).trans ?_, (conf_val p 18 1).trans ?_, (conf_val p 18 2).trans ?_⟩
  · change val p (false, 1) * rR p 3 = _; norm_num [val]
  · change val p (true, 1) * rR p 3 = _; norm_num [val]
  · change val p (false, 0) * rR p 3 = _; norm_num [val]
theorem conf19 (p : P6) : conf p 19 0 = -rR p 3 ∧ conf p 19 1 = 0 ∧ conf p 19 2 = rR p 3 := by
  refine ⟨(conf_val p 19 0).trans ?_, (conf_val p 19 1).trans ?_, (conf_val p 19 2).trans ?_⟩
  · change val p (true, 1) * rR p 3 = _; norm_num [val]
  · change val p (false, 0) * rR p 3 = _; norm_num [val]
  · change val p (false, 1) * rR p 3 = _; norm_num [val]
theorem conf22 (p : P6) (m : Fin 3) : conf p 22 m = rR p 4 := by
  have e : ∀ m : Fin 3, syc 22 m = (false, 1) := by decide
  rw [conf_val, show syc ((22 : Fin 23) : ℕ) m = (false, 1) from e m, show val p (false, 1) = 1 by norm_num [val], one_mul]; rfl

/-- An equivariant tangent field that is radial in the charts of the points 0, 6 and 12 vanishes. -/
theorem field_zero (p : P6) (W : Fin 23 → V) (equ : ∀ k i, symMap k (W i) = W (perm k i)) (tan : ∀ i, ⟪conf p i, W i⟫ = 0)
    (h0 : ∀ o : Fin 3, W (Fin.ofNat 23 (6 * o)) 0 = p (Fin.ofNat 6 (2 * o)) * W (Fin.ofNat 23 (6 * o)) 2)
    (h1 : ∀ o : Fin 3, W (Fin.ofNat 23 (6 * o)) 1 = p (Fin.ofNat 6 (2 * o + 1)) * W (Fin.ofNat 23 (6 * o)) 2) : ∀ i, W i = 0 := by
  have n (o : Fin 3) : W (Fin.ofNat 23 (6 * o)) = 0 := by
    have r := (rR_pos p (show o.val < 5 by omega)).ne'
    have x := tan (Fin.ofNat 23 (6 * o))
    obtain ⟨c0, c1, c2⟩ := conf_first p o
    rw [inner_xyz, c0, c1, c2, h0, h1] at x
    have y : W (Fin.ofNat 23 (6 * o)) 2 = 0 := by
      have : rR p o * ((p (Fin.ofNat 6 (2 * o)) ^ 2 + p (Fin.ofNat 6 (2 * o + 1)) ^ 2 + 1) * W (Fin.ofNat 23 (6 * o)) 2) = 0 := by
        linear_combination x
      exact (mul_eq_zero.mp ((mul_eq_zero.mp this).resolve_left r)).resolve_left (by positivity)
    exact ext3 (by rw [h0, y, mul_zero]; rfl) (by rw [h1, y, mul_zero]; rfl) y
  have n18 : W 18 = 0 := by
    have r := (rR_pos p (show 3 < 5 by norm_num)).ne'
    have half := equ (1, true) 18
    rw [show perm (1, true) 18 = 18 by decide +kernel] at half
    have e0 : -W 18 1 = W 18 0 := congrArg (fun v : V => v 0) half
    have e2 : -W 18 2 = W 18 2 := congrArg (fun v : V => v 2) half
    have x := tan 18
    obtain ⟨c0, c1, c2⟩ := conf18 p
    rw [inner_xyz, c0, c1, c2, ← e0] at x
    have y : W 18 1 = 0 := by
      have : rR p 3 * W 18 1 = 0 := by linear_combination (-1 / 2) * x
      exact (mul_eq_zero.mp this).resolve_left r
    exact ext3 (by rw [← e0, y, neg_zero]; rfl) y (show W 18 2 = 0 by linarith)
  have n22 : W 22 = 0 := by
    have r := (rR_pos p (show 4 < 5 by norm_num)).ne'
    have turn := equ (1, false) 22
    rw [show perm (1, false) 22 = 22 by decide +kernel] at turn
    have e0 : W 22 2 = W 22 0 := congrArg (fun v : V => v 0) turn
    have e1 : W 22 0 = W 22 1 := congrArg (fun v : V => v 1) turn
    have x := tan 22
    rw [inner_xyz, conf22, conf22, conf22, e0, ← e1] at x
    have y : W 22 0 = 0 := by
      have : rR p 4 * W 22 0 = 0 := by linarith
      exact (mul_eq_zero.mp this).resolve_left r
    exact ext3 y (e1 ▸ y) (e0.trans y)
  intro i
  obtain ⟨k, r, hr, e⟩ := field_reaches i
  rw [← e, ← equ k r]
  have h : W r = 0 := by
    rcases hr with rfl | rfl | rfl | rfl | rfl
    exacts [n 0, n 1, n 2, n18, n22]
  rw [h, map_zero]

end
end T23.Ref
