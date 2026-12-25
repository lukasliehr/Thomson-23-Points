import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenC02U0
import T23.GenC02U1

/-! # Class 02: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C02
open Hull27 Finset

theorem good : goodHulls HH nH 0 = true := by decide +kernel
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_0 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_0
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_0
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_0
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_0
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem c4 : (⟨R4, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a4_0
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem c5 : (⟨R5, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a5_0
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_0
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem c7 : (⟨R7, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a7_0
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem c8 : (⟨R8, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a8_0
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem c9 : (⟨R9, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a9_0
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem c10 : (⟨R10, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a10_0
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem c11 : (⟨R11, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a11_0
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem c12 : (⟨R12, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a12_0
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem c13 : (⟨R13, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a13_0
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem c14 : (⟨R14, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a14_0
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem c15 : (⟨R15, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a15_0
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem c16 : (⟨R16, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a16_0
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem c17 : (⟨R17, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a17_0
theorem a18_0 : Closes C0 J w18_0 b18_0 h18_0 := unit_shut u18_0 trivial
theorem c18 : (⟨R18, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a18_0
theorem a19_0 : Closes C0 J w19_0 b19_0 h19_0 := unit_shut u19_0 trivial
theorem c19 : (⟨R19, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a19_0
theorem a20_0 : Closes C0 J w20_0 b20_0 h20_0 := unit_shut u20_0 trivial
theorem c20 : (⟨R20, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a20_0
theorem a21_0 : Closes C0 J w21_0 b21_0 h21_0 := unit_shut u21_0 trivial
theorem c21 : (⟨R21, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a21_0
theorem a22_0 : Closes C0 J w22_0 b22_0 h22_0 := unit_shut u22_0 trivial
theorem c22 : (⟨R22, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a22_0
theorem a23_0 : Closes C0 J w23_0 b23_0 h23_0 := unit_shut u23_0 trivial
theorem c23 : (⟨R23, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a23_0
theorem a24_0 : Closes C0 J w24_0 b24_0 h24_0 := unit_shut u24_0 trivial
theorem c24 : (⟨R24, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a24_0
theorem a25_0 : Closes C0 J w25_0 b25_0 h25_0 := unit_shut u25_0 trivial
theorem c25 : (⟨R25, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a25_0
theorem a26_0 : Closes C0 J w26_0 b26_0 h26_0 := unit_shut u26_0 trivial
theorem c26 : (⟨R26, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a26_0
theorem a27_0 : Closes C0 J w27_0 b27_0 h27_0 := unit_shut u27_0 trivial
theorem c27 : (⟨R27, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a27_0
theorem a28_0 : Closes C0 J w28_0 b28_0 h28_0 := unit_shut u28_0 trivial
theorem c28 : (⟨R28, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a28_0
theorem a29_0 : Closes C0 J w29_0 b29_0 h29_0 := unit_shut u29_0 trivial
theorem c29 : (⟨R29, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a29_0
theorem a30_0 : Closes C0 J w30_0 b30_0 h30_0 := unit_shut u30_0 trivial
theorem c30 : (⟨R30, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a30_0
theorem a31_0 : Closes C0 J w31_0 b31_0 h31_0 := unit_shut u31_0 trivial
theorem c31 : (⟨R31, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a31_0
theorem a32_0 : Closes C0 J w32_0 b32_0 h32_0 := unit_shut u32_0 trivial
theorem a32_1 : Closes C0 J w32_1 b32_1 h32_1 := unit_shut u32_1 ⟨a32_0, trivial⟩
theorem c32 : (⟨R32, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a32_1
theorem a33_0 : Closes C0 J w33_0 b33_0 h33_0 := unit_shut u33_0 trivial
theorem c33 : (⟨R33, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a33_0
theorem a34_0 : Closes C0 J w34_0 b34_0 h34_0 := unit_shut u34_0 trivial
theorem a34_1 : Closes C0 J w34_1 b34_1 h34_1 := unit_shut u34_1 ⟨a34_0, trivial⟩
theorem c34 : (⟨R34, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a34_1
theorem a35_0 : Closes C0 J w35_0 b35_0 h35_0 := unit_shut u35_0 trivial
theorem c35 : (⟨R35, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a35_0
theorem a36_0 : Closes C0 J w36_0 b36_0 h36_0 := unit_shut u36_0 trivial
theorem c36 : (⟨R36, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a36_0
theorem a37_0 : Closes C0 J w37_0 b37_0 h37_0 := unit_shut u37_0 trivial
theorem c37 : (⟨R37, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a37_0
theorem a38_0 : Closes C0 J w38_0 b38_0 h38_0 := unit_shut u38_0 trivial
theorem c38 : (⟨R38, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a38_0
theorem a39_0 : Closes C0 J w39_0 b39_0 h39_0 := unit_shut u39_0 trivial
theorem c39 : (⟨R39, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a39_0
theorem a40_0 : Closes C0 J w40_0 b40_0 h40_0 := unit_shut u40_0 trivial
theorem c40 : (⟨R40, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a40_0
theorem a41_0 : Closes C0 J w41_0 b41_0 h41_0 := unit_shut u41_0 trivial
theorem a41_1 : Closes C0 J w41_1 b41_1 h41_1 := unit_shut u41_1 ⟨a41_0, trivial⟩
theorem c41 : (⟨R41, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a41_1
theorem a42_0 : Closes C0 J w42_0 b42_0 h42_0 := unit_shut u42_0 trivial
theorem c42 : (⟨R42, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a42_0
theorem a43_0 : Closes C0 J w43_0 b43_0 h43_0 := unit_shut u43_0 trivial
theorem a43_1 : Closes C0 J w43_1 b43_1 h43_1 := unit_shut u43_1 ⟨a43_0, trivial⟩
theorem a43_2 : Closes C0 J w43_2 b43_2 h43_2 := unit_shut u43_2 trivial
theorem a43_3 : Closes C0 J w43_3 b43_3 h43_3 := unit_shut u43_3 ⟨a43_1, a43_2, trivial⟩
theorem c43 : (⟨R43, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a43_3
theorem a44_0 : Closes C0 J w44_0 b44_0 h44_0 := unit_shut u44_0 trivial
theorem c44 : (⟨R44, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a44_0
theorem a45_0 : Closes C0 J w45_0 b45_0 h45_0 := unit_shut u45_0 trivial
theorem c45 : (⟨R45, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a45_0
theorem a46_0 : Closes C0 J w46_0 b46_0 h46_0 := unit_shut u46_0 trivial
theorem a46_1 : Closes C0 J w46_1 b46_1 h46_1 := unit_shut u46_1 ⟨a46_0, trivial⟩
theorem c46 : (⟨R46, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a46_1
theorem a47_0 : Closes C0 J w47_0 b47_0 h47_0 := unit_shut u47_0 trivial
theorem c47 : (⟨R47, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a47_0
theorem a48_0 : Closes C0 J w48_0 b48_0 h48_0 := unit_shut u48_0 trivial
theorem a48_1 : Closes C0 J w48_1 b48_1 h48_1 := unit_shut u48_1 trivial
theorem a48_2 : Closes C0 J w48_2 b48_2 h48_2 := unit_shut u48_2 ⟨a48_0, a48_1, trivial⟩
theorem c48 : (⟨R48, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a48_2
theorem a49_0 : Closes C0 J w49_0 b49_0 h49_0 := unit_shut u49_0 trivial
theorem c49 : (⟨R49, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a49_0
theorem a50_0 : Closes C0 J w50_0 b50_0 h50_0 := unit_shut u50_0 trivial
theorem a50_1 : Closes C0 J w50_1 b50_1 h50_1 := unit_shut u50_1 ⟨a50_0, trivial⟩
theorem a50_2 : Closes C0 J w50_2 b50_2 h50_2 := unit_shut u50_2 ⟨a50_1, trivial⟩
theorem c50 : (⟨R50, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a50_2
theorem a51_0 : Closes C0 J w51_0 b51_0 h51_0 := unit_shut u51_0 trivial
theorem c51 : (⟨R51, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a51_0
theorem a52_0 : Closes C0 J w52_0 b52_0 h52_0 := unit_shut u52_0 trivial
theorem a52_1 : Closes C0 J w52_1 b52_1 h52_1 := unit_shut u52_1 trivial
theorem a52_2 : Closes C0 J w52_2 b52_2 h52_2 := unit_shut u52_2 ⟨a52_0, a52_1, trivial⟩
theorem a52_3 : Closes C0 J w52_3 b52_3 h52_3 := unit_shut u52_3 ⟨a52_2, trivial⟩
theorem c52 : (⟨R52, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a52_3
theorem a53_0 : Closes C0 J w53_0 b53_0 h53_0 := unit_shut u53_0 trivial
theorem a53_1 : Closes C0 J w53_1 b53_1 h53_1 := unit_shut u53_1 ⟨a53_0, trivial⟩
theorem a53_2 : Closes C0 J w53_2 b53_2 h53_2 := unit_shut u53_2 ⟨a53_1, trivial⟩
theorem c53 : (⟨R53, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a53_2
noncomputable def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.cons c18 (.cons c19 (.cons c20 (.cons c21 (.cons c22 (.cons c23 (.cons c24 (.cons c25 (.cons c26 (.cons c27 (.cons c28 (.cons c29 (.cons c30 (.cons c31 (.cons c32 (.cons c33 (.cons c34 (.cons c35 (.cons c36 (.cons c37 (.cons c38 (.cons c39 (.cons c40 (.cons c41 (.cons c42 (.cons c43 (.cons c44 (.cons c45 (.cons c46 (.cons c47 (.cons c48 (.cons c49 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q1 : List (List ℕ) := [R50, R51, R52, R53]
theorem q1 : Shuts J N C0 Q1 := .cons c50 (.cons c51 (.cons c52 (.cons c53 (.nil))))
theorem search : Search J C00 N :=
  roots_ok (rh := 7) (R := Q0 ++ (Q1)) tabOk_C00 (q0.append q1)
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 0 2 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C02
#print axioms T23.Gen.C02.among
