import T23.GenP31S
import T23.GenP31V1
import T23.GenP31V2
import T23.GenP31W1
import T23.GenP31W2
import T23.GenP31W3
import T23.GenP31W4
import T23.GenP31F1
import T23.GenP31F2
import T23.GenP31F3
import T23.GenP31F4
import T23.GenP31F5
import T23.GenP31F6
import T23.GenP31F7
import T23.GenP31F8
import T23.GenP31F9
import T23.GenP31F10
import T23.GenP31F11
import T23.GenP31F12
import T23.GenP31F13
import T23.GenP31F14
import T23.GenP31F15
import T23.GenP31F16
import T23.GenP31F17
import T23.GenP31F18
import T23.GenP31F19
import T23.GenP31F20
import T23.GenP31F21
import T23.GenP31F22
import T23.GenP31F23
import T23.GenP31F24
import T23.GenP31F25
import T23.GenP31F26
import T23.GenP31F27
import T23.GenP31F28
import T23.GenP31F29
import T23.GenP31F30
import T23.GenP31F31
import T23.GenP31F32
import T23.GenP31F33
import T23.GenP31F34
import T23.GenP31F35
import T23.GenP31F36
import T23.GenP31F37
import T23.GenP31F38
import T23.GenP31F39
import T23.GenP31F40
import T23.GenP31F41
import T23.GenP31F42
import T23.GenP31F43
import T23.GenP31F44
import T23.GenP31F45
import T23.GenP31F46
import T23.GenP31F47
import T23.GenP31F48
import T23.GenP31F49
import T23.GenP31F50
import T23.GenP31F51
import T23.GenP31F52
import T23.GenP31F53
import T23.GenP31F54
import T23.GenP31F55
import T23.GenP31F56
import T23.GenP31F57
import T23.GenP31F58
import T23.GenP31F59
import T23.GenP31F60
import T23.GenP31F61
import T23.GenP31F62
import T23.GenP31F63
import T23.GenP31F64
import T23.GenP31F65
import T23.GenP31F66
import T23.GenP31F67
import T23.GenP31F68
import T23.GenP31F69
import T23.GenP31F70
import T23.GenP31F71
import T23.GenP31F72
import T23.GenP31F73
import T23.GenP31F74
import T23.GenP31F75
import T23.GenP31F76
import T23.GenP31F77
import T23.GenP31F78
import T23.GenP31F79
import T23.GenP31F80
import T23.GenP31F81

/-! # The certificate y31.npz: n4 3..3, n7 1..1, n8 1..1 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.P31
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 (goodS_add PS16 (goodS_add PS17 (goodS_add PS18 (goodS_add PS19 (goodS_add PS20 (goodS_add PS21 (goodS_add PS22 (goodS_add PS23 (goodS_add PS24 (goodS_add PS25 (goodS_add PS26 (goodS_add PS27 (goodS_add PS28 (goodS_add PS29 (goodS_add PS30 (goodS_add PS31 (goodS_add PS32 (goodS_add PS33 (goodS_add PS34 (goodS_add PS35 (goodS_add PS36 (goodS_add PS37 (goodS_add PS38 (goodS_add PS39 (goodS_add PS40 (goodS_add PS41 (goodS_add PS42 (goodS_add PS43 (goodS_add PS44 (goodS_add PS45 (goodS_add PS46 (goodS_add PS47 (goodS_add PS48 (goodS_add PS49 (goodS_add PS50 (goodS_add PS51 (goodS_add PS52 (goodS_add PS53 (goodS_add PS54 (goodS_add PS55 (goodS_add PS56 (goodS_add PS57 (goodS_add PS58 (goodS_add PS59 (goodS_add PS60 (goodS_add PS61 (goodS_add PS62 (goodS_add PS63 (goodS_add PS64 (goodS_add PS65 (goodS_add PS66 (goodS_add PS67 (goodS_add PS68 (goodS_add PS69 (goodS_add PS70 (goodS_add PS71 (goodS_add PS72 (goodS_add PS73 (goodS_add PS74 (goodS_add PS75 (goodS_add PS76 (goodS_add PS77 (goodS_add PS78 (goodS_add PS79 PS80))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 (goodL_add PL16 (goodL_add PL17 (goodL_add PL18 (goodL_add PL19 (goodL_add PL20 (goodL_add PL21 (goodL_add PL22 (goodL_add PL23 (goodL_add PL24 (goodL_add PL25 (goodL_add PL26 (goodL_add PL27 (goodL_add PL28 (goodL_add PL29 (goodL_add PL30 (goodL_add PL31 (goodL_add PL32 (goodL_add PL33 (goodL_add PL34 (goodL_add PL35 (goodL_add PL36 (goodL_add PL37 (goodL_add PL38 (goodL_add PL39 (goodL_add PL40 (goodL_add PL41 (goodL_add PL42 (goodL_add PL43 (goodL_add PL44 (goodL_add PL45 (goodL_add PL46 (goodL_add PL47 (goodL_add PL48 (goodL_add PL49 (goodL_add PL50 (goodL_add PL51 (goodL_add PL52 (goodL_add PL53 (goodL_add PL54 (goodL_add PL55 (goodL_add PL56 (goodL_add PL57 (goodL_add PL58 (goodL_add PL59 (goodL_add PL60 (goodL_add PL61 (goodL_add PL62 (goodL_add PL63 (goodL_add PL64 (goodL_add PL65 (goodL_add PL66 (goodL_add PL67 (goodL_add PL68 (goodL_add PL69 (goodL_add PL70 (goodL_add PL71 (goodL_add PL72 (goodL_add PL73 (goodL_add PL74 (goodL_add PL75 (goodL_add PL76 (goodL_add PL77 (goodL_add PL78 (goodL_add PL79 PL80))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
  K := by decide +kernel
def Kc : Nat → Nat := fun h => if h = 4 then 33817602 else if h = 5 then 33883395 else if h = 6 then 33949187 else if h = 7 then 17237763 else if h = 8 then 17303555 else 0
def nn : Nat → Nat := fun e => [3, 9, 9, 2].getD e 0
theorem st_ok : CapV C [4, 5, 6, 7, 8] nn Kc where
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
/-- **The prices of the certificate are valid**: 3 vertices of degree 4, 1 of degree 7 and one of degree 8 -/
theorem price (h07 : Known) : Gen.Price8 Gen.E31.C0 3 1 := by
  refine Gen.price8_of (G := 535085547) (B := Gen.E31.C0.B) (t := Gen.E31.C0.t) ok st_ok (by decide) ?_ (by decide +kernel) ?_ h07
  · intro h hh; simp only [List.mem_cons, List.not_mem_nil, or_false] at hh; rcases hh with rfl | rfl | rfl | rfl | rfl
    · exact v4
    · exact v5
    · exact v6
    · exact v7
    · exact v8
  · intro x y h1 h2
    refine ⟨⟨.inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide), by decide⟩, ?_, ?_⟩
    · show 3 ≤ 3 ∧ x ≤ 9 ∧ y ≤ 9 ∧ 1 + 1 ≤ 2; omega
    · show 535085547 ≤ 3 * 14414501 + x * 20393264 + y * 26375959 + 1 * 32408024 + 1 * 38511013; omega
end T23.C8.P31
#print axioms T23.C8.P31.price
