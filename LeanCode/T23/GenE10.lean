import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGood
import T23.GenEightUse
import T23.GenCover
import T23.GenE10V4
import T23.GenE10V5
import T23.GenE10V6
import T23.GenE10V7
import T23.GenBlk
import T23.GenE10G0
import T23.GenE10G1
import T23.GenE10U0
import T23.GenE10U1
import T23.GenE10U2

/-! # Class 10: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.E10
open Hull27 Finset

/-- the list as one number -/
noncomputable def HH : ℕ := listB HT nH
theorem bl0 : Blks Good HT nH 0 := Blks.nil
theorem bl5 : Blks Good HT nH 5 := (((((bl0.snoc (inBlk_good_full g0) (by decide +kernel)).snoc (inBlk_good_full g1) (by decide +kernel)).snoc (inBlk_good_full g2) (by decide +kernel)).snoc (inBlk_good_full g3) (by decide +kernel)).snoc (inBlk_good g4 (by decide)) (by decide +kernel))
theorem good : goodHulls HH nH 0 = true := good_blks bl5 (by decide)
theorem h28 : ∀ k, cn M k ≤ 23 := by
  intro k; unfold cn M; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_0 (stV R0 (cn M)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem c0 : Closed8 J M C0 b0_0 R0 := closed8_shut rfl e0 h28 a0_0
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem c1 : Closed8 J M C0 b1_0 R1 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a1_0
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem c2 : Closed8 J M C0 b2_0 R2 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a2_0
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem c3 : Closed8 J M C0 b3_0 R3 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a3_0
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem c4 : Closed8 J M C0 b4_0 R4 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a4_0
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem c5 : Closed8 J M C0 b5_0 R5 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a5_0
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem c6 : Closed8 J M C0 b6_0 R6 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a6_0
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem c7 : Closed8 J M C0 b7_0 R7 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a7_0
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem c8 : Closed8 J M C0 b8_0 R8 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a8_0
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem c9 : Closed8 J M C0 b9_0 R9 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a9_0
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem c10 : Closed8 J M C0 b10_0 R10 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a10_0
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem c11 : Closed8 J M C0 b11_0 R11 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a11_0
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem c12 : Closed8 J M C0 b12_0 R12 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a12_0
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem c13 : Closed8 J M C0 b13_0 R13 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a13_0
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem c14 : Closed8 J M C0 b14_0 R14 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a14_0
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem c15 : Closed8 J M C0 b15_0 R15 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a15_0
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem c16 : Closed8 J M C0 b16_0 R16 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a16_0
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem c17 : Closed8 J M C0 b17_0 R17 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a17_0
theorem a18_0 : Closes C0 J w18_0 b18_0 h18_0 := unit_shut u18_0 trivial
theorem c18 : Closed8 J M C0 b18_0 R18 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a18_0
theorem a19_0 : Closes C0 J w19_0 b19_0 h19_0 := unit_shut u19_0 trivial
theorem c19 : Closed8 J M C0 b19_0 R19 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a19_0
theorem a20_0 : Closes C0 J w20_0 b20_0 h20_0 := unit_shut u20_0 trivial
theorem c20 : Closed8 J M C0 b20_0 R20 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a20_0
theorem a21_0 : Closes C0 J w21_0 b21_0 h21_0 := unit_shut u21_0 trivial
theorem a21_1 : Closes C0 J w21_1 b21_1 h21_1 := unit_shut u21_1 ⟨a21_0, trivial⟩
theorem c21 : Closed8 J M C0 b21_1 R21 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a21_1
theorem a22_0 : Closes C0 J w22_0 b22_0 h22_0 := unit_shut u22_0 trivial
theorem c22 : Closed8 J M C0 b22_0 R22 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a22_0
theorem a23_0 : Closes C0 J w23_0 b23_0 h23_0 := unit_shut u23_0 trivial
theorem c23 : Closed8 J M C0 b23_0 R23 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a23_0
theorem a24_0 : Closes C0 J w24_0 b24_0 h24_0 := unit_shut u24_0 trivial
theorem c24 : Closed8 J M C0 b24_0 R24 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a24_0
theorem a25_0 : Closes C0 J w25_0 b25_0 h25_0 := unit_shut u25_0 trivial
theorem c25 : Closed8 J M C0 b25_0 R25 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a25_0
theorem a26_0 : Closes C0 J w26_0 b26_0 h26_0 := unit_shut u26_0 trivial
theorem c26 : Closed8 J M C0 b26_0 R26 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a26_0
theorem a27_0 : Closes C0 J w27_0 b27_0 h27_0 := unit_shut u27_0 trivial
theorem c27 : Closed8 J M C0 b27_0 R27 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a27_0
theorem a28_0 : Closes C0 J w28_0 b28_0 h28_0 := unit_shut u28_0 trivial
theorem c28 : Closed8 J M C0 b28_0 R28 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a28_0
theorem a29_0 : Closes C0 J w29_0 b29_0 h29_0 := unit_shut u29_0 trivial
theorem c29 : Closed8 J M C0 b29_0 R29 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a29_0
theorem a30_0 : Closes C0 J w30_0 b30_0 h30_0 := unit_shut u30_0 trivial
theorem c30 : Closed8 J M C0 b30_0 R30 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a30_0
theorem a31_0 : Closes C0 J w31_0 b31_0 h31_0 := unit_shut u31_0 trivial
theorem c31 : Closed8 J M C0 b31_0 R31 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a31_0
theorem a32_0 : Closes C0 J w32_0 b32_0 h32_0 := unit_shut u32_0 trivial
theorem c32 : Closed8 J M C0 b32_0 R32 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a32_0
theorem a33_0 : Closes C0 J w33_0 b33_0 h33_0 := unit_shut u33_0 trivial
theorem c33 : Closed8 J M C0 b33_0 R33 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a33_0
theorem a34_0 : Closes C0 J w34_0 b34_0 h34_0 := unit_shut u34_0 trivial
theorem c34 : Closed8 J M C0 b34_0 R34 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a34_0
theorem a35_0 : Closes C0 J w35_0 b35_0 h35_0 := unit_shut u35_0 trivial
theorem c35 : Closed8 J M C0 b35_0 R35 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a35_0
theorem a36_0 : Closes C0 J w36_0 b36_0 h36_0 := unit_shut u36_0 trivial
theorem c36 : Closed8 J M C0 b36_0 R36 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a36_0
theorem a37_0 : Closes C0 J w37_0 b37_0 h37_0 := unit_shut u37_0 trivial
theorem c37 : Closed8 J M C0 b37_0 R37 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a37_0
theorem a38_0 : Closes C0 J w38_0 b38_0 h38_0 := unit_shut u38_0 trivial
theorem c38 : Closed8 J M C0 b38_0 R38 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a38_0
theorem a39_0 : Closes C0 J w39_0 b39_0 h39_0 := unit_shut u39_0 trivial
theorem c39 : Closed8 J M C0 b39_0 R39 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a39_0
theorem a40_0 : Closes C0 J w40_0 b40_0 h40_0 := unit_shut u40_0 trivial
theorem c40 : Closed8 J M C0 b40_0 R40 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a40_0
theorem a41_0 : Closes C0 J w41_0 b41_0 h41_0 := unit_shut u41_0 trivial
theorem c41 : Closed8 J M C0 b41_0 R41 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a41_0
theorem a42_0 : Closes C0 J w42_0 b42_0 h42_0 := unit_shut u42_0 trivial
theorem c42 : Closed8 J M C0 b42_0 R42 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a42_0
theorem a43_0 : Closes C0 J w43_0 b43_0 h43_0 := unit_shut u43_0 trivial
theorem c43 : Closed8 J M C0 b43_0 R43 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a43_0
theorem a44_0 : Closes C0 J w44_0 b44_0 h44_0 := unit_shut u44_0 trivial
theorem c44 : Closed8 J M C0 b44_0 R44 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a44_0
theorem a45_0 : Closes C0 J w45_0 b45_0 h45_0 := unit_shut u45_0 trivial
theorem c45 : Closed8 J M C0 b45_0 R45 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a45_0
theorem a46_0 : Closes C0 J w46_0 b46_0 h46_0 := unit_shut u46_0 trivial
theorem c46 : Closed8 J M C0 b46_0 R46 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a46_0
theorem a47_0 : Closes C0 J w47_0 b47_0 h47_0 := unit_shut u47_0 trivial
theorem c47 : Closed8 J M C0 b47_0 R47 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a47_0
theorem a48_0 : Closes C0 J w48_0 b48_0 h48_0 := unit_shut u48_0 trivial
theorem c48 : Closed8 J M C0 b48_0 R48 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a48_0
theorem a49_0 : Closes C0 J w49_0 b49_0 h49_0 := unit_shut u49_0 trivial
theorem c49 : Closed8 J M C0 b49_0 R49 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a49_0
theorem a50_0 : Closes C0 J w50_0 b50_0 h50_0 := unit_shut u50_0 trivial
theorem c50 : Closed8 J M C0 b50_0 R50 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a50_0
theorem a51_0 : Closes C0 J w51_0 b51_0 h51_0 := unit_shut u51_0 trivial
theorem c51 : Closed8 J M C0 b51_0 R51 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a51_0
theorem a52_0 : Closes C0 J w52_0 b52_0 h52_0 := unit_shut u52_0 trivial
theorem c52 : Closed8 J M C0 b52_0 R52 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a52_0
theorem a53_0 : Closes C0 J w53_0 b53_0 h53_0 := unit_shut u53_0 trivial
theorem c53 : Closed8 J M C0 b53_0 R53 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a53_0
theorem a54_0 : Closes C0 J w54_0 b54_0 h54_0 := unit_shut u54_0 trivial
theorem c54 : Closed8 J M C0 b54_0 R54 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a54_0
theorem a55_0 : Closes C0 J w55_0 b55_0 h55_0 := unit_shut u55_0 trivial
theorem c55 : Closed8 J M C0 b55_0 R55 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a55_0
theorem a56_0 : Closes C0 J w56_0 b56_0 h56_0 := unit_shut u56_0 trivial
theorem c56 : Closed8 J M C0 b56_0 R56 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a56_0
theorem a57_0 : Closes C0 J w57_0 b57_0 h57_0 := unit_shut u57_0 trivial
theorem c57 : Closed8 J M C0 b57_0 R57 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a57_0
theorem a58_0 : Closes C0 J w58_0 b58_0 h58_0 := unit_shut u58_0 trivial
theorem c58 : Closed8 J M C0 b58_0 R58 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a58_0
theorem a59_0 : Closes C0 J w59_0 b59_0 h59_0 := unit_shut u59_0 trivial
theorem c59 : Closed8 J M C0 b59_0 R59 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a59_0
theorem a60_0 : Closes C0 J w60_0 b60_0 h60_0 := unit_shut u60_0 trivial
theorem c60 : Closed8 J M C0 b60_0 R60 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a60_0
theorem a61_0 : Closes C0 J w61_0 b61_0 h61_0 := unit_shut u61_0 trivial
theorem c61 : Closed8 J M C0 b61_0 R61 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a61_0
theorem a62_0 : Closes C0 J w62_0 b62_0 h62_0 := unit_shut u62_0 trivial
theorem c62 : Closed8 J M C0 b62_0 R62 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a62_0
theorem a63_0 : Closes C0 J w63_0 b63_0 h63_0 := unit_shut u63_0 trivial
theorem c63 : Closed8 J M C0 b63_0 R63 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a63_0
theorem a64_0 : Closes C0 J w64_0 b64_0 h64_0 := unit_shut u64_0 trivial
theorem c64 : Closed8 J M C0 b64_0 R64 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a64_0
theorem a65_0 : Closes C0 J w65_0 b65_0 h65_0 := unit_shut u65_0 trivial
theorem c65 : Closed8 J M C0 b65_0 R65 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a65_0
theorem a66_0 : Closes C0 J w66_0 b66_0 h66_0 := unit_shut u66_0 trivial
theorem c66 : Closed8 J M C0 b66_0 R66 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a66_0
theorem a67_0 : Closes C0 J w67_0 b67_0 h67_0 := unit_shut u67_0 trivial
theorem c67 : Closed8 J M C0 b67_0 R67 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a67_0
theorem a68_0 : Closes C0 J w68_0 b68_0 h68_0 := unit_shut u68_0 trivial
theorem c68 : Closed8 J M C0 b68_0 R68 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a68_0
theorem a69_0 : Closes C0 J w69_0 b69_0 h69_0 := unit_shut u69_0 trivial
theorem c69 : Closed8 J M C0 b69_0 R69 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a69_0
theorem a70_0 : Closes C0 J w70_0 b70_0 h70_0 := unit_shut u70_0 trivial
theorem c70 : Closed8 J M C0 b70_0 R70 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a70_0
theorem a71_0 : Closes C0 J w71_0 b71_0 h71_0 := unit_shut u71_0 trivial
theorem c71 : Closed8 J M C0 b71_0 R71 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a71_0
theorem a72_0 : Closes C0 J w72_0 b72_0 h72_0 := unit_shut u72_0 trivial
theorem c72 : Closed8 J M C0 b72_0 R72 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a72_0
theorem a73_0 : Closes C0 J w73_0 b73_0 h73_0 := unit_shut u73_0 trivial
theorem c73 : Closed8 J M C0 b73_0 R73 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a73_0
theorem a74_0 : Closes C0 J w74_0 b74_0 h74_0 := unit_shut u74_0 trivial
theorem c74 : Closed8 J M C0 b74_0 R74 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a74_0
theorem a75_0 : Closes C0 J w75_0 b75_0 h75_0 := unit_shut u75_0 trivial
theorem c75 : Closed8 J M C0 b75_0 R75 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a75_0
theorem a76_0 : Closes C0 J w76_0 b76_0 h76_0 := unit_shut u76_0 trivial
theorem c76 : Closed8 J M C0 b76_0 R76 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a76_0
theorem a77_0 : Closes C0 J w77_0 b77_0 h77_0 := unit_shut u77_0 trivial
theorem c77 : Closed8 J M C0 b77_0 R77 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a77_0
theorem a78_0 : Closes C0 J w78_0 b78_0 h78_0 := unit_shut u78_0 trivial
theorem c78 : Closed8 J M C0 b78_0 R78 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a78_0
theorem a79_0 : Closes C0 J w79_0 b79_0 h79_0 := unit_shut u79_0 trivial
theorem c79 : Closed8 J M C0 b79_0 R79 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a79_0
theorem a80_0 : Closes C0 J w80_0 b80_0 h80_0 := unit_shut u80_0 trivial
theorem c80 : Closed8 J M C0 b80_0 R80 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a80_0
theorem a81_0 : Closes C0 J w81_0 b81_0 h81_0 := unit_shut u81_0 trivial
theorem c81 : Closed8 J M C0 b81_0 R81 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a81_0
theorem a82_0 : Closes C0 J w82_0 b82_0 h82_0 := unit_shut u82_0 trivial
theorem c82 : Closed8 J M C0 b82_0 R82 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a82_0
theorem a83_0 : Closes C0 J w83_0 b83_0 h83_0 := unit_shut u83_0 trivial
theorem c83 : Closed8 J M C0 b83_0 R83 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a83_0
theorem a84_0 : Closes C0 J w84_0 b84_0 h84_0 := unit_shut u84_0 trivial
theorem c84 : Closed8 J M C0 b84_0 R84 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a84_0
theorem a85_0 : Closes C0 J w85_0 b85_0 h85_0 := unit_shut u85_0 trivial
theorem c85 : Closed8 J M C0 b85_0 R85 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a85_0
theorem a86_0 : Closes C0 J w86_0 b86_0 h86_0 := unit_shut u86_0 trivial
theorem c86 : Closed8 J M C0 b86_0 R86 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a86_0
theorem a87_0 : Closes C0 J w87_0 b87_0 h87_0 := unit_shut u87_0 trivial
theorem c87 : Closed8 J M C0 b87_0 R87 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a87_0
theorem a88_0 : Closes C0 J w88_0 b88_0 h88_0 := unit_shut u88_0 trivial
theorem c88 : Closed8 J M C0 b88_0 R88 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a88_0
theorem a89_0 : Closes C0 J w89_0 b89_0 h89_0 := unit_shut u89_0 trivial
theorem c89 : Closed8 J M C0 b89_0 R89 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a89_0
theorem a90_0 : Closes C0 J w90_0 b90_0 h90_0 := unit_shut u90_0 trivial
theorem c90 : Closed8 J M C0 b90_0 R90 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a90_0
theorem a91_0 : Closes C0 J w91_0 b91_0 h91_0 := unit_shut u91_0 trivial
theorem c91 : Closed8 J M C0 b91_0 R91 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a91_0
theorem a92_0 : Closes C0 J w92_0 b92_0 h92_0 := unit_shut u92_0 trivial
theorem c92 : Closed8 J M C0 b92_0 R92 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a92_0
theorem a93_0 : Closes C0 J w93_0 b93_0 h93_0 := unit_shut u93_0 trivial
theorem c93 : Closed8 J M C0 b93_0 R93 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a93_0
theorem a94_0 : Closes C0 J w94_0 b94_0 h94_0 := unit_shut u94_0 trivial
theorem c94 : Closed8 J M C0 b94_0 R94 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a94_0
theorem a95_0 : Closes C0 J w95_0 b95_0 h95_0 := unit_shut u95_0 trivial
theorem c95 : Closed8 J M C0 b95_0 R95 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a95_0
theorem a96_0 : Closes C0 J w96_0 b96_0 h96_0 := unit_shut u96_0 trivial
theorem c96 : Closed8 J M C0 b96_0 R96 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a96_0
theorem a97_0 : Closes C0 J w97_0 b97_0 h97_0 := unit_shut u97_0 trivial
theorem c97 : Closed8 J M C0 b97_0 R97 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a97_0
theorem a98_0 : Closes C0 J w98_0 b98_0 h98_0 := unit_shut u98_0 trivial
theorem c98 : Closed8 J M C0 b98_0 R98 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a98_0
theorem a99_0 : Closes C0 J w99_0 b99_0 h99_0 := unit_shut u99_0 trivial
theorem c99 : Closed8 J M C0 b99_0 R99 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a99_0
theorem a100_0 : Closes C0 J w100_0 b100_0 h100_0 := unit_shut u100_0 trivial
theorem c100 : Closed8 J M C0 b100_0 R100 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a100_0
theorem a101_0 : Closes C0 J w101_0 b101_0 h101_0 := unit_shut u101_0 trivial
theorem c101 : Closed8 J M C0 b101_0 R101 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a101_0
theorem q0 : Shuts8 J M C0 Q0 := .cons c0 (by decide +kernel) (.cons c1 (by decide +kernel) (.cons c2 (by decide +kernel) (.cons c3 (by decide +kernel) (.cons c4 (by decide +kernel) (.cons c5 (by decide +kernel) (.cons c6 (by decide +kernel) (.cons c7 (by decide +kernel) (.cons c8 (by decide +kernel) (.cons c9 (by decide +kernel) (.cons c10 (by decide +kernel) (.cons c11 (by decide +kernel) (.cons c12 (by decide +kernel) (.cons c13 (by decide +kernel) (.cons c14 (by decide +kernel) (.cons c15 (by decide +kernel) (.cons c16 (by decide +kernel) (.cons c17 (by decide +kernel) (.cons c18 (by decide +kernel) (.cons c19 (by decide +kernel) (.cons c20 (by decide +kernel) (.cons c21 (by decide +kernel) (.cons c22 (by decide +kernel) (.cons c23 (by decide +kernel) (.cons c24 (by decide +kernel) (.cons c25 (by decide +kernel) (.cons c26 (by decide +kernel) (.cons c27 (by decide +kernel) (.cons c28 (by decide +kernel) (.cons c29 (by decide +kernel) (.cons c30 (by decide +kernel) (.cons c31 (by decide +kernel) (.cons c32 (by decide +kernel) (.cons c33 (by decide +kernel) (.cons c34 (by decide +kernel) (.cons c35 (by decide +kernel) (.cons c36 (by decide +kernel) (.cons c37 (by decide +kernel) (.cons c38 (by decide +kernel) (.cons c39 (by decide +kernel) (.cons c40 (by decide +kernel) (.cons c41 (by decide +kernel) (.cons c42 (by decide +kernel) (.cons c43 (by decide +kernel) (.cons c44 (by decide +kernel) (.cons c45 (by decide +kernel) (.cons c46 (by decide +kernel) (.cons c47 (by decide +kernel) (.cons c48 (by decide +kernel) (.cons c49 (by decide +kernel) (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
theorem q1 : Shuts8 J M C0 Q1 := .cons c50 (by decide +kernel) (.cons c51 (by decide +kernel) (.cons c52 (by decide +kernel) (.cons c53 (by decide +kernel) (.cons c54 (by decide +kernel) (.cons c55 (by decide +kernel) (.cons c56 (by decide +kernel) (.cons c57 (by decide +kernel) (.cons c58 (by decide +kernel) (.cons c59 (by decide +kernel) (.cons c60 (by decide +kernel) (.cons c61 (by decide +kernel) (.cons c62 (by decide +kernel) (.cons c63 (by decide +kernel) (.cons c64 (by decide +kernel) (.cons c65 (by decide +kernel) (.cons c66 (by decide +kernel) (.cons c67 (by decide +kernel) (.cons c68 (by decide +kernel) (.cons c69 (by decide +kernel) (.cons c70 (by decide +kernel) (.cons c71 (by decide +kernel) (.cons c72 (by decide +kernel) (.cons c73 (by decide +kernel) (.cons c74 (by decide +kernel) (.cons c75 (by decide +kernel) (.cons c76 (by decide +kernel) (.cons c77 (by decide +kernel) (.cons c78 (by decide +kernel) (.cons c79 (by decide +kernel) (.cons c80 (by decide +kernel) (.cons c81 (by decide +kernel) (.cons c82 (by decide +kernel) (.cons c83 (by decide +kernel) (.cons c84 (by decide +kernel) (.cons c85 (by decide +kernel) (.cons c86 (by decide +kernel) (.cons c87 (by decide +kernel) (.cons c88 (by decide +kernel) (.cons c89 (by decide +kernel) (.cons c90 (by decide +kernel) (.cons c91 (by decide +kernel) (.cons c92 (by decide +kernel) (.cons c93 (by decide +kernel) (.cons c94 (by decide +kernel) (.cons c95 (by decide +kernel) (.cons c96 (by decide +kernel) (.cons c97 (by decide +kernel) (.cons c98 (by decide +kernel) (.cons c99 (by decide +kernel) (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
theorem q2 : Shuts8 J M C0 Q2 := .cons c100 (by decide +kernel) (.cons c101 (by decide +kernel) (.nil))
theorem cl : Shuts8 J M C0 QQ := q0.append (q1.append q2)
theorem cov : cover C0.t C0.B N QQ 8 = true := cover_split (by decide +kernel) v4 v5 v6 v7
/-- **The hull of a minimizer of this class, with one more vertex of degree 8, is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among8 HH nH 1 0 := search8 h07 tabOk_Z8 (price8_zero _ _) cl.blk cov good rfl rfl

end T23.Gen.E10
#print axioms T23.Gen.E10.among
