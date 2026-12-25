import T23.RefCertP4
import T23.RefSlot

/-! The kinds of the classes of pairs, and the scalar inequalities of all pairs from those of the classes. -/

namespace T23.Ref.Cert
open Finset CaseGeometry

theorem chord_all : ∀ i j : Fin 23, i < j → chordOk i j = true := by decide +kernel

/-- The kind of a class: 0 the edges, 1 the other pairs. -/
def kind (c : ℕ) : ℕ := ([1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1] : List ℕ).getD c 0

theorem kind_lt : ∀ i j : Fin 23, i < j → cls i j < 48 := by decide +kernel
theorem kind_ok : ∀ i j : Fin 23, i < j → kind (cls i j) =
    cond (adjacent refRow i j) 0 1 := by decide +kernel

/-- The chord interval of a kind, in units of `10 ^ (-4)`. -/
def kLo (k : ℕ) : ℕ := ([6000, 9800] : List ℕ).getD k 0
def kHi (c k : ℕ) : ℕ := ([c, 20000] : List ℕ).getD k 0

/-- The scalar inequalities of the classes, for the table `T` of the coefficients. -/
def ClassOk (T g : ℕ) (R2 : ℝ) (c : ℕ) : Prop := ∀ k < 48, ∀ s : ℝ, (sN k : ℝ) < 2 ^ 20 * s → 2 ^ 20 * s < sN k + 2 →
  SlotOK (g / 100) R2 (fun j => wt (CAP.slot 484 T k) j) s ((kLo (kind k) : ℕ) / 10000) ((kHi c (kind k) : ℕ) / 10000)

/-- **The scalar inequalities** of all pairs. -/
theorem slots_all {D : Dat} {g c : ℕ} {R2 : ℝ} {p : Fin 6 → ℝ} (h : Critical p) (ok : ClassOk D.b g R2 c) {i j : Fin 23}
    (hij : i < j) : SlotOK (g / 100) R2 (wf D i j) (chord (conf p) i j) (loC i j) (hiC (c / 10000) i j) := by
  obtain ⟨c1, c2⟩ := chord_in h (chord_all i j hij)
  have o := ok _ (kind_lt i j hij) _ c1 c2
  rw [kind_ok i j hij] at o
  unfold loC hiC
  change SlotOK (g / 100) R2 (fun k => wt (CAP.slot 484 D.b (cls i j)) k) _ _ _
  cases e1 : adjacent refRow i j
  · rw [e1] at o
    simp only [cond_false, kLo, kHi, List.getD_cons_succ, List.getD_cons_zero] at o
    norm_num at o ⊢
    exact o
  · rw [e1] at o
    simp only [cond_true, kLo, kHi, List.getD_cons_zero] at o
    norm_num at o ⊢
    exact o

/-- The constants of the upper bounds of the chords: `C / 2 ^ 34 ≥ hi² - (S / 2 ^ 20)² + 2 ^ (-30)`. -/
def winOk (C S hi : ℕ) : Bool :=
  Nat.ble (Nat.add (Nat.mul (Nat.mul hi hi) 1099511627776) 102400000000) (Nat.add (Nat.mul C 6400000000) (Nat.mul (Nat.mul S S) 100000000))

theorem winOk_sound {C S hi : ℕ} (h : winOk C S hi = true) {s : ℝ} (hs : (S : ℝ) < 2 ^ 20 * s) : WinC C (hi / 10000) s := by
  have h := Nat.le_of_ble_eq_true h
  have h : hi * hi * 1099511627776 + 102400000000 ≤ C * 6400000000 + S * S * 100000000 := h
  have h : (hi : ℝ) * hi * 1099511627776 + 102400000000 ≤ C * 6400000000 + S * S * 100000000 := by exact_mod_cast h
  have s0 : (0 : ℝ) ≤ S := Nat.cast_nonneg _
  have t : (S : ℝ) * S ≤ (2 ^ 20 * s) * (2 ^ 20 * s) := mul_le_mul hs.le hs.le s0 (s0.trans hs.le)
  unfold WinC
  rw [div_pow]
  norm_num at t ⊢
  linarith

/-- The constants of all classes. -/
def WinsOk (T c : ℕ) : Prop := ∀ k < 48, winOk (CAP.slot 40 T k) (sN k) (kHi c (kind k)) = true

theorem win_all {D : Dat} {c : ℕ} {p : Fin 6 → ℝ} (h : Critical p) (ok : WinsOk D.c c) {i j : Fin 23}
    (hij : i < j) : WinC (prD D i j).c (hiC (c / 10000) i j) ‖conf p i - conf p j‖ := by
  have o := winOk_sound (ok _ (kind_lt i j hij)) (chord_in h (chord_all i j hij)).1
  rw [kind_ok i j hij] at o
  have e : hiC (c / 10000) i j = ((kHi c (cond (adjacent refRow i j) 0 1) : ℕ) : ℝ) / 10000 := by
    unfold hiC
    cases e1 : adjacent refRow i j
    · simp only [cond_false, kHi, List.getD_cons_succ, List.getD_cons_zero]; norm_num
    · simp only [cond_true, kHi, List.getD_cons_zero, if_true]
  rw [e]
  exact o

end T23.Ref.Cert
