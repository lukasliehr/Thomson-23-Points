import T23.EightQ02S
import T23.EightQ02W1
import T23.EightQ02W2
import T23.EightQ02W3
import T23.EightQ02W4
import T23.EightQ02F1
import T23.EightQ02F2
import T23.EightQ02F3
import T23.EightQ02F4
import T23.EightQ02F5
import T23.EightQ02F6
import T23.EightQ02F7
import T23.EightQ02F8
import T23.EightQ02F9
import T23.EightQ02F10
import T23.EightQ02F11
import T23.EightQ02F12
import T23.EightQ02F13
import T23.EightQ02F14
import T23.EightQ02F15
import T23.EightQ02F16
import T23.EightQ02F17
import T23.EightQ02F18
import T23.EightQ02F19
import T23.EightQ02F20
import T23.EightQ02F21
import T23.EightQ02F22
import T23.EightQ02F23
import T23.EightQ02F24
import T23.EightQ02F25
import T23.EightQ02F26
import T23.EightQ02F27
import T23.EightQ02F28
import T23.EightQ02F29
import T23.EightQ02F30

/-! # The certificate f02.npz: n4 0..1, n7 2..2, n8 1..1 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Q02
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 (goodS_add PS16 (goodS_add PS17 (goodS_add PS18 (goodS_add PS19 (goodS_add PS20 (goodS_add PS21 (goodS_add PS22 (goodS_add PS23 (goodS_add PS24 (goodS_add PS25 (goodS_add PS26 (goodS_add PS27 (goodS_add PS28 PS29)))))))))))))))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 (goodL_add PL16 (goodL_add PL17 (goodL_add PL18 (goodL_add PL19 (goodL_add PL20 (goodL_add PL21 (goodL_add PL22 (goodL_add PL23 (goodL_add PL24 (goodL_add PL25 (goodL_add PL26 (goodL_add PL27 (goodL_add PL28 PL29)))))))))))))))))))))))))))))
  K := by decide +kernel
def Kc : Nat → Nat := fun h => if h = 4 then 50594816 else if h = 5 then 50660609 else if h = 6 then 50595329 else if h = 7 then 33883905 else if h = 8 then 33884161 else 0
def nn : Nat → Nat := fun e => [1, 16, 5, 3].getD e 0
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
theorem top (h07 : Known) : Shut8 fun x y z => (0 ≤ x ∧ x ≤ 1) ∧ (2 ≤ y ∧ y ≤ 2) ∧ (1 ≤ z ∧ z ≤ 1) := by
  refine shut_cap (G := 536030466) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3
  refine ⟨⟨.inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide)⟩, ?_, ?_⟩
  · show a ≤ 1 ∧ b ≤ 16 ∧ c ≤ 5 ∧ d + e ≤ 3; omega
  · show 536030466 ≤ a * 14199643 + b * 20351355 + c * 26503082 + d * 32709592 + e * 38977274; omega
end T23.C8.Q02
#print axioms T23.C8.Q02.top
