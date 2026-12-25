import T23.RefCoor
import T23.RefAlign

/-! The second moments of the reference configuration: at least `7.584` in every direction (from the rounded coordinates). -/

namespace T23.Ref.Cert
open Finset
open scoped RealInnerProductSpace

/-- The moments of the rounded coordinates, with the factor `2 ^ 68`. -/
noncomputable def momZ (f g : V3 ℤ → ℤ) : ℤ := ∑ i : Fin 23, f (xP i) * g (xP i)

theorem momZ_ok : (7666666 * 2 ^ 68 ≤ 10 ^ 6 * momZ V3.x V3.x ∧ 7666666 * 2 ^ 68 ≤ 10 ^ 6 * momZ V3.y V3.y ∧
    7666666 * 2 ^ 68 ≤ 10 ^ 6 * momZ V3.z V3.z) ∧
    (|10 ^ 6 * momZ V3.x V3.y| ≤ 41256 * 2 ^ 68 ∧ |10 ^ 6 * momZ V3.x V3.z| ≤ 41256 * 2 ^ 68 ∧
      |10 ^ 6 * momZ V3.y V3.z| ≤ 41256 * 2 ^ 68) := by decide +kernel

private theorem prod_near {x y u v : ℝ} (hx : |x| ≤ 1) (hy : |y| ≤ 1) (hu : |2 ^ 34 * x - u| ≤ 1) (hv : |2 ^ 34 * y - v| ≤ 1) :
    |2 ^ 68 * (x * y) - u * v| ≤ 2 ^ 36 := by
  have hu' : |u| ≤ 2 ^ 34 + 1 := by
    have := abs_sub_abs_le_abs_sub u (2 ^ 34 * x)
    rw [abs_sub_comm, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ 34)] at this
    linarith
  rw [show 2 ^ 68 * (x * y) - u * v = (2 ^ 34 * x - u) * (2 ^ 34 * y) + u * (2 ^ 34 * y - v) by ring]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ 34)]
  have a := mul_le_mul hu (mul_le_mul_of_nonneg_left hy (by positivity : (0 : ℝ) ≤ 2 ^ 34)) (by positivity) zero_le_one
  have b := mul_le_mul hu' hv (abs_nonneg _) (by positivity)
  norm_num at a b ⊢
  linarith

/-- The moments of the configuration are close to those of the rounded coordinates. -/
theorem mom_near {p : Fin 6 → ℝ} (h : Critical p) {f g : V3 ℤ → ℤ} {k l : Fin 3}
    (hf : ∀ i : Fin 23, |2 ^ 34 * conf p i k - f (xP i)| ≤ 1) (hg : ∀ i : Fin 23, |2 ^ 34 * conf p i l - g (xP i)| ≤ 1) :
    |2 ^ 68 * ∑ i, conf p i k * conf p i l - momZ f g| ≤ 23 * 2 ^ 36 := by
  unfold momZ
  push_cast
  rw [mul_sum, ← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum fun i _ => prod_near (abs_coor h i k) (abs_coor h i l) (hf i) (hg i)).trans ?_)
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
  norm_num

end T23.Ref.Cert

