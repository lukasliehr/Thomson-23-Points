import T23.EightQ42S
import T23.EightQ42W1
import T23.EightQ42W2
import T23.EightQ42W3
import T23.EightQ42W4
import T23.EightQ42F1
import T23.EightQ42F2
import T23.EightQ42F3
import T23.EightQ42F4
import T23.EightQ42F5
import T23.EightQ42F6
import T23.EightQ42F7
import T23.EightQ42F8
import T23.EightQ42F9
import T23.EightQ42F10
import T23.EightQ42F11
import T23.EightQ42F12
import T23.EightQ42F13
import T23.EightQ42F14
import T23.EightQ42F15
import T23.EightQ42F16
import T23.EightQ42F17
import T23.EightQ42F18
import T23.EightQ42F19
import T23.EightQ42F20
import T23.EightQ42F21
import T23.EightQ42F22
import T23.EightQ42F23
import T23.EightQ42F24
import T23.EightQ42F25
import T23.EightQ42F26
import T23.EightQ42F27
import T23.EightQ42F28
import T23.EightQ42F29
import T23.EightQ42F30
import T23.EightQ42F31
import T23.EightQ42F32
import T23.EightQ42F33
import T23.EightQ42F34
import T23.EightQ42F35
import T23.EightQ42F36
import T23.EightQ42F37
import T23.EightQ42F38
import T23.EightQ42F39
import T23.EightQ42F40
import T23.EightQ42F41
import T23.EightQ42F42
import T23.EightQ42F43
import T23.EightQ42F44
import T23.EightQ42F45
import T23.EightQ42F46
import T23.EightQ42F47
import T23.EightQ42F48
import T23.EightQ42F49
import T23.EightQ42F50
import T23.EightQ42F51
import T23.EightQ42F52
import T23.EightQ42F53
import T23.EightQ42F54
import T23.EightQ42F55
import T23.EightQ42F56
import T23.EightQ42F57
import T23.EightQ42F58
import T23.EightQ42F59
import T23.EightQ42F60
import T23.EightQ42F61
import T23.EightQ42F62
import T23.EightQ42F63
import T23.EightQ42F64
import T23.EightQ42F65
import T23.EightQ42F66
import T23.EightQ42F67
import T23.EightQ42F68
import T23.EightQ42F69
import T23.EightQ42F70
import T23.EightQ42F71
import T23.EightQ42F72
import T23.EightQ42F73
import T23.EightQ42F74
import T23.EightQ42F75
import T23.EightQ42F76
import T23.EightQ42F77
import T23.EightQ42F78
import T23.EightQ42F79
import T23.EightQ42F80
import T23.EightQ42F81
import T23.EightQ42F82
import T23.EightQ42F83
import T23.EightQ42F84
import T23.EightQ42F85
import T23.EightQ42F86
import T23.EightQ42F87
import T23.EightQ42F88
import T23.EightQ42F89
import T23.EightQ42F90
import T23.EightQ42F91
import T23.EightQ42F92
import T23.EightQ42F93
import T23.EightQ42F94
import T23.EightQ42F95
import T23.EightQ42F96
import T23.EightQ42F97
import T23.EightQ42F98
import T23.EightQ42F99
import T23.EightQ42F100
import T23.EightQ42F101
import T23.EightQ42F102
import T23.EightQ42F103
import T23.EightQ42F104
import T23.EightQ42F105
import T23.EightQ42F106
import T23.EightQ42F107

