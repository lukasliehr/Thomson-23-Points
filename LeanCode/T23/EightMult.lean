import T23.EightMultS
import T23.EightMultW1
import T23.EightMultW2
import T23.EightMultF1
import T23.EightMultF2
import T23.EightMultF3
import T23.EightMultF4
import T23.EightMultF5
import T23.EightMultF6
import T23.EightMultF7
import T23.EightMultF8
import T23.EightMultF9
import T23.EightMultF10
import T23.EightMultF11
import T23.EightMultF12
import T23.EightMultF13
import T23.EightMultF14
import T23.EightMultF15
import T23.EightMultF16
import T23.EightMultF17
import T23.EightMultF18
import T23.EightMultF19
import T23.EightMultF20
import T23.EightMultF21
import T23.EightMultF22
import T23.EightMultF23
import T23.EightMultF24
import T23.EightMultF25
import T23.EightMultF26
import T23.EightMultF27
import T23.EightMultF28
import T23.EightMultF29
import T23.EightMultF30
import T23.EightMultF31
import T23.EightMultF32

/-! # The certificate fmult.npz: n4 0..23, n7 0..23, n8 2..23 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Mult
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 (goodS_add PS16 (goodS_add PS17 (goodS_add PS18 (goodS_add PS19 (goodS_add PS20 (goodS_add PS21 (goodS_add PS22 (goodS_add PS23 (goodS_add PS24 (goodS_add PS25 (goodS_add PS26 (goodS_add PS27 (goodS_add PS28 (goodS_add PS29 (goodS_add PS30 PS31)))))))))))))))))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 (goodL_add PL16 (goodL_add PL17 (goodL_add PL18 (goodL_add PL19 (goodL_add PL20 (goodL_add PL21 (goodL_add PL22 (goodL_add PL23 (goodL_add PL24 (goodL_add PL25 (goodL_add PL26 (goodL_add PL27 (goodL_add PL28 (goodL_add PL29 (goodL_add PL30 PL31)))))))))))))))))))))))))))))))
  K := by decide +kernel
theorem st_ok : StarsOK C 26 26 P8 6129138 P8 6129138 0 where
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
    have a : g h = 44618157 + 0 * (h - 9) := by simp only [g, show h ≠ 4 by omega, show h ≠ 5 by omega, show h ≠ 6 by omega, show h ≠ 7 by omega, show h ≠ 8 by omega, if_false]
    rw [a, show g 9 = 44618157 from rfl]
theorem top (h07 : Known) : Shut8 fun x y z => (0 ≤ x ∧ x ≤ 23) ∧ (0 ≤ y ∧ y ≤ 23) ∧ (2 ≤ z ∧ z ≤ 23) := by
  refine shut (G := 534860278) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  show 534860278 ≤ a * 14407553 + b * 20381490 + c * 26355680 + d * 32331676 + e * 38489019
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3; omega
end T23.C8.Mult
#print axioms T23.C8.Mult.top
