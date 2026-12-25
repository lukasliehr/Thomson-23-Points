import T23.EightP3S
import T23.EightP3W1
import T23.EightP3W2
import T23.EightP3F1
import T23.EightP3F2
import T23.EightP3F3
import T23.EightP3F4
import T23.EightP3F5
import T23.EightP3F6
import T23.EightP3F7
import T23.EightP3F8
import T23.EightP3F9
import T23.EightP3F10
import T23.EightP3F11
import T23.EightP3F12
import T23.EightP3F13
import T23.EightP3F14
import T23.EightP3F15
import T23.EightP3F16
import T23.EightP3F17

/-! # The certificate f3.npz: n4 0..23, n7 3..23, n8 1..23 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.P3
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 PS16))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 PL16))))))))))))))))
  K := by decide +kernel
theorem st_ok : StarsOK C 22 22 P8 6308228 P8 6308228 0 where
  words := by
    intro h h4 h7; interval_cases h
    · exact s4
    · exact s5
    · exact s6
    · exact words_split s70 s71 s72 s73
  labs := by
    intro h h4 h7; interval_cases h
    · exact l4
    · exact l5
    · exact l6
    · exact l7
  pot8 := p8
  pot9 := p8
  q8 := by decide +kernel
  q9 := by decide +kernel
  v8 := by decide +kernel
  v9 := by decide +kernel
  k9 := by decide +kernel
  big := fun h hh => by
    show g h = g 9 + _ * (h - 9)
    have a : g h = 45371904 + 0 * (h - 9) := by simp only [g, show h ≠ 4 by omega, show h ≠ 5 by omega, show h ≠ 6 by omega, show h ≠ 7 by omega, show h ≠ 8 by omega, if_false]
    rw [a, show g 9 = 45371904 from rfl]
theorem top (h07 : Known) : Shut8 fun x y z => (0 ≤ x ∧ x ≤ 23) ∧ (3 ≤ y ∧ y ≤ 23) ∧ (1 ≤ z ∧ z ≤ 23) := by
  refine shut (G := 536152553) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  show 536152553 ≤ a * 14139480 + b * 20334763 + c * 26530002 + d * 32779418 + e * 39063676
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3
  have hd : d ≤ 10 := by omega
  have he : e ≤ 6 := by omega
  first
  | omega
  | (interval_cases e <;> interval_cases d <;> omega)
end T23.C8.P3
#print axioms T23.C8.P3.top
