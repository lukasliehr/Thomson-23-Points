import T23.RefRoot
import T23.Interface

/-! Chords of the reference configuration at the critical point. -/

namespace T23.Ref
open Finset CAP CAP.Interval CaseGeometry
open scoped RealInnerProductSpace
noncomputable section
variable {p : P6}

/-- The enclosures of the inner products. -/
theorem fenc_inner (h : Critical p) (i j : Fin 23) :
    FEnc pr bi (bdot ops envNear (ob i) (ob j) (tn2 i j) (sg2 i j)).v ⟪conf p i, conf p j⟫ := by
  rw [inner_conf]
  exact (has_dot (near_env h) (ob i) (ob j) (tn2 i j) (sg2 i j)).rel.v

private def test (i j : ℕ) (u : Ball) : Bool :=
  ltQ pr bi u 93671 125000 && cond (isEdge i j) (gtQ pr bi u 122718319 200000000) (ltQ pr bi u 15083719 50000000)

private theorem pair_check_eq : pairCheck = pairsAll 23 (fun i j => test i j
    (frcN (ob i) fun o => frcN (ob j) fun q => frcN (tn2 i j) fun t => frcN (sg2 i j) fun s => (bdot ops envNear o q t s).v)) := rfl

private theorem test_ok {i j : ℕ} (hij : i < j) (hj : j < 23) :
    test i j (bdot ops envNear (ob i) (ob j) (tn2 i j) (sg2 i j)).v = true := by
  have c := pairsAll_sound (pair_check_eq.symm.trans pair_ok) hij hj
  rw [frcN_eq, frcN_eq, frcN_eq, frcN_eq] at c
  exact c

private theorem test_sound {i j : ℕ} {u : Ball} {x : ℝ} (hu : FEnc pr bi u x) (c : test i j u = true) :
    x < 93671 / 125000 ∧ (isEdge i j = true → 122718319 / 200000000 < x) ∧ (isEdge i j = false → x < 15083719 / 50000000) := by
  rw [test, Bool.and_eq_true] at c
  refine ⟨?_, fun e => ?_, fun e => ?_⟩
  · exact_mod_cast ltQ_sound (by norm_num) c.1 hu
  · have c2 := c.2
    rw [e] at c2
    exact_mod_cast gtQ_sound (by norm_num) c2 hu
  · have c2 := c.2
    rw [e] at c2
    exact_mod_cast ltQ_sound (by norm_num) c2 hu

theorem pairs (h : Critical p) {i j : Fin 23} (hij : i < j) :
    ⟪conf p i, conf p j⟫ < 93671 / 125000 ∧
    (isEdge i j = true → 122718319 / 200000000 < ⟪conf p i, conf p j⟫) ∧
    (isEdge i j = false → ⟪conf p i, conf p j⟫ < 15083719 / 50000000) :=
  test_sound (fenc_inner h i j) (test_ok hij j.isLt)

theorem _root_.T23.Critical.unit (_ : Critical p) (i : Fin 23) : ‖conf p i‖ = 1 := conf_unit p i

theorem chord_sq (p : P6) (i j : Fin 23) : chord (conf p) i j ^ 2 = 2 - 2 * ⟪conf p i, conf p j⟫ := by
  rw [chord, norm_sub_sq_real, conf_unit, conf_unit]; ring

theorem chord_comm (Y : Config) (i j : Fin 23) : chord Y i j = chord Y j i := norm_sub_rev _ _

/-- All chords exceed 0.708. -/
theorem _root_.T23.Critical.chord_gt (h : Critical p) {i j : Fin 23} (hij : i ≠ j) : 0.708 < chord (conf p) i j := by
  wlog hl : i < j generalizing i j
  · rw [chord_comm]; exact this hij.symm (lt_of_le_of_ne (not_lt.mp hl) hij.symm)
  have b := (pairs h hl).1
  have s := chord_sq p i j
  refine lt_of_pow_lt_pow_left₀ 2 (norm_nonneg _) ?_
  change _ < chord (conf p) i j ^ 2
  rw [s]; norm_num; linarith

/-- The chords of the 63 edges are below 0.8791. -/
theorem _root_.T23.Critical.edge_lt (h : Critical p) {i j : Fin 23} (hij : i ≠ j)
    (e : adjacent refRow i j = true) : chord (conf p) i j < 0.8791 := by
  wlog hl : i < j generalizing i j
  · rw [chord_comm]
    exact this hij.symm (by rw [refRow_symm]; exact e) (lt_of_le_of_ne (not_lt.mp hl) hij.symm)
  have b := (pairs h hl).2.1 (by rw [isEdge_row]; exact e)
  have s := chord_sq p i j
  refine lt_of_pow_lt_pow_left₀ 2 (by norm_num) ?_
  rw [s]; norm_num; linarith

/-- All other chords are above 1.1818. -/
theorem _root_.T23.Critical.nonedge_gt (h : Critical p) {i j : Fin 23} (hij : i ≠ j)
    (e : adjacent refRow i j = false) : 1.1818 < chord (conf p) i j := by
  wlog hl : i < j generalizing i j
  · rw [chord_comm]
    exact this hij.symm (by rw [refRow_symm]; exact e) (lt_of_le_of_ne (not_lt.mp hl) hij.symm)
  have b := (pairs h hl).2.2 (by rw [isEdge_row]; exact e)
  have s := chord_sq p i j
  refine lt_of_pow_lt_pow_left₀ 2 (norm_nonneg _) ?_
  change _ < chord (conf p) i j ^ 2
  rw [s]; norm_num; linarith

theorem _root_.T23.Critical.admissible (h : Critical p) : admissible (conf p) := by
  refine ⟨fun i j e => by_contra fun hij => ?_, h.unit⟩
  have c := h.chord_gt hij
  rw [chord, e, sub_self, norm_zero] at c
  norm_num at c

theorem _root_.T23.Critical.energy_lt (h : Critical p) : F p < 203.93019066287854 := by
  refine (digits h).2.2.trans ?_
  norm_num [e0]

theorem _root_.T23.Critical.energy_lt_U (h : Critical p) : F p < U := by
  refine h.energy_lt.trans ?_
  norm_num [U]

/-- There is an admissible configuration with energy below the threshold `U`. -/
theorem exists_below : ∃ X : Config, admissible X ∧ energy X < U := by
  obtain ⟨p, h⟩ := exists_critical
  exact ⟨conf p, h.admissible, h.energy_lt_U⟩

/-- A minimizer has energy below `U`: the first part of `S07`. -/
theorem _root_.T23.minimizes.energy_lt_U {Y : Config} (hY : minimizes Y) : energy Y < U := by
  obtain ⟨X, h1, h2⟩ := exists_below
  exact (hY.2 X h1).trans_lt h2

end
end T23.Ref
