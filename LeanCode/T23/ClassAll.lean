import T23.GenHull
import T23.GenKa05
import T23.GenKF06
import T23.GenKF15
import T23.GenKF25
import T23.GenKF60
import T23.GenKF61
import T23.GenKF65
import T23.GenKF72
import T23.GenKF73
import T23.GenKF74

/-! # The classes `(n4, n7)` with all degrees at most 7: what the class certificates leave

`certs`: the classes that are excluded by certificates; `srch7`: the 36 classes that are searched. -/
namespace T23
open T23.Gen T23.Cls CaseGeometry

/-- the classes with a certificate -/
def Cert7 (x y : ℕ) : Prop :=
  6 ≤ y ∨ (x = 0 ∧ y = 5) ∨ (x = 1 ∧ y = 5) ∨ (x = 2 ∧ y = 5) ∨ (6 ≤ x ∧ y = 5) ∨ (x = 6 ∧ y = 0) ∨ (x = 6 ∧ y = 1) ∨ (x = 7 ∧ y = 2) ∨ (x = 7 ∧ y = 3) ∨ (7 ≤ x ∧ y = 4)
instance (x y) : Decidable (Cert7 x y) := by unfold Cert7; infer_instance

theorem certs (h07 : Known) : Shut Cert7 := by
  rintro Y hY A h7 (h | h | h | h | h | h | h | h | h | h)
  · exact GenKF06.shut h07 Y hY A h7 h
  · exact GenKa05.shut h07 Y hY A h7 h
  · exact GenKF15.shut h07 Y hY A h7 h
  · exact GenKF25.shut h07 Y hY A h7 h
  · exact GenKF65.shut h07 Y hY A h7 h
  · exact GenKF60.shut h07 Y hY A h7 h
  · exact GenKF61.shut h07 Y hY A h7 h
  · exact GenKF72.shut h07 Y hY A h7 h
  · exact GenKF73.shut h07 Y hY A h7 h
  · exact GenKF74.shut h07 Y hY A h7 h

/-- the classes that are searched -/
def srch7 : List (ℕ × ℕ) := [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (0, 2), (1, 2), (2, 2), (3, 2),
  (4, 2), (5, 2), (6, 2), (0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (3, 5), (4, 5), (5, 5)]

set_option synthInstance.maxSize 1000 in
set_option synthInstance.maxHeartbeats 400000 in
/-- Every class that satisfies the counting equations `n5 = 12 - 2 n4 + n7`, `n6 = 11 + n4 - 2 n7` has a certificate or is searched. -/
theorem cover7 : ∀ x < 12, ∀ y < 12, 2 * x ≤ 12 + y → 2 * y ≤ 11 + x → Cert7 x y ∨ (x, y) ∈ srch7 := by decide +kernel

/-- **The hulls of minimizers are rows of `FL`** as soon as this holds for the searched classes. -/
theorem rows7 (h07 : Known) (deg : SDeg) {FL : List ℕ} (H : ∀ p ∈ srch7, Done FL fun x y => x = p.1 ∧ y = p.2) : AllRows FL := by
  intro Y hY A
  have h7 := deg Y hY A
  obtain ⟨-, -, -, -, e1, e2⟩ := facts h07 hY A h7
  rcases cover7 (Cls.cn A.atlas 0) (by omega) (Cls.cn A.atlas 3) (by omega) (by omega) (by omega) with h | h
  · exact absurd h (certs h07 Y hY A h7)
  · exact H _ h Y hY A h7 ⟨rfl, rfl⟩
end T23
#print axioms T23.rows7
