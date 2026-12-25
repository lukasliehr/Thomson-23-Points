import T23.GenK53S
import T23.GenZero
import T23.GenWScale
import T23.GenC53
import T23.GenK53F1
import T23.GenK53F2
import T23.GenK53F3
import T23.GenK53F4
import T23.GenK53F5
import T23.GenK53F6
import T23.GenK53F7
import T23.GenK53F8
import T23.GenK53F9

/-! # The classes n4 = 5..5, n7 = 3..3:  is impossible -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.GenK53
open T23.Cls T23.Face T23.Face.K

theorem ok : C.OK O where
  small := by decide
  len := by decide
  side := ⟨by decide, sS, sL⟩
  out := outer_of ou
  lam := by decide +kernel
  vb := (vecs_sound ve).1
  vx := (vecs_sound ve).2.1
  edge := (vecs_sound ve).2.2
  symm := sy
  n := by decide
  Q := by decide +kernel
  full := full_of (by decide +kernel) co
  goodS := (goodS_add PS0 (goodS_add PS1 (goodS_add PS2 (goodS_add PS3 (goodS_add PS4 (goodS_add PS5 (goodS_add PS6 (goodS_add PS7 PS8))))))))
  goodL := (goodL_add PL0 (goodL_add PL1 (goodL_add PL2 (goodL_add PL3 (goodL_add PL4 (goodL_add PL5 (goodL_add PL6 (goodL_add PL7 PL8))))))))
  K := by decide +kernel
  lab := by
    intro d hd; simp only [O, List.mem_cons, List.not_mem_nil, or_false] at hd
    rcases hd with rfl | rfl | rfl | rfl
    · exact labs_sound l4
    · exact labs_sound l5
    · exact labs_sound l6
    · exact labs_sound l7
theorem wo : WordsOK nn O C.D C.Lb C.B C.V C.u Kh where
  room := by decide +kernel
  ok := by
    intro d hd; simp only [O, List.mem_cons, List.not_mem_nil, or_false] at hd
    rcases hd with rfl | rfl | rfl | rfl
    · exact s4
    · exact s5
    · exact s6
    · exact s7
/-- the certificate gives the table of the search -/
theorem slk : Gen.Slack C O nn Kh 5 3 Gen.C53.CK.B Gen.C53.CK.t where
  ok := ok
  W := wo
  hO := by decide
  n0 := rfl
  n1 := rfl
  n2 := rfl
  n3 := rfl
  u := by decide
  sl := by decide +kernel
  bud := by decide +kernel
/-- the hull is one of the list -/
theorem among (h07 : Known) : Gen.Among Gen.C53.HH Gen.C53.nH 5 3 :=
  GenW.search_scaled h07 Gen.C53.search Gen.C53.good slk Gen.C53.scale rfl rfl Gen.none9_noH (by
    intro E hE; simp only [Gen.C53.D, List.mem_cons, List.not_mem_nil, or_false] at hE)
end T23.GenK53
#print axioms T23.GenK53.among