open Finset T23.Ref.Cert in
open scoped RealInnerProductSpace in
/-- The second moments of the reference. -/
theorem T23.Critical.frame {p : Fin 6 → ℝ} (h : T23.Critical p) : T23.Ref.Frame 7.584 (T23.conf p) := by
  intro v
  have cx := fun i => (coor h i).1
  have cy := fun i => (coor h i).2.1
  have cz := fun i => (coor h i).2.2
  have xx := (abs_le.mp (mom_near h (f := V3.x) (g := V3.x) (k := 0) (l := 0) cx cx)).1
  have yy := (abs_le.mp (mom_near h (f := V3.y) (g := V3.y) (k := 1) (l := 1) cy cy)).1
  have zz := (abs_le.mp (mom_near h (f := V3.z) (g := V3.z) (k := 2) (l := 2) cz cz)).1
  have xy := abs_le.mp (mom_near h (f := V3.x) (g := V3.y) (k := 0) (l := 1) cx cy)
  have xz := abs_le.mp (mom_near h (f := V3.x) (g := V3.z) (k := 0) (l := 2) cx cz)
  have yz := abs_le.mp (mom_near h (f := V3.y) (g := V3.z) (k := 1) (l := 2) cy cz)
  obtain ⟨⟨m1, m2, m3⟩, m4, m5, m6⟩ := momZ_ok
  have m4 := abs_le.mp m4
  have m5 := abs_le.mp m5
  have m6 := abs_le.mp m6
  have m1 : (7666666 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.x V3.x : ℝ) := by exact_mod_cast m1
  have m2 : (7666666 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.y V3.y : ℝ) := by exact_mod_cast m2
  have m3 : (7666666 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.z V3.z : ℝ) := by exact_mod_cast m3
  have a4 : -(41256 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.x V3.y : ℝ) := by exact_mod_cast m4.1
  have b4 : 10 ^ 6 * (momZ V3.x V3.y : ℝ) ≤ (41256 * 2 ^ 68 : ℝ) := by exact_mod_cast m4.2
  have a5 : -(41256 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.x V3.z : ℝ) := by exact_mod_cast m5.1
  have b5 : 10 ^ 6 * (momZ V3.x V3.z : ℝ) ≤ (41256 * 2 ^ 68 : ℝ) := by exact_mod_cast m5.2
  have a6 : -(41256 * 2 ^ 68 : ℝ) ≤ 10 ^ 6 * (momZ V3.y V3.z : ℝ) := by exact_mod_cast m6.1
  have b6 : 10 ^ 6 * (momZ V3.y V3.z : ℝ) ≤ (41256 * 2 ^ 68 : ℝ) := by exact_mod_cast m6.2
  have e : ∑ i, ⟪conf p i, v⟫ ^ 2 = (∑ i, conf p i 0 * conf p i 0) * v 0 ^ 2 + (∑ i, conf p i 1 * conf p i 1) * v 1 ^ 2 +
      (∑ i, conf p i 2 * conf p i 2) * v 2 ^ 2 + 2 * ((∑ i, conf p i 0 * conf p i 1) * (v 0 * v 1) +
      (∑ i, conf p i 0 * conf p i 2) * (v 0 * v 2) + (∑ i, conf p i 1 * conf p i 2) * (v 1 * v 2)) := by
    simp only [sum_mul, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by rw [T23.Ref.inner_xyz]; ring
  rw [e, norm_xyz]
  generalize (∑ i, conf p i 0 * conf p i 0) = X0 at *
  generalize (∑ i, conf p i 1 * conf p i 1) = X1 at *
  generalize (∑ i, conf p i 2 * conf p i 2) = X2 at *
  generalize (∑ i, conf p i 0 * conf p i 1) = Y0 at *
  generalize (∑ i, conf p i 0 * conf p i 2) = Y1 at *
  generalize (∑ i, conf p i 1 * conf p i 2) = Y2 at *
  have h0 : 7.66666 ≤ X0 := by norm_num at *; linarith
  have h1 : 7.66666 ≤ X1 := by norm_num at *; linarith
  have h2 : 7.66666 ≤ X2 := by norm_num at *; linarith
  have h3 : |Y0| ≤ 0.0413 := abs_le.mpr (by constructor <;> · norm_num at *; linarith)
  have h4 : |Y1| ≤ 0.0413 := abs_le.mpr (by constructor <;> · norm_num at *; linarith)
  have h5 : |Y2| ≤ 0.0413 := abs_le.mpr (by constructor <;> · norm_num at *; linarith)
  have t : ∀ {Y a b : ℝ}, |Y| ≤ 0.0413 → -(0.0413 * ((a ^ 2 + b ^ 2) / 2)) ≤ Y * (a * b) := by
    intro Y a b hY
    have c : |Y * (a * b)| ≤ 0.0413 * ((a ^ 2 + b ^ 2) / 2) := by
      rw [abs_mul]
      refine mul_le_mul hY ?_ (abs_nonneg _) (by norm_num)
      rw [abs_le]
      constructor <;> nlinarith [sq_nonneg (a + b), sq_nonneg (a - b)]
    exact (abs_le.mp c).1
  have t0 := t (a := v 0) (b := v 1) h3
  have t1 := t (a := v 0) (b := v 2) h4
  have t2 := t (a := v 1) (b := v 2) h5
  have s0 := mul_le_mul_of_nonneg_right h0 (sq_nonneg (v 0))
  have s1 := mul_le_mul_of_nonneg_right h1 (sq_nonneg (v 1))
  have s2 := mul_le_mul_of_nonneg_right h2 (sq_nonneg (v 2))
  nlinarith [sq_nonneg (v 0), sq_nonneg (v 1), sq_nonneg (v 2)]