/-! # The certificate y423.npz: n4 4..4, n7 2..2, n8 1..1 -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.C8.Q42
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
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 (goodS_add PS8 (goodS_add PS9 (goodS_add PS10 (goodS_add PS11 (goodS_add PS12 (goodS_add PS13 (goodS_add PS14 (goodS_add PS15 (goodS_add PS16 (goodS_add PS17 (goodS_add PS18 (goodS_add PS19 (goodS_add PS20 (goodS_add PS21 (goodS_add PS22 (goodS_add PS23 (goodS_add PS24 (goodS_add PS25 (goodS_add PS26 (goodS_add PS27 (goodS_add PS28 (goodS_add PS29 (goodS_add PS30 (goodS_add PS31 (goodS_add PS32 (goodS_add PS33 (goodS_add PS34 (goodS_add PS35 (goodS_add PS36 (goodS_add PS37 (goodS_add PS38 (goodS_add PS39 (goodS_add PS40 (goodS_add PS41 (goodS_add PS42 (goodS_add PS43 (goodS_add PS44 (goodS_add PS45 (goodS_add PS46 (goodS_add PS47 (goodS_add PS48 (goodS_add PS49 (goodS_add PS50 (goodS_add PS51 (goodS_add PS52 (goodS_add PS53 (goodS_add PS54 (goodS_add PS55 (goodS_add PS56 (goodS_add PS57 (goodS_add PS58 (goodS_add PS59 (goodS_add PS60 (goodS_add PS61 (goodS_add PS62 (goodS_add PS63 (goodS_add PS64 (goodS_add PS65 (goodS_add PS66 (goodS_add PS67 (goodS_add PS68 (goodS_add PS69 (goodS_add PS70 (goodS_add PS71 (goodS_add PS72 (goodS_add PS73 (goodS_add PS74 (goodS_add PS75 (goodS_add PS76 (goodS_add PS77 (goodS_add PS78 (goodS_add PS79 (goodS_add PS80 (goodS_add PS81 (goodS_add PS82 (goodS_add PS83 (goodS_add PS84 (goodS_add PS85 (goodS_add PS86 (goodS_add PS87 (goodS_add PS88 (goodS_add PS89 (goodS_add PS90 (goodS_add PS91 (goodS_add PS92 (goodS_add PS93 (goodS_add PS94 (goodS_add PS95 (goodS_add PS96 (goodS_add PS97 (goodS_add PS98 (goodS_add PS99 (goodS_add PS100 (goodS_add PS101 (goodS_add PS102 (goodS_add PS103 (goodS_add PS104 (goodS_add PS105 PS106))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 (goodL_add PL8 (goodL_add PL9 (goodL_add PL10 (goodL_add PL11 (goodL_add PL12 (goodL_add PL13 (goodL_add PL14 (goodL_add PL15 (goodL_add PL16 (goodL_add PL17 (goodL_add PL18 (goodL_add PL19 (goodL_add PL20 (goodL_add PL21 (goodL_add PL22 (goodL_add PL23 (goodL_add PL24 (goodL_add PL25 (goodL_add PL26 (goodL_add PL27 (goodL_add PL28 (goodL_add PL29 (goodL_add PL30 (goodL_add PL31 (goodL_add PL32 (goodL_add PL33 (goodL_add PL34 (goodL_add PL35 (goodL_add PL36 (goodL_add PL37 (goodL_add PL38 (goodL_add PL39 (goodL_add PL40 (goodL_add PL41 (goodL_add PL42 (goodL_add PL43 (goodL_add PL44 (goodL_add PL45 (goodL_add PL46 (goodL_add PL47 (goodL_add PL48 (goodL_add PL49 (goodL_add PL50 (goodL_add PL51 (goodL_add PL52 (goodL_add PL53 (goodL_add PL54 (goodL_add PL55 (goodL_add PL56 (goodL_add PL57 (goodL_add PL58 (goodL_add PL59 (goodL_add PL60 (goodL_add PL61 (goodL_add PL62 (goodL_add PL63 (goodL_add PL64 (goodL_add PL65 (goodL_add PL66 (goodL_add PL67 (goodL_add PL68 (goodL_add PL69 (goodL_add PL70 (goodL_add PL71 (goodL_add PL72 (goodL_add PL73 (goodL_add PL74 (goodL_add PL75 (goodL_add PL76 (goodL_add PL77 (goodL_add PL78 (goodL_add PL79 (goodL_add PL80 (goodL_add PL81 (goodL_add PL82 (goodL_add PL83 (goodL_add PL84 (goodL_add PL85 (goodL_add PL86 (goodL_add PL87 (goodL_add PL88 (goodL_add PL89 (goodL_add PL90 (goodL_add PL91 (goodL_add PL92 (goodL_add PL93 (goodL_add PL94 (goodL_add PL95 (goodL_add PL96 (goodL_add PL97 (goodL_add PL98 (goodL_add PL99 (goodL_add PL100 (goodL_add PL101 (goodL_add PL102 (goodL_add PL103 (goodL_add PL104 (goodL_add PL105 PL106))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
  K := by decide +kernel
def Kc : Nat → Nat := fun h => if h = 4 then 50594819 else if h = 5 then 50660612 else if h = 6 then 50726404 else if h = 7 then 34014980 else if h = 8 then 34080772 else 0
def nn : Nat → Nat := fun e => [4, 8, 8, 3].getD e 0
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
theorem top (h07 : Known) : Shut8 fun x y z => (4 ≤ x ∧ x ≤ 4) ∧ (2 ≤ y ∧ y ≤ 2) ∧ (1 ≤ z ∧ z ≤ 1) := by
  refine shut_cap (G := 535147190) ok st_ok (by decide +kernel) ?_ h07
  intro a b c d e h1 h2 h3
  obtain ⟨⟨h4, h5⟩, ⟨h6, h7⟩, h8, h9⟩ := h3
  refine ⟨⟨.inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide), .inl (by decide)⟩, ?_, ?_⟩
  · show a ≤ 4 ∧ b ≤ 8 ∧ c ≤ 8 ∧ d + e ≤ 3; omega
  · show 535147190 ≤ a * 14415916 + b * 20395297 + c * 26376041 + d * 32406278 + e * 38500266; omega
end T23.C8.Q42
#print axioms T23.C8.Q42.top
