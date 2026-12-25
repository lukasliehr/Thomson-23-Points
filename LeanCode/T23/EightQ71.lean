import T23.EightQ71S
import T23.EightQ71W1
import T23.EightQ71W2
import T23.EightQ71W3
import T23.EightQ71W4
import T23.EightQ71F1
import T23.EightQ71F2
import T23.EightQ71F3
import T23.EightQ71F4
import T23.EightQ71F5
import T23.EightQ71F6
import T23.EightQ71F7
import T23.EightQ71F8
import T23.EightQ71F9
import T23.EightQ71F10
import T23.EightQ71F11
import T23.EightQ71F12
import T23.EightQ71F13
import T23.EightQ71F14
import T23.EightQ71F15
import T23.EightQ71F16
import T23.EightQ71F17
import T23.EightQ71F18
import T23.EightQ71F19
import T23.EightQ71F20
import T23.EightQ71F21
import T23.EightQ71F22
import T23.EightQ71F23
import T23.EightQ71F24
import T23.EightQ71F25

/-! # The certificate f71.npz: n4 7..7, n7 1..1, n8 1..1 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Q71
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 (goodS_add PS16 (goodS_add PS17 (goodS_add PS18 (goodS_add PS19 (goodS_add PS20 (goodS_add PS21 (goodS_add PS22 (goodS_add PS23 PS24))))))))))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 (goodL_add PL16 (goodL_add PL17 (goodL_add PL18 (goodL_add PL19 (goodL_add PL20 (goodL_add PL21 (goodL_add PL22 (goodL_add PL23 PL24))))))))))))))))))))))))
  K := by decide +kernel
def Kc : Nat → Nat := fun h => if h = 4 then 33816836 else if h = 5 then 33882117 else if h = 6 then 33947910 else if h = 7 then 17236231 else if h = 8 then 17301767 else 0
def nn : Nat → Nat := fun e => [7, 1, 13, 2].getD e 0
theorem st_ok : CapOK C [4, 5, 6, 7, 8] nn Kc where
  z := rfl
  small := by decide
  room := by decide +kernel
  words := by
    intro h hh; simp only [List.mem_cons, List.not_mem_nil, or_false] at hh; rcases hh with rfl | rfl | rfl | rfl | rfl
    · exact s4
    · exact s5
    · exact s6
    · exact words_splitK (.inr s70) (.inr s71) (.inr s72) (.inr s73)
    · exact words_splitK (.inr s80) (.inr s81) (.inr s82) (.inr s83)
  labs := by
    intro h hh; simp only [List.mem_cons, List.not_mem_nil, or_false] at hh; rcases hh with rfl | rfl | rfl | rfl | rfl
    · exact l4
    · exact l5
    · exact l6
    · exact l7
    · exact l8
  big := by decide +kernel
/-- one vertex of degree 8, all others at most 7 -/
theorem top (h07 : Known) : Shut8 fun x y z => (7 ≤ x ∧ x ≤ 7) ∧ (1 ≤ y ∧ y ≤ 1) ∧ (1 ≤ z ∧ z ≤ 1) := by
  refine shut_cap (G := 534212240) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3
  refine ⟨⟨.inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide)⟩, ?_, ?_⟩
  · show a ≤ 7 ∧ b ≤ 1 ∧ c ≤ 13 ∧ d + e ≤ 2; omega
  · show 534212240 ≤ a * 14566255 + b * 20393401 + c * 26278374 + d * 32144927 + e * 38091265; omega
end T23.C8.Q71
#print axioms T23.C8.Q71.top
