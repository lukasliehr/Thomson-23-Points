import T23.EightNineS
import T23.EightNineW1
import T23.EightNineW2
import T23.EightNineF1
import T23.EightNineF2
import T23.EightNineF3
import T23.EightNineF4
import T23.EightNineF5
import T23.EightNineF6
import T23.EightNineF7
import T23.EightNineF8
import T23.EightNineF9
import T23.EightNineF10
import T23.EightNineF11
import T23.EightNineF12
import T23.EightNineF13
import T23.EightNineF14
import T23.EightNineF15
import T23.EightNineF16
import T23.EightNineF17
import T23.EightNineF18
import T23.EightNineF19
import T23.EightNineF20
import T23.EightNineF21
import T23.EightNineF22
import T23.EightNineF23
import T23.EightNineF24
import T23.EightNineF25
import T23.EightNineF26
import T23.EightNineF27
import T23.EightNineF28
import T23.EightNineF29
import T23.EightNineF30
import T23.EightNineF31
import T23.EightNineF32

/-! # The certificate fnine.npz: a vertex of degree 9 or more -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Nine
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
theorem st_ok : StarsOK C 26 26 P8 5854844 P8 5854844 5688975 where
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
    have a : g h = 43558044 + 5688975 * (h - 9) := by simp only [g, show h ≠ 4 by omega, show h ≠ 5 by omega, show h ≠ 6 by omega, show h ≠ 7 by omega, show h ≠ 8 by omega, if_false]
    rw [a, show g 9 = 43558044 from rfl]
theorem low : ∀ h, 4 ≤ h → 14774413 + 5688975 * h ≤ g h + 4 * 5688975 := by
  intro h h4; unfold g; split_ifs <;> omega
theorem hi : ∀ h, 4 ≤ h → 9 ≤ h → 14774413 + 5688975 * h + 338756 ≤ g h + 4 * 5688975 := by
  intro h h4 h8; unfold g; split_ifs <;> omega
/-- every hull degree of a minimizer is below 9 -/
theorem top (h07 : Known) : ∀ Y, minimizes Y → ∀ (A : CaseGeometry.Faceted Y) (v : Label), (A.atlas.nbr v).card < 9 :=
  card_lt (α := 14774413) (t := 5688975) (δ := 338756) ok st_ok low hi (by decide +kernel) h07
end T23.C8.Nine
#print axioms T23.C8.Nine.top
