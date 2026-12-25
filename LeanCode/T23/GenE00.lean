import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGood
import T23.GenEightUse
import T23.GenCover
import T23.GenE00V4
import T23.GenE00V5
import T23.GenE00V6
import T23.GenE00V7
import T23.GenBlk
import T23.GenE00G0
import T23.GenE00U0

/-! # Class 00: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.E00
open Hull27 Finset

/-- the list as one number -/
noncomputable def HH : ℕ := listB HT nH
theorem bl0 : Blks Good HT nH 0 := Blks.nil
theorem bl1 : Blks Good HT nH 1 := (bl0.snoc (inBlk_good g0 (by decide)) (by decide +kernel))
theorem good : goodHulls HH nH 0 = true := good_blks bl1 (by decide)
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
theorem c21 : Closed8 J M C0 b21_0 R21 := closed8_shut rfl (encR_ok e0 rfl (by decide +kernel)) h28 a21_0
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
theorem q0 : Shuts8 J M C0 Q0 := .cons c0 (by decide +kernel) (.cons c1 (by decide +kernel) (.cons c2 (by decide +kernel) (.cons c3 (by decide +kernel) (.cons c4 (by decide +kernel) (.cons c5 (by decide +kernel) (.cons c6 (by decide +kernel) (.cons c7 (by decide +kernel) (.cons c8 (by decide +kernel) (.cons c9 (by decide +kernel) (.cons c10 (by decide +kernel) (.cons c11 (by decide +kernel) (.cons c12 (by decide +kernel) (.cons c13 (by decide +kernel) (.cons c14 (by decide +kernel) (.cons c15 (by decide +kernel) (.cons c16 (by decide +kernel) (.cons c17 (by decide +kernel) (.cons c18 (by decide +kernel) (.cons c19 (by decide +kernel) (.cons c20 (by decide +kernel) (.cons c21 (by decide +kernel) (.cons c22 (by decide +kernel) (.cons c23 (by decide +kernel) (.cons c24 (by decide +kernel) (.cons c25 (by decide +kernel) (.cons c26 (by decide +kernel) (.cons c27 (by decide +kernel) (.cons c28 (by decide +kernel) (.cons c29 (by decide +kernel) (.nil))))))))))))))))))))))))))))))
theorem cl : Shuts8 J M C0 QQ := q0
theorem cov : cover C0.t C0.B N QQ 8 = true := cover_split (by decide +kernel) v4 v5 v6 v7
/-- **The hull of a minimizer of this class, with one more vertex of degree 8, is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among8 HH nH 0 0 := search8 h07 tabOk_Z8 (price8_zero _ _) cl.blk cov good rfl rfl

end T23.Gen.E00
#print axioms T23.Gen.E00.among
