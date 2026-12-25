import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGood
import T23.GenBlk
import T23.GenC41G0
import T23.GenC41G1
import T23.GenC41G2
import T23.GenC41G3
import T23.GenC41G4
import T23.GenC41G5
import T23.GenC41G6
import T23.GenC41G7
import T23.GenC41G8
import T23.GenC41G9
import T23.GenC41G10
import T23.GenC41G11
import T23.GenC41G12
import T23.GenC41G13
import T23.GenC41U0
import T23.GenC41U1
import T23.GenC41U2
import T23.GenC41U3
import T23.GenC41U4
import T23.GenC41U5
import T23.GenC41U6
import T23.GenC41U7
import T23.GenC41U8
import T23.GenC41U9
import T23.GenC41U10
import T23.GenC41U11
import T23.GenC41U12
import T23.GenC41U13
import T23.GenC41U14
import T23.GenC41U15
import T23.GenC41U16

/-! # Class 41: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C41
open Hull27 Finset

/-- the list as one number -/
noncomputable def HH : ℕ := listB HT nH
theorem bl0 : Blks Good HT nH 0 := Blks.nil
theorem bl25 : Blks Good HT nH 25 := (((((((((((((((((((((((((bl0.snoc (inBlk_good_full g0) (by decide +kernel)).snoc (inBlk_good_full g1) (by decide +kernel)).snoc (inBlk_good_full g2) (by decide +kernel)).snoc (inBlk_good_full g3) (by decide +kernel)).snoc (inBlk_good_full g4) (by decide +kernel)).snoc (inBlk_good_full g5) (by decide +kernel)).snoc (inBlk_good_full g6) (by decide +kernel)).snoc (inBlk_good_full g7) (by decide +kernel)).snoc (inBlk_good_full g8) (by decide +kernel)).snoc (inBlk_good_full g9) (by decide +kernel)).snoc (inBlk_good_full g10) (by decide +kernel)).snoc (inBlk_good_full g11) (by decide +kernel)).snoc (inBlk_good_full g12) (by decide +kernel)).snoc (inBlk_good_full g13) (by decide +kernel)).snoc (inBlk_good_full g14) (by decide +kernel)).snoc (inBlk_good_full g15) (by decide +kernel)).snoc (inBlk_good_full g16) (by decide +kernel)).snoc (inBlk_good_full g17) (by decide +kernel)).snoc (inBlk_good_full g18) (by decide +kernel)).snoc (inBlk_good_full g19) (by decide +kernel)).snoc (inBlk_good_full g20) (by decide +kernel)).snoc (inBlk_good_full g21) (by decide +kernel)).snoc (inBlk_good_full g22) (by decide +kernel)).snoc (inBlk_good_full g23) (by decide +kernel)).snoc (inBlk_good_full g24) (by decide +kernel))
theorem bl50 : Blks Good HT nH 50 := (((((((((((((((((((((((((bl25.snoc (inBlk_good_full g25) (by decide +kernel)).snoc (inBlk_good_full g26) (by decide +kernel)).snoc (inBlk_good_full g27) (by decide +kernel)).snoc (inBlk_good_full g28) (by decide +kernel)).snoc (inBlk_good_full g29) (by decide +kernel)).snoc (inBlk_good_full g30) (by decide +kernel)).snoc (inBlk_good_full g31) (by decide +kernel)).snoc (inBlk_good_full g32) (by decide +kernel)).snoc (inBlk_good_full g33) (by decide +kernel)).snoc (inBlk_good_full g34) (by decide +kernel)).snoc (inBlk_good_full g35) (by decide +kernel)).snoc (inBlk_good_full g36) (by decide +kernel)).snoc (inBlk_good_full g37) (by decide +kernel)).snoc (inBlk_good_full g38) (by decide +kernel)).snoc (inBlk_good_full g39) (by decide +kernel)).snoc (inBlk_good_full g40) (by decide +kernel)).snoc (inBlk_good_full g41) (by decide +kernel)).snoc (inBlk_good_full g42) (by decide +kernel)).snoc (inBlk_good_full g43) (by decide +kernel)).snoc (inBlk_good_full g44) (by decide +kernel)).snoc (inBlk_good_full g45) (by decide +kernel)).snoc (inBlk_good_full g46) (by decide +kernel)).snoc (inBlk_good_full g47) (by decide +kernel)).snoc (inBlk_good_full g48) (by decide +kernel)).snoc (inBlk_good_full g49) (by decide +kernel))
theorem bl55 : Blks Good HT nH 55 := (((((bl50.snoc (inBlk_good_full g50) (by decide +kernel)).snoc (inBlk_good_full g51) (by decide +kernel)).snoc (inBlk_good_full g52) (by decide +kernel)).snoc (inBlk_good_full g53) (by decide +kernel)).snoc (inBlk_good g54 (by decide)) (by decide +kernel))
theorem good : goodHulls HH nH 0 = true := good_blks bl55 (by decide)
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_4 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem a0_1 : Closes C0 J w0_1 b0_1 h0_1 := unit_shut u0_1 ⟨a0_0, trivial⟩
theorem a0_2 : Closes C0 J w0_2 b0_2 h0_2 := unit_shut u0_2 ⟨a0_1, trivial⟩
theorem a0_3 : Closes C0 J w0_3 b0_3 h0_3 := unit_shut u0_3 ⟨a0_2, trivial⟩
theorem a0_4 : Closes C0 J w0_4 b0_4 h0_4 := unit_shut u0_4 ⟨a0_3, trivial⟩
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_4
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem a1_1 : Closes C0 J w1_1 b1_1 h1_1 := unit_shut u1_1 trivial
theorem a1_2 : Closes C0 J w1_2 b1_2 h1_2 := unit_shut u1_2 ⟨a1_0, a1_1, trivial⟩
theorem a1_3 : Closes C0 J w1_3 b1_3 h1_3 := unit_shut u1_3 ⟨a1_2, trivial⟩
theorem a1_4 : Closes C0 J w1_4 b1_4 h1_4 := unit_shut u1_4 ⟨a1_3, trivial⟩
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_4
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem a2_1 : Closes C0 J w2_1 b2_1 h2_1 := unit_shut u2_1 trivial
theorem a2_2 : Closes C0 J w2_2 b2_2 h2_2 := unit_shut u2_2 ⟨a2_0, a2_1, trivial⟩
theorem a2_3 : Closes C0 J w2_3 b2_3 h2_3 := unit_shut u2_3 ⟨a2_2, trivial⟩
theorem a2_4 : Closes C0 J w2_4 b2_4 h2_4 := unit_shut u2_4 ⟨a2_3, trivial⟩
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_4
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem a3_1 : Closes C0 J w3_1 b3_1 h3_1 := unit_shut u3_1 trivial
theorem a3_2 : Closes C0 J w3_2 b3_2 h3_2 := unit_shut u3_2 ⟨a3_0, a3_1, trivial⟩
theorem a3_3 : Closes C0 J w3_3 b3_3 h3_3 := unit_shut u3_3 ⟨a3_2, trivial⟩
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_3
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem a4_1 : Closes C0 J w4_1 b4_1 h4_1 := unit_shut u4_1 ⟨a4_0, trivial⟩
theorem a4_2 : Closes C0 J w4_2 b4_2 h4_2 := unit_shut u4_2 ⟨a4_1, trivial⟩
theorem c4 : (⟨R4, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a4_2
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem a5_1 : Closes C0 J w5_1 b5_1 h5_1 := unit_shut u5_1 trivial
theorem a5_2 : Closes C0 J w5_2 b5_2 h5_2 := unit_shut u5_2 ⟨a5_0, a5_1, trivial⟩
theorem a5_3 : Closes C0 J w5_3 b5_3 h5_3 := unit_shut u5_3 ⟨a5_2, trivial⟩
theorem c5 : (⟨R5, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a5_3
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem a6_1 : Closes C0 J w6_1 b6_1 h6_1 := unit_shut u6_1 ⟨a6_0, trivial⟩
theorem a6_2 : Closes C0 J w6_2 b6_2 h6_2 := unit_shut u6_2 ⟨a6_1, trivial⟩
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_2
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem a7_1 : Closes C0 J w7_1 b7_1 h7_1 := unit_shut u7_1 ⟨a7_0, trivial⟩
theorem a7_2 : Closes C0 J w7_2 b7_2 h7_2 := unit_shut u7_2 ⟨a7_1, trivial⟩
theorem c7 : (⟨R7, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a7_2
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem a8_1 : Closes C0 J w8_1 b8_1 h8_1 := unit_shut u8_1 ⟨a8_0, trivial⟩
theorem c8 : (⟨R8, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a8_1
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem a9_1 : Closes C0 J w9_1 b9_1 h9_1 := unit_shut u9_1 ⟨a9_0, trivial⟩
theorem c9 : (⟨R9, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a9_1
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem a10_1 : Closes C0 J w10_1 b10_1 h10_1 := unit_shut u10_1 ⟨a10_0, trivial⟩
theorem a10_2 : Closes C0 J w10_2 b10_2 h10_2 := unit_shut u10_2 ⟨a10_1, trivial⟩
theorem c10 : (⟨R10, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a10_2
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem a11_1 : Closes C0 J w11_1 b11_1 h11_1 := unit_shut u11_1 ⟨a11_0, trivial⟩
theorem c11 : (⟨R11, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a11_1
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem c12 : (⟨R12, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a12_0
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem c13 : (⟨R13, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a13_0
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem c14 : (⟨R14, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a14_0
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem c15 : (⟨R15, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a15_0
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem a16_1 : Closes C0 J w16_1 b16_1 h16_1 := unit_shut u16_1 trivial
theorem a16_2 : Closes C0 J w16_2 b16_2 h16_2 := unit_shut u16_2 ⟨a16_0, a16_1, trivial⟩
theorem a16_3 : Closes C0 J w16_3 b16_3 h16_3 := unit_shut u16_3 trivial
theorem a16_4 : Closes C0 J w16_4 b16_4 h16_4 := unit_shut u16_4 ⟨a16_2, a16_3, trivial⟩
theorem c16 : (⟨R16, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a16_4
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem a17_1 : Closes C0 J w17_1 b17_1 h17_1 := unit_shut u17_1 ⟨a17_0, trivial⟩
theorem a17_2 : Closes C0 J w17_2 b17_2 h17_2 := unit_shut u17_2 trivial
theorem a17_3 : Closes C0 J w17_3 b17_3 h17_3 := unit_shut u17_3 trivial
theorem a17_4 : Closes C0 J w17_4 b17_4 h17_4 := unit_shut u17_4 ⟨a17_1, a17_2, a17_3, trivial⟩
theorem a17_5 : Closes C0 J w17_5 b17_5 h17_5 := unit_shut u17_5 ⟨a17_4, trivial⟩
theorem c17 : (⟨R17, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a17_5
theorem a18_0 : Closes C0 J w18_0 b18_0 h18_0 := unit_shut u18_0 trivial
theorem a18_1 : Closes C0 J w18_1 b18_1 h18_1 := unit_shut u18_1 trivial
theorem a18_2 : Closes C0 J w18_2 b18_2 h18_2 := unit_shut u18_2 ⟨a18_0, a18_1, trivial⟩
theorem a18_3 : Closes C0 J w18_3 b18_3 h18_3 := unit_shut u18_3 ⟨a18_2, trivial⟩
theorem c18 : (⟨R18, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a18_3
theorem a19_0 : Closes C0 J w19_0 b19_0 h19_0 := unit_shut u19_0 trivial
theorem a19_1 : Closes C0 J w19_1 b19_1 h19_1 := unit_shut u19_1 trivial
theorem a19_2 : Closes C0 J w19_2 b19_2 h19_2 := unit_shut u19_2 trivial
theorem a19_3 : Closes C0 J w19_3 b19_3 h19_3 := unit_shut u19_3 ⟨a19_0, a19_1, a19_2, trivial⟩
theorem a19_4 : Closes C0 J w19_4 b19_4 h19_4 := unit_shut u19_4 ⟨a19_3, trivial⟩
theorem c19 : (⟨R19, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a19_4
theorem a20_0 : Closes C0 J w20_0 b20_0 h20_0 := unit_shut u20_0 trivial
theorem a20_1 : Closes C0 J w20_1 b20_1 h20_1 := unit_shut u20_1 ⟨a20_0, trivial⟩
theorem a20_2 : Closes C0 J w20_2 b20_2 h20_2 := unit_shut u20_2 trivial
theorem a20_3 : Closes C0 J w20_3 b20_3 h20_3 := unit_shut u20_3 trivial
theorem a20_4 : Closes C0 J w20_4 b20_4 h20_4 := unit_shut u20_4 ⟨a20_1, a20_2, a20_3, trivial⟩
theorem c20 : (⟨R20, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a20_4
theorem a21_0 : Closes C0 J w21_0 b21_0 h21_0 := unit_shut u21_0 trivial
theorem a21_1 : Closes C0 J w21_1 b21_1 h21_1 := unit_shut u21_1 ⟨a21_0, trivial⟩
theorem a21_2 : Closes C0 J w21_2 b21_2 h21_2 := unit_shut u21_2 ⟨a21_1, trivial⟩
theorem c21 : (⟨R21, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a21_2
theorem a22_0 : Closes C0 J w22_0 b22_0 h22_0 := unit_shut u22_0 trivial
theorem a22_1 : Closes C0 J w22_1 b22_1 h22_1 := unit_shut u22_1 trivial
theorem a22_2 : Closes C0 J w22_2 b22_2 h22_2 := unit_shut u22_2 ⟨a22_0, a22_1, trivial⟩
theorem a22_3 : Closes C0 J w22_3 b22_3 h22_3 := unit_shut u22_3 ⟨a22_2, trivial⟩
theorem c22 : (⟨R22, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a22_3
theorem a23_0 : Closes C0 J w23_0 b23_0 h23_0 := unit_shut u23_0 trivial
theorem a23_1 : Closes C0 J w23_1 b23_1 h23_1 := unit_shut u23_1 ⟨a23_0, trivial⟩
theorem a23_2 : Closes C0 J w23_2 b23_2 h23_2 := unit_shut u23_2 ⟨a23_1, trivial⟩
theorem c23 : (⟨R23, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a23_2
theorem a24_0 : Closes C0 J w24_0 b24_0 h24_0 := unit_shut u24_0 trivial
theorem a24_1 : Closes C0 J w24_1 b24_1 h24_1 := unit_shut u24_1 ⟨a24_0, trivial⟩
theorem a24_2 : Closes C0 J w24_2 b24_2 h24_2 := unit_shut u24_2 ⟨a24_1, trivial⟩
theorem c24 : (⟨R24, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a24_2
theorem a25_0 : Closes C0 J w25_0 b25_0 h25_0 := unit_shut u25_0 trivial
theorem a25_1 : Closes C0 J w25_1 b25_1 h25_1 := unit_shut u25_1 ⟨a25_0, trivial⟩
theorem c25 : (⟨R25, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a25_1
theorem a26_0 : Closes C0 J w26_0 b26_0 h26_0 := unit_shut u26_0 trivial
theorem a26_1 : Closes C0 J w26_1 b26_1 h26_1 := unit_shut u26_1 ⟨a26_0, trivial⟩
theorem c26 : (⟨R26, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a26_1
theorem a27_0 : Closes C0 J w27_0 b27_0 h27_0 := unit_shut u27_0 trivial
theorem c27 : (⟨R27, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a27_0
theorem a28_0 : Closes C0 J w28_0 b28_0 h28_0 := unit_shut u28_0 trivial
theorem a28_1 : Closes C0 J w28_1 b28_1 h28_1 := unit_shut u28_1 trivial
theorem a28_2 : Closes C0 J w28_2 b28_2 h28_2 := unit_shut u28_2 ⟨a28_0, a28_1, trivial⟩
theorem a28_3 : Closes C0 J w28_3 b28_3 h28_3 := unit_shut u28_3 ⟨a28_2, trivial⟩
theorem c28 : (⟨R28, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a28_3
theorem a29_0 : Closes C0 J w29_0 b29_0 h29_0 := unit_shut u29_0 trivial
theorem a29_1 : Closes C0 J w29_1 b29_1 h29_1 := unit_shut u29_1 ⟨a29_0, trivial⟩
theorem c29 : (⟨R29, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a29_1
theorem a30_0 : Closes C0 J w30_0 b30_0 h30_0 := unit_shut u30_0 trivial
theorem a30_1 : Closes C0 J w30_1 b30_1 h30_1 := unit_shut u30_1 ⟨a30_0, trivial⟩
theorem c30 : (⟨R30, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a30_1
theorem a31_0 : Closes C0 J w31_0 b31_0 h31_0 := unit_shut u31_0 trivial
theorem a31_1 : Closes C0 J w31_1 b31_1 h31_1 := unit_shut u31_1 ⟨a31_0, trivial⟩
theorem c31 : (⟨R31, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a31_1
theorem a32_0 : Closes C0 J w32_0 b32_0 h32_0 := unit_shut u32_0 trivial
theorem a32_1 : Closes C0 J w32_1 b32_1 h32_1 := unit_shut u32_1 trivial
theorem a32_2 : Closes C0 J w32_2 b32_2 h32_2 := unit_shut u32_2 trivial
theorem a32_3 : Closes C0 J w32_3 b32_3 h32_3 := unit_shut u32_3 trivial
theorem a32_4 : Closes C0 J w32_4 b32_4 h32_4 := unit_shut u32_4 ⟨a32_0, a32_1, a32_2, a32_3, trivial⟩
theorem c32 : (⟨R32, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a32_4
theorem a33_0 : Closes C0 J w33_0 b33_0 h33_0 := unit_shut u33_0 trivial
theorem a33_1 : Closes C0 J w33_1 b33_1 h33_1 := unit_shut u33_1 ⟨a33_0, trivial⟩
theorem a33_2 : Closes C0 J w33_2 b33_2 h33_2 := unit_shut u33_2 ⟨a33_1, trivial⟩
theorem c33 : (⟨R33, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a33_2
theorem a34_0 : Closes C0 J w34_0 b34_0 h34_0 := unit_shut u34_0 trivial
theorem a34_1 : Closes C0 J w34_1 b34_1 h34_1 := unit_shut u34_1 ⟨a34_0, trivial⟩
theorem a34_2 : Closes C0 J w34_2 b34_2 h34_2 := unit_shut u34_2 ⟨a34_1, trivial⟩
theorem c34 : (⟨R34, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a34_2
theorem a35_0 : Closes C0 J w35_0 b35_0 h35_0 := unit_shut u35_0 trivial
theorem a35_1 : Closes C0 J w35_1 b35_1 h35_1 := unit_shut u35_1 ⟨a35_0, trivial⟩
theorem a35_2 : Closes C0 J w35_2 b35_2 h35_2 := unit_shut u35_2 ⟨a35_1, trivial⟩
theorem c35 : (⟨R35, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a35_2
theorem a36_0 : Closes C0 J w36_0 b36_0 h36_0 := unit_shut u36_0 trivial
theorem a36_1 : Closes C0 J w36_1 b36_1 h36_1 := unit_shut u36_1 ⟨a36_0, trivial⟩
theorem a36_2 : Closes C0 J w36_2 b36_2 h36_2 := unit_shut u36_2 ⟨a36_1, trivial⟩
theorem a36_3 : Closes C0 J w36_3 b36_3 h36_3 := unit_shut u36_3 ⟨a36_2, trivial⟩
theorem c36 : (⟨R36, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a36_3
theorem a37_0 : Closes C0 J w37_0 b37_0 h37_0 := unit_shut u37_0 trivial
theorem a37_1 : Closes C0 J w37_1 b37_1 h37_1 := unit_shut u37_1 ⟨a37_0, trivial⟩
theorem c37 : (⟨R37, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a37_1
theorem a38_0 : Closes C0 J w38_0 b38_0 h38_0 := unit_shut u38_0 trivial
theorem c38 : (⟨R38, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a38_0
theorem a39_0 : Closes C0 J w39_0 b39_0 h39_0 := unit_shut u39_0 trivial
theorem a39_1 : Closes C0 J w39_1 b39_1 h39_1 := unit_shut u39_1 ⟨a39_0, trivial⟩
theorem a39_2 : Closes C0 J w39_2 b39_2 h39_2 := unit_shut u39_2 ⟨a39_1, trivial⟩
theorem c39 : (⟨R39, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a39_2
theorem a40_0 : Closes C0 J w40_0 b40_0 h40_0 := unit_shut u40_0 trivial
theorem a40_1 : Closes C0 J w40_1 b40_1 h40_1 := unit_shut u40_1 ⟨a40_0, trivial⟩
theorem a40_2 : Closes C0 J w40_2 b40_2 h40_2 := unit_shut u40_2 ⟨a40_1, trivial⟩
theorem c40 : (⟨R40, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a40_2
theorem a41_0 : Closes C0 J w41_0 b41_0 h41_0 := unit_shut u41_0 trivial
theorem a41_1 : Closes C0 J w41_1 b41_1 h41_1 := unit_shut u41_1 ⟨a41_0, trivial⟩
theorem c41 : (⟨R41, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a41_1
theorem a42_0 : Closes C0 J w42_0 b42_0 h42_0 := unit_shut u42_0 trivial
theorem a42_1 : Closes C0 J w42_1 b42_1 h42_1 := unit_shut u42_1 ⟨a42_0, trivial⟩
theorem c42 : (⟨R42, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a42_1
theorem a43_0 : Closes C0 J w43_0 b43_0 h43_0 := unit_shut u43_0 trivial
theorem a43_1 : Closes C0 J w43_1 b43_1 h43_1 := unit_shut u43_1 ⟨a43_0, trivial⟩
theorem c43 : (⟨R43, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a43_1
theorem a44_0 : Closes C0 J w44_0 b44_0 h44_0 := unit_shut u44_0 trivial
theorem a44_1 : Closes C0 J w44_1 b44_1 h44_1 := unit_shut u44_1 ⟨a44_0, trivial⟩
theorem c44 : (⟨R44, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a44_1
theorem a45_0 : Closes C0 J w45_0 b45_0 h45_0 := unit_shut u45_0 trivial
theorem c45 : (⟨R45, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a45_0
theorem a46_0 : Closes C0 J w46_0 b46_0 h46_0 := unit_shut u46_0 trivial
theorem c46 : (⟨R46, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a46_0
theorem a47_0 : Closes C0 J w47_0 b47_0 h47_0 := unit_shut u47_0 trivial
theorem a47_1 : Closes C0 J w47_1 b47_1 h47_1 := unit_shut u47_1 ⟨a47_0, trivial⟩
theorem c47 : (⟨R47, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a47_1
theorem a48_0 : Closes C0 J w48_0 b48_0 h48_0 := unit_shut u48_0 trivial
theorem a48_1 : Closes C0 J w48_1 b48_1 h48_1 := unit_shut u48_1 ⟨a48_0, trivial⟩
theorem c48 : (⟨R48, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a48_1
theorem a49_0 : Closes C0 J w49_0 b49_0 h49_0 := unit_shut u49_0 trivial
theorem c49 : (⟨R49, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a49_0
theorem a50_0 : Closes C0 J w50_0 b50_0 h50_0 := unit_shut u50_0 trivial
theorem a50_1 : Closes C0 J w50_1 b50_1 h50_1 := unit_shut u50_1 ⟨a50_0, trivial⟩
theorem c50 : (⟨R50, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a50_1
theorem a51_0 : Closes C0 J w51_0 b51_0 h51_0 := unit_shut u51_0 trivial
theorem c51 : (⟨R51, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a51_0
theorem a52_0 : Closes C0 J w52_0 b52_0 h52_0 := unit_shut u52_0 trivial
theorem c52 : (⟨R52, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a52_0
theorem a53_0 : Closes C0 J w53_0 b53_0 h53_0 := unit_shut u53_0 trivial
theorem c53 : (⟨R53, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a53_0
theorem a54_0 : Closes C0 J w54_0 b54_0 h54_0 := unit_shut u54_0 trivial
theorem a54_1 : Closes C0 J w54_1 b54_1 h54_1 := unit_shut u54_1 ⟨a54_0, trivial⟩
theorem a54_2 : Closes C0 J w54_2 b54_2 h54_2 := unit_shut u54_2 ⟨a54_1, trivial⟩
theorem c54 : (⟨R54, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a54_2
theorem a55_0 : Closes C0 J w55_0 b55_0 h55_0 := unit_shut u55_0 trivial
theorem a55_1 : Closes C0 J w55_1 b55_1 h55_1 := unit_shut u55_1 ⟨a55_0, trivial⟩
theorem c55 : (⟨R55, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a55_1
theorem a56_0 : Closes C0 J w56_0 b56_0 h56_0 := unit_shut u56_0 trivial
theorem a56_1 : Closes C0 J w56_1 b56_1 h56_1 := unit_shut u56_1 ⟨a56_0, trivial⟩
theorem c56 : (⟨R56, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a56_1
theorem a57_0 : Closes C0 J w57_0 b57_0 h57_0 := unit_shut u57_0 trivial
theorem c57 : (⟨R57, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a57_0
theorem a58_0 : Closes C0 J w58_0 b58_0 h58_0 := unit_shut u58_0 trivial
theorem c58 : (⟨R58, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a58_0
theorem a59_0 : Closes C0 J w59_0 b59_0 h59_0 := unit_shut u59_0 trivial
theorem a59_1 : Closes C0 J w59_1 b59_1 h59_1 := unit_shut u59_1 ⟨a59_0, trivial⟩
theorem c59 : (⟨R59, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a59_1
theorem a60_0 : Closes C0 J w60_0 b60_0 h60_0 := unit_shut u60_0 trivial
theorem c60 : (⟨R60, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a60_0
theorem a61_0 : Closes C0 J w61_0 b61_0 h61_0 := unit_shut u61_0 trivial
theorem c61 : (⟨R61, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a61_0
theorem a62_0 : Closes C0 J w62_0 b62_0 h62_0 := unit_shut u62_0 trivial
theorem c62 : (⟨R62, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a62_0
theorem a63_0 : Closes C0 J w63_0 b63_0 h63_0 := unit_shut u63_0 trivial
theorem a63_1 : Closes C0 J w63_1 b63_1 h63_1 := unit_shut u63_1 ⟨a63_0, trivial⟩
theorem c63 : (⟨R63, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a63_1
theorem a64_0 : Closes C0 J w64_0 b64_0 h64_0 := unit_shut u64_0 trivial
theorem c64 : (⟨R64, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a64_0
theorem a65_0 : Closes C0 J w65_0 b65_0 h65_0 := unit_shut u65_0 trivial
theorem c65 : (⟨R65, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a65_0
theorem a66_0 : Closes C0 J w66_0 b66_0 h66_0 := unit_shut u66_0 trivial
theorem a66_1 : Closes C0 J w66_1 b66_1 h66_1 := unit_shut u66_1 ⟨a66_0, trivial⟩
theorem c66 : (⟨R66, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a66_1
theorem a67_0 : Closes C0 J w67_0 b67_0 h67_0 := unit_shut u67_0 trivial
theorem c67 : (⟨R67, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a67_0
theorem a68_0 : Closes C0 J w68_0 b68_0 h68_0 := unit_shut u68_0 trivial
theorem c68 : (⟨R68, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a68_0
theorem a69_0 : Closes C0 J w69_0 b69_0 h69_0 := unit_shut u69_0 trivial
theorem c69 : (⟨R69, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a69_0
theorem a70_0 : Closes C0 J w70_0 b70_0 h70_0 := unit_shut u70_0 trivial
theorem c70 : (⟨R70, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a70_0
theorem a71_0 : Closes C0 J w71_0 b71_0 h71_0 := unit_shut u71_0 trivial
theorem c71 : (⟨R71, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a71_0
theorem a72_0 : Closes C0 J w72_0 b72_0 h72_0 := unit_shut u72_0 trivial
theorem c72 : (⟨R72, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a72_0
theorem a73_0 : Closes C0 J w73_0 b73_0 h73_0 := unit_shut u73_0 trivial
theorem c73 : (⟨R73, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a73_0
theorem a74_0 : Closes C0 J w74_0 b74_0 h74_0 := unit_shut u74_0 trivial
theorem c74 : (⟨R74, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a74_0
theorem a75_0 : Closes C0 J w75_0 b75_0 h75_0 := unit_shut u75_0 trivial
theorem c75 : (⟨R75, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a75_0
theorem a76_0 : Closes C0 J w76_0 b76_0 h76_0 := unit_shut u76_0 trivial
theorem c76 : (⟨R76, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a76_0
theorem a77_0 : Closes C0 J w77_0 b77_0 h77_0 := unit_shut u77_0 trivial
theorem c77 : (⟨R77, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a77_0
theorem a78_0 : Closes C0 J w78_0 b78_0 h78_0 := unit_shut u78_0 trivial
theorem c78 : (⟨R78, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a78_0
theorem a79_0 : Closes C0 J w79_0 b79_0 h79_0 := unit_shut u79_0 trivial
theorem c79 : (⟨R79, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a79_0
theorem a80_0 : Closes C0 J w80_0 b80_0 h80_0 := unit_shut u80_0 trivial
theorem c80 : (⟨R80, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a80_0
theorem a81_0 : Closes C0 J w81_0 b81_0 h81_0 := unit_shut u81_0 trivial
theorem c81 : (⟨R81, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a81_0
theorem a82_0 : Closes C0 J w82_0 b82_0 h82_0 := unit_shut u82_0 trivial
theorem c82 : (⟨R82, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a82_0
theorem a83_0 : Closes C0 J w83_0 b83_0 h83_0 := unit_shut u83_0 trivial
theorem c83 : (⟨R83, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a83_0
theorem a84_0 : Closes C0 J w84_0 b84_0 h84_0 := unit_shut u84_0 trivial
theorem a84_1 : Closes C0 J w84_1 b84_1 h84_1 := unit_shut u84_1 ⟨a84_0, trivial⟩
theorem a84_2 : Closes C0 J w84_2 b84_2 h84_2 := unit_shut u84_2 ⟨a84_1, trivial⟩
theorem c84 : (⟨R84, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a84_2
theorem a85_0 : Closes C0 J w85_0 b85_0 h85_0 := unit_shut u85_0 trivial
theorem c85 : (⟨R85, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a85_0
theorem a86_0 : Closes C0 J w86_0 b86_0 h86_0 := unit_shut u86_0 trivial
theorem c86 : (⟨R86, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a86_0
theorem a87_0 : Closes C0 J w87_0 b87_0 h87_0 := unit_shut u87_0 trivial
theorem c87 : (⟨R87, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a87_0
theorem a88_0 : Closes C0 J w88_0 b88_0 h88_0 := unit_shut u88_0 trivial
theorem c88 : (⟨R88, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a88_0
theorem a89_0 : Closes C0 J w89_0 b89_0 h89_0 := unit_shut u89_0 trivial
theorem c89 : (⟨R89, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a89_0
theorem a90_0 : Closes C0 J w90_0 b90_0 h90_0 := unit_shut u90_0 trivial
theorem c90 : (⟨R90, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a90_0
theorem a91_0 : Closes C0 J w91_0 b91_0 h91_0 := unit_shut u91_0 trivial
theorem c91 : (⟨R91, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a91_0
theorem a92_0 : Closes C0 J w92_0 b92_0 h92_0 := unit_shut u92_0 trivial
theorem c92 : (⟨R92, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a92_0
theorem a93_0 : Closes C0 J w93_0 b93_0 h93_0 := unit_shut u93_0 trivial
theorem c93 : (⟨R93, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a93_0
theorem a94_0 : Closes C0 J w94_0 b94_0 h94_0 := unit_shut u94_0 trivial
theorem c94 : (⟨R94, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a94_0
theorem a95_0 : Closes C0 J w95_0 b95_0 h95_0 := unit_shut u95_0 trivial
theorem c95 : (⟨R95, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a95_0
theorem a96_0 : Closes C0 J w96_0 b96_0 h96_0 := unit_shut u96_0 trivial
theorem c96 : (⟨R96, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a96_0
theorem a97_0 : Closes C0 J w97_0 b97_0 h97_0 := unit_shut u97_0 trivial
theorem c97 : (⟨R97, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a97_0
theorem a98_0 : Closes C0 J w98_0 b98_0 h98_0 := unit_shut u98_0 trivial
theorem c98 : (⟨R98, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a98_0
theorem a99_0 : Closes C0 J w99_0 b99_0 h99_0 := unit_shut u99_0 trivial
theorem c99 : (⟨R99, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a99_0
theorem a100_0 : Closes C0 J w100_0 b100_0 h100_0 := unit_shut u100_0 trivial
theorem c100 : (⟨R100, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a100_0
theorem a101_0 : Closes C0 J w101_0 b101_0 h101_0 := unit_shut u101_0 trivial
theorem a101_1 : Closes C0 J w101_1 b101_1 h101_1 := unit_shut u101_1 trivial
theorem a101_2 : Closes C0 J w101_2 b101_2 h101_2 := unit_shut u101_2 ⟨a101_0, a101_1, trivial⟩
theorem a101_3 : Closes C0 J w101_3 b101_3 h101_3 := unit_shut u101_3 ⟨a101_2, trivial⟩
theorem c101 : (⟨R101, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a101_3
theorem a102_0 : Closes C0 J w102_0 b102_0 h102_0 := unit_shut u102_0 trivial
theorem a102_1 : Closes C0 J w102_1 b102_1 h102_1 := unit_shut u102_1 ⟨a102_0, trivial⟩
theorem c102 : (⟨R102, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a102_1
theorem a103_0 : Closes C0 J w103_0 b103_0 h103_0 := unit_shut u103_0 trivial
theorem c103 : (⟨R103, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a103_0
theorem a104_0 : Closes C0 J w104_0 b104_0 h104_0 := unit_shut u104_0 trivial
theorem a104_1 : Closes C0 J w104_1 b104_1 h104_1 := unit_shut u104_1 ⟨a104_0, trivial⟩
theorem c104 : (⟨R104, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a104_1
theorem a105_0 : Closes C0 J w105_0 b105_0 h105_0 := unit_shut u105_0 trivial
theorem c105 : (⟨R105, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a105_0
theorem a106_0 : Closes C0 J w106_0 b106_0 h106_0 := unit_shut u106_0 trivial
theorem c106 : (⟨R106, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a106_0
theorem a107_0 : Closes C0 J w107_0 b107_0 h107_0 := unit_shut u107_0 trivial
theorem c107 : (⟨R107, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a107_0
theorem a108_0 : Closes C0 J w108_0 b108_0 h108_0 := unit_shut u108_0 trivial
theorem c108 : (⟨R108, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a108_0
theorem a109_0 : Closes C0 J w109_0 b109_0 h109_0 := unit_shut u109_0 trivial
theorem c109 : (⟨R109, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a109_0
theorem a110_0 : Closes C0 J w110_0 b110_0 h110_0 := unit_shut u110_0 trivial
theorem c110 : (⟨R110, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a110_0
theorem a111_0 : Closes C0 J w111_0 b111_0 h111_0 := unit_shut u111_0 trivial
theorem c111 : (⟨R111, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a111_0
theorem a112_0 : Closes C0 J w112_0 b112_0 h112_0 := unit_shut u112_0 trivial
theorem c112 : (⟨R112, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a112_0
theorem a113_0 : Closes C0 J w113_0 b113_0 h113_0 := unit_shut u113_0 trivial
theorem c113 : (⟨R113, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a113_0
theorem a114_0 : Closes C0 J w114_0 b114_0 h114_0 := unit_shut u114_0 trivial
theorem c114 : (⟨R114, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a114_0
theorem a115_0 : Closes C0 J w115_0 b115_0 h115_0 := unit_shut u115_0 trivial
theorem c115 : (⟨R115, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a115_0
theorem a116_0 : Closes C0 J w116_0 b116_0 h116_0 := unit_shut u116_0 trivial
theorem c116 : (⟨R116, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a116_0
theorem a117_0 : Closes C0 J w117_0 b117_0 h117_0 := unit_shut u117_0 trivial
theorem a117_1 : Closes C0 J w117_1 b117_1 h117_1 := unit_shut u117_1 ⟨a117_0, trivial⟩
theorem c117 : (⟨R117, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a117_1
theorem a118_0 : Closes C0 J w118_0 b118_0 h118_0 := unit_shut u118_0 trivial
theorem c118 : (⟨R118, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a118_0
theorem a119_0 : Closes C0 J w119_0 b119_0 h119_0 := unit_shut u119_0 trivial
theorem c119 : (⟨R119, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a119_0
theorem a120_0 : Closes C0 J w120_0 b120_0 h120_0 := unit_shut u120_0 trivial
theorem c120 : (⟨R120, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a120_0
theorem a121_0 : Closes C0 J w121_0 b121_0 h121_0 := unit_shut u121_0 trivial
theorem c121 : (⟨R121, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a121_0
theorem a122_0 : Closes C0 J w122_0 b122_0 h122_0 := unit_shut u122_0 trivial
theorem c122 : (⟨R122, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a122_0
theorem a123_0 : Closes C0 J w123_0 b123_0 h123_0 := unit_shut u123_0 trivial
theorem c123 : (⟨R123, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a123_0
theorem a124_0 : Closes C0 J w124_0 b124_0 h124_0 := unit_shut u124_0 trivial
theorem c124 : (⟨R124, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a124_0
theorem a125_0 : Closes C0 J w125_0 b125_0 h125_0 := unit_shut u125_0 trivial
theorem c125 : (⟨R125, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a125_0
theorem a126_0 : Closes C0 J w126_0 b126_0 h126_0 := unit_shut u126_0 trivial
theorem c126 : (⟨R126, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a126_0
theorem a127_0 : Closes C0 J w127_0 b127_0 h127_0 := unit_shut u127_0 trivial
theorem c127 : (⟨R127, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a127_0
theorem a128_0 : Closes C0 J w128_0 b128_0 h128_0 := unit_shut u128_0 trivial
theorem c128 : (⟨R128, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a128_0
theorem a129_0 : Closes C0 J w129_0 b129_0 h129_0 := unit_shut u129_0 trivial
theorem c129 : (⟨R129, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a129_0
theorem a130_0 : Closes C0 J w130_0 b130_0 h130_0 := unit_shut u130_0 trivial
theorem c130 : (⟨R130, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a130_0
theorem a131_0 : Closes C0 J w131_0 b131_0 h131_0 := unit_shut u131_0 trivial
theorem c131 : (⟨R131, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a131_0
theorem a132_0 : Closes C0 J w132_0 b132_0 h132_0 := unit_shut u132_0 trivial
theorem c132 : (⟨R132, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a132_0
theorem a133_0 : Closes C0 J w133_0 b133_0 h133_0 := unit_shut u133_0 trivial
theorem c133 : (⟨R133, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a133_0
theorem a134_0 : Closes C0 J w134_0 b134_0 h134_0 := unit_shut u134_0 trivial
theorem c134 : (⟨R134, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a134_0
theorem a135_0 : Closes C0 J w135_0 b135_0 h135_0 := unit_shut u135_0 trivial
theorem c135 : (⟨R135, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a135_0
theorem a136_0 : Closes C0 J w136_0 b136_0 h136_0 := unit_shut u136_0 trivial
theorem c136 : (⟨R136, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a136_0
theorem a137_0 : Closes C0 J w137_0 b137_0 h137_0 := unit_shut u137_0 trivial
theorem c137 : (⟨R137, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a137_0
theorem a138_0 : Closes C0 J w138_0 b138_0 h138_0 := unit_shut u138_0 trivial
theorem c138 : (⟨R138, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a138_0
theorem a139_0 : Closes C0 J w139_0 b139_0 h139_0 := unit_shut u139_0 trivial
theorem c139 : (⟨R139, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a139_0
theorem a140_0 : Closes C0 J w140_0 b140_0 h140_0 := unit_shut u140_0 trivial
theorem c140 : (⟨R140, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a140_0
theorem a141_0 : Closes C0 J w141_0 b141_0 h141_0 := unit_shut u141_0 trivial
theorem c141 : (⟨R141, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a141_0
theorem a142_0 : Closes C0 J w142_0 b142_0 h142_0 := unit_shut u142_0 trivial
theorem c142 : (⟨R142, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a142_0
theorem a143_0 : Closes C0 J w143_0 b143_0 h143_0 := unit_shut u143_0 trivial
theorem c143 : (⟨R143, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a143_0
theorem a144_0 : Closes C0 J w144_0 b144_0 h144_0 := unit_shut u144_0 trivial
theorem c144 : (⟨R144, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a144_0
theorem a145_0 : Closes C0 J w145_0 b145_0 h145_0 := unit_shut u145_0 trivial
theorem c145 : (⟨R145, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a145_0
theorem a146_0 : Closes C0 J w146_0 b146_0 h146_0 := unit_shut u146_0 trivial
theorem c146 : (⟨R146, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a146_0
theorem a147_0 : Closes C0 J w147_0 b147_0 h147_0 := unit_shut u147_0 trivial
theorem c147 : (⟨R147, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a147_0
theorem a148_0 : Closes C0 J w148_0 b148_0 h148_0 := unit_shut u148_0 trivial
theorem c148 : (⟨R148, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a148_0
theorem a149_0 : Closes C0 J w149_0 b149_0 h149_0 := unit_shut u149_0 trivial
theorem c149 : (⟨R149, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a149_0
theorem a150_0 : Closes C0 J w150_0 b150_0 h150_0 := unit_shut u150_0 trivial
theorem c150 : (⟨R150, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a150_0
theorem a151_0 : Closes C0 J w151_0 b151_0 h151_0 := unit_shut u151_0 trivial
theorem c151 : (⟨R151, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a151_0
theorem a152_0 : Closes C0 J w152_0 b152_0 h152_0 := unit_shut u152_0 trivial
theorem c152 : (⟨R152, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a152_0
theorem a153_0 : Closes C0 J w153_0 b153_0 h153_0 := unit_shut u153_0 trivial
theorem c153 : (⟨R153, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a153_0
theorem a154_0 : Closes C0 J w154_0 b154_0 h154_0 := unit_shut u154_0 trivial
theorem c154 : (⟨R154, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a154_0
theorem a155_0 : Closes C0 J w155_0 b155_0 h155_0 := unit_shut u155_0 trivial
theorem c155 : (⟨R155, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a155_0
theorem a156_0 : Closes C0 J w156_0 b156_0 h156_0 := unit_shut u156_0 trivial
theorem c156 : (⟨R156, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a156_0
theorem a157_0 : Closes C0 J w157_0 b157_0 h157_0 := unit_shut u157_0 trivial
theorem c157 : (⟨R157, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a157_0
theorem a158_0 : Closes C0 J w158_0 b158_0 h158_0 := unit_shut u158_0 trivial
theorem c158 : (⟨R158, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a158_0
theorem a159_0 : Closes C0 J w159_0 b159_0 h159_0 := unit_shut u159_0 trivial
theorem c159 : (⟨R159, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a159_0
theorem a160_0 : Closes C0 J w160_0 b160_0 h160_0 := unit_shut u160_0 trivial
theorem c160 : (⟨R160, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a160_0
theorem a161_0 : Closes C0 J w161_0 b161_0 h161_0 := unit_shut u161_0 trivial
theorem c161 : (⟨R161, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a161_0
theorem a162_0 : Closes C0 J w162_0 b162_0 h162_0 := unit_shut u162_0 trivial
theorem c162 : (⟨R162, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a162_0
theorem a163_0 : Closes C0 J w163_0 b163_0 h163_0 := unit_shut u163_0 trivial
theorem c163 : (⟨R163, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a163_0
theorem a164_0 : Closes C0 J w164_0 b164_0 h164_0 := unit_shut u164_0 trivial
theorem c164 : (⟨R164, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a164_0
theorem a165_0 : Closes C0 J w165_0 b165_0 h165_0 := unit_shut u165_0 trivial
theorem c165 : (⟨R165, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a165_0
theorem a166_0 : Closes C0 J w166_0 b166_0 h166_0 := unit_shut u166_0 trivial
theorem c166 : (⟨R166, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a166_0
theorem a167_0 : Closes C0 J w167_0 b167_0 h167_0 := unit_shut u167_0 trivial
theorem c167 : (⟨R167, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a167_0
theorem a168_0 : Closes C0 J w168_0 b168_0 h168_0 := unit_shut u168_0 trivial
theorem c168 : (⟨R168, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a168_0
theorem a169_0 : Closes C0 J w169_0 b169_0 h169_0 := unit_shut u169_0 trivial
theorem c169 : (⟨R169, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a169_0
theorem a170_0 : Closes C0 J w170_0 b170_0 h170_0 := unit_shut u170_0 trivial
theorem c170 : (⟨R170, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a170_0
theorem a171_0 : Closes C0 J w171_0 b171_0 h171_0 := unit_shut u171_0 trivial
theorem c171 : (⟨R171, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a171_0
theorem a172_0 : Closes C0 J w172_0 b172_0 h172_0 := unit_shut u172_0 trivial
theorem c172 : (⟨R172, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a172_0
theorem a173_0 : Closes C0 J w173_0 b173_0 h173_0 := unit_shut u173_0 trivial
theorem c173 : (⟨R173, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a173_0
theorem a174_0 : Closes C0 J w174_0 b174_0 h174_0 := unit_shut u174_0 trivial
theorem c174 : (⟨R174, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a174_0
theorem a175_0 : Closes C0 J w175_0 b175_0 h175_0 := unit_shut u175_0 trivial
theorem c175 : (⟨R175, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a175_0
theorem a176_0 : Closes C0 J w176_0 b176_0 h176_0 := unit_shut u176_0 trivial
theorem c176 : (⟨R176, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a176_0
theorem a177_0 : Closes C0 J w177_0 b177_0 h177_0 := unit_shut u177_0 trivial
theorem c177 : (⟨R177, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a177_0
theorem a178_0 : Closes C0 J w178_0 b178_0 h178_0 := unit_shut u178_0 trivial
theorem c178 : (⟨R178, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a178_0
theorem a179_0 : Closes C0 J w179_0 b179_0 h179_0 := unit_shut u179_0 trivial
theorem c179 : (⟨R179, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a179_0
theorem a180_0 : Closes C0 J w180_0 b180_0 h180_0 := unit_shut u180_0 trivial
theorem c180 : (⟨R180, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a180_0
theorem a181_0 : Closes C0 J w181_0 b181_0 h181_0 := unit_shut u181_0 trivial
theorem c181 : (⟨R181, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a181_0
theorem a182_0 : Closes C0 J w182_0 b182_0 h182_0 := unit_shut u182_0 trivial
theorem c182 : (⟨R182, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a182_0
noncomputable def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.cons c18 (.cons c19 (.cons c20 (.cons c21 (.cons c22 (.cons c23 (.cons c24 (.cons c25 (.cons c26 (.cons c27 (.cons c28 (.cons c29 (.cons c30 (.cons c31 (.cons c32 (.cons c33 (.cons c34 (.cons c35 (.cons c36 (.cons c37 (.cons c38 (.cons c39 (.cons c40 (.cons c41 (.cons c42 (.cons c43 (.cons c44 (.cons c45 (.cons c46 (.cons c47 (.cons c48 (.cons c49 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q1 : List (List ℕ) := [R50, R51, R52, R53, R54, R55, R56, R57, R58, R59, R60, R61, R62, R63, R64, R65, R66, R67, R68, R69, R70, R71, R72, R73, R74, R75, R76, R77, R78, R79, R80, R81, R82, R83, R84, R85, R86, R87, R88, R89, R90, R91, R92, R93, R94, R95, R96, R97, R98, R99]
theorem q1 : Shuts J N C0 Q1 := .cons c50 (.cons c51 (.cons c52 (.cons c53 (.cons c54 (.cons c55 (.cons c56 (.cons c57 (.cons c58 (.cons c59 (.cons c60 (.cons c61 (.cons c62 (.cons c63 (.cons c64 (.cons c65 (.cons c66 (.cons c67 (.cons c68 (.cons c69 (.cons c70 (.cons c71 (.cons c72 (.cons c73 (.cons c74 (.cons c75 (.cons c76 (.cons c77 (.cons c78 (.cons c79 (.cons c80 (.cons c81 (.cons c82 (.cons c83 (.cons c84 (.cons c85 (.cons c86 (.cons c87 (.cons c88 (.cons c89 (.cons c90 (.cons c91 (.cons c92 (.cons c93 (.cons c94 (.cons c95 (.cons c96 (.cons c97 (.cons c98 (.cons c99 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q2 : List (List ℕ) := [R100, R101, R102, R103, R104, R105, R106, R107, R108, R109, R110, R111, R112, R113, R114, R115, R116, R117, R118, R119, R120, R121, R122, R123, R124, R125, R126, R127, R128, R129, R130, R131, R132, R133, R134, R135, R136, R137, R138, R139, R140, R141, R142, R143, R144, R145, R146, R147, R148, R149]
theorem q2 : Shuts J N C0 Q2 := .cons c100 (.cons c101 (.cons c102 (.cons c103 (.cons c104 (.cons c105 (.cons c106 (.cons c107 (.cons c108 (.cons c109 (.cons c110 (.cons c111 (.cons c112 (.cons c113 (.cons c114 (.cons c115 (.cons c116 (.cons c117 (.cons c118 (.cons c119 (.cons c120 (.cons c121 (.cons c122 (.cons c123 (.cons c124 (.cons c125 (.cons c126 (.cons c127 (.cons c128 (.cons c129 (.cons c130 (.cons c131 (.cons c132 (.cons c133 (.cons c134 (.cons c135 (.cons c136 (.cons c137 (.cons c138 (.cons c139 (.cons c140 (.cons c141 (.cons c142 (.cons c143 (.cons c144 (.cons c145 (.cons c146 (.cons c147 (.cons c148 (.cons c149 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q3 : List (List ℕ) := [R150, R151, R152, R153, R154, R155, R156, R157, R158, R159, R160, R161, R162, R163, R164, R165, R166, R167, R168, R169, R170, R171, R172, R173, R174, R175, R176, R177, R178, R179, R180, R181, R182]
theorem q3 : Shuts J N C0 Q3 := .cons c150 (.cons c151 (.cons c152 (.cons c153 (.cons c154 (.cons c155 (.cons c156 (.cons c157 (.cons c158 (.cons c159 (.cons c160 (.cons c161 (.cons c162 (.cons c163 (.cons c164 (.cons c165 (.cons c166 (.cons c167 (.cons c168 (.cons c169 (.cons c170 (.cons c171 (.cons c172 (.cons c173 (.cons c174 (.cons c175 (.cons c176 (.cons c177 (.cons c178 (.cons c179 (.cons c180 (.cons c181 (.cons c182 (.nil)))))))))))))))))))))))))))))))))
theorem search0 : Search J C00 N :=
  roots_ok (rh := 7) (R := Q0 ++ (Q1 ++ (Q2 ++ (Q3)))) tabOk_C00 (q0.append (q1.append (q2.append q3)))
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
theorem search : Search (orJ (sumJ D) (orJ (nineJ noH) (hullJ HH nH))) C00 N := search0.blk
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 4 1 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C41
#print axioms T23.Gen.C41.among
