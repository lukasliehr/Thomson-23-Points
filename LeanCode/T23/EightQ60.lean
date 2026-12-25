import T23.EightQ60S
import T23.EightQ60W1
import T23.EightQ60W2
import T23.EightQ60F1
import T23.EightQ60F2
import T23.EightQ60F3
import T23.EightQ60F4
import T23.EightQ60F5
import T23.EightQ60F6
import T23.EightQ60F7
import T23.EightQ60F8
import T23.EightQ60F9
import T23.EightQ60F10
import T23.EightQ60F11
import T23.EightQ60F12

/-! # The certificate f60.npz: n4 6..7, n7 0..0, n8 1..1 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Q60
open T23.Cls T23.Face T23.Face.K

theorem ok : OK C where
  len := by decide
  side := ⟨by decide, sS, sL⟩
  out := outer_of ou
  lam := by decide +kernel
  vb := (vecs_sound ve).1
  vx := fun c hc o ho => (vecs_sound ve).2.1 c (by revert hc; revert c; decide) o (by revert ho; revert o; decide)
  edge := fun c hc o ho => (vecs_sound ve).2.2 c (by revert hc; revert c; decide) o (by revert ho; revert o; decide)
  symm := sy
  n := by decide
  Q := by decide +kernel
  full := full_of (by decide +kernel) co
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 PS11)))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 PL11)))))))))))
  K := by decide +kernel
def Kc : Nat → Nat := fun h => if h = 4 then 17039876 else if h = 5 then 17105157 else if h = 6 then 17170950 else if h = 8 then 524807 else 0
def nn : Nat → Nat := fun e => [7, 2, 15, 1].getD e 0
theorem st_ok : CapOK C [4, 5, 6, 8] nn Kc where
  z := rfl
  small := by decide
  room := by decide +kernel
  words := by
    intro h hh; simp only [List.mem_cons, List.not_mem_nil, or_false] at hh; rcases hh with rfl | rfl | rfl | rfl
    · exact s4
    · exact s5
    · exact s6
    · exact words_splitK (.inr s80) (.inr s81) (.inr s82) (.inl rfl)
  labs := by
    intro h hh; simp only [List.mem_cons, List.not_mem_nil, or_false] at hh; rcases hh with rfl | rfl | rfl | rfl
    · exact l4
    · exact l5
    · exact l6
    · exact l8
  big := by decide +kernel
/-- one vertex of degree 8, all others at most 7 -/
theorem top (h07 : Known) : Shut8 fun x y z => (6 ≤ x ∧ x ≤ 7) ∧ (0 ≤ y ∧ y ≤ 0) ∧ (1 ≤ z ∧ z ≤ 1) := by
  refine shut_cap (G := 534089264) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3
  refine ⟨⟨.inl (by decide), .inl (by decide), .inl (by decide), .inr (by omega), .inl (by decide)⟩, ?_, ?_⟩
  · show a ≤ 7 ∧ b ≤ 2 ∧ c ≤ 15 ∧ d + e ≤ 1; omega
  · show 534089264 ≤ a * 14529212 + b * 20379717 + c * 26285829 + d * 0 + e * 38152952; omega
end T23.C8.Q60
#print axioms T23.C8.Q60.top
