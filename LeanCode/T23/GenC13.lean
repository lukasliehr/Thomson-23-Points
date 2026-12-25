import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGoodP
import T23.GenC13G0
import T23.GenC13G1
import T23.GenC13G2
import T23.GenC13G3
import T23.GenC13G4
import T23.GenC13G5
import T23.GenC13G6
import T23.GenC13G7
import T23.GenC13G8
import T23.GenC13G9
import T23.GenC13G10
import T23.GenC13U0
import T23.GenC13U1
import T23.GenC13U2
import T23.GenC13U3
import T23.GenC13U4
import T23.GenC13U5
import T23.GenC13U6
import T23.GenC13U7
import T23.GenC13U8
import T23.GenC13U9
import T23.GenC13U10
import T23.GenC13U11
import T23.GenC13U12
import T23.GenC13U13
import T23.GenC13U14
import T23.GenC13U15
import T23.GenC13U16
import T23.GenC13U17

/-! # Class 13: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C13
open Hull27 Finset

theorem good : goodHulls HH nH 0 = true := ((((((((((((GoodTo.nil.snoc g0).snoc g1).snoc g2).snoc g3).snoc g4).snoc g5).snoc g6).snoc g7).snoc g8).snoc g9).snoc g10) : GoodTo HH nH).all
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_0 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_0
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem a1_1 : Closes C0 J w1_1 b1_1 h1_1 := unit_shut u1_1 ⟨a1_0, trivial⟩
theorem a1_2 : Closes C0 J w1_2 b1_2 h1_2 := unit_shut u1_2 ⟨a1_1, trivial⟩
theorem a1_3 : Closes C0 J w1_3 b1_3 h1_3 := unit_shut u1_3 ⟨a1_2, trivial⟩
theorem a1_4 : Closes C0 J w1_4 b1_4 h1_4 := unit_shut u1_4 ⟨a1_3, trivial⟩
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_4
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem a2_1 : Closes C0 J w2_1 b2_1 h2_1 := unit_shut u2_1 ⟨a2_0, trivial⟩
theorem a2_2 : Closes C0 J w2_2 b2_2 h2_2 := unit_shut u2_2 ⟨a2_1, trivial⟩
theorem a2_3 : Closes C0 J w2_3 b2_3 h2_3 := unit_shut u2_3 ⟨a2_2, trivial⟩
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_3
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem a3_1 : Closes C0 J w3_1 b3_1 h3_1 := unit_shut u3_1 trivial
theorem a3_2 : Closes C0 J w3_2 b3_2 h3_2 := unit_shut u3_2 trivial
theorem a3_3 : Closes C0 J w3_3 b3_3 h3_3 := unit_shut u3_3 ⟨a3_1, a3_2, trivial⟩
theorem a3_4 : Closes C0 J w3_4 b3_4 h3_4 := unit_shut u3_4 ⟨a3_0, a3_3, trivial⟩
theorem a3_5 : Closes C0 J w3_5 b3_5 h3_5 := unit_shut u3_5 trivial
theorem a3_6 : Closes C0 J w3_6 b3_6 h3_6 := unit_shut u3_6 ⟨a3_5, trivial⟩
theorem a3_7 : Closes C0 J w3_7 b3_7 h3_7 := unit_shut u3_7 trivial
theorem a3_8 : Closes C0 J w3_8 b3_8 h3_8 := unit_shut u3_8 trivial
theorem a3_9 : Closes C0 J w3_9 b3_9 h3_9 := unit_shut u3_9 trivial
theorem a3_10 : Closes C0 J w3_10 b3_10 h3_10 := unit_shut u3_10 ⟨a3_8, a3_9, trivial⟩
theorem a3_11 : Closes C0 J w3_11 b3_11 h3_11 := unit_shut u3_11 ⟨a3_7, a3_10, trivial⟩
theorem a3_12 : Closes C0 J w3_12 b3_12 h3_12 := unit_shut u3_12 ⟨a3_4, a3_6, a3_11, trivial⟩
theorem a3_13 : Closes C0 J w3_13 b3_13 h3_13 := unit_shut u3_13 ⟨a3_12, trivial⟩
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_13
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem a4_1 : Closes C0 J w4_1 b4_1 h4_1 := unit_shut u4_1 trivial
theorem a4_2 : Closes C0 J w4_2 b4_2 h4_2 := unit_shut u4_2 trivial
theorem a4_3 : Closes C0 J w4_3 b4_3 h4_3 := unit_shut u4_3 trivial
theorem a4_4 : Closes C0 J w4_4 b4_4 h4_4 := unit_shut u4_4 trivial
theorem a4_5 : Closes C0 J w4_5 b4_5 h4_5 := unit_shut u4_5 trivial
theorem a4_6 : Closes C0 J w4_6 b4_6 h4_6 := unit_shut u4_6 ⟨a4_2, a4_3, a4_4, a4_5, trivial⟩
theorem a4_7 : Closes C0 J w4_7 b4_7 h4_7 := unit_shut u4_7 ⟨a4_0, a4_1, a4_6, trivial⟩
theorem a4_8 : Closes C0 J w4_8 b4_8 h4_8 := unit_shut u4_8 trivial
theorem a4_9 : Closes C0 J w4_9 b4_9 h4_9 := unit_shut u4_9 trivial
theorem a4_10 : Closes C0 J w4_10 b4_10 h4_10 := unit_shut u4_10 trivial
theorem a4_11 : Closes C0 J w4_11 b4_11 h4_11 := unit_shut u4_11 ⟨a4_8, a4_9, a4_10, trivial⟩
theorem a4_12 : Closes C0 J w4_12 b4_12 h4_12 := unit_shut u4_12 trivial
theorem a4_13 : Closes C0 J w4_13 b4_13 h4_13 := unit_shut u4_13 trivial
theorem a4_14 : Closes C0 J w4_14 b4_14 h4_14 := unit_shut u4_14 trivial
theorem a4_15 : Closes C0 J w4_15 b4_15 h4_15 := unit_shut u4_15 trivial
theorem a4_16 : Closes C0 J w4_16 b4_16 h4_16 := unit_shut u4_16 trivial
theorem a4_17 : Closes C0 J w4_17 b4_17 h4_17 := unit_shut u4_17 ⟨a4_15, a4_16, trivial⟩
theorem a4_18 : Closes C0 J w4_18 b4_18 h4_18 := unit_shut u4_18 trivial
theorem a4_19 : Closes C0 J w4_19 b4_19 h4_19 := unit_shut u4_19 ⟨a4_13, a4_14, a4_17, a4_18, trivial⟩
theorem a4_20 : Closes C0 J w4_20 b4_20 h4_20 := unit_shut u4_20 ⟨a4_7, a4_11, a4_12, a4_19, trivial⟩
theorem a4_21 : Closes C0 J w4_21 b4_21 h4_21 := unit_shut u4_21 ⟨a4_20, trivial⟩
theorem c4 : (⟨R4, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a4_21
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem a5_1 : Closes C0 J w5_1 b5_1 h5_1 := unit_shut u5_1 ⟨a5_0, trivial⟩
theorem c5 : (⟨R5, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a5_1
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem a6_1 : Closes C0 J w6_1 b6_1 h6_1 := unit_shut u6_1 trivial
theorem a6_2 : Closes C0 J w6_2 b6_2 h6_2 := unit_shut u6_2 trivial
theorem a6_3 : Closes C0 J w6_3 b6_3 h6_3 := unit_shut u6_3 trivial
theorem a6_4 : Closes C0 J w6_4 b6_4 h6_4 := unit_shut u6_4 ⟨a6_2, a6_3, trivial⟩
theorem a6_5 : Closes C0 J w6_5 b6_5 h6_5 := unit_shut u6_5 ⟨a6_0, a6_1, a6_4, trivial⟩
theorem a6_6 : Closes C0 J w6_6 b6_6 h6_6 := unit_shut u6_6 trivial
theorem a6_7 : Closes C0 J w6_7 b6_7 h6_7 := unit_shut u6_7 trivial
theorem a6_8 : Closes C0 J w6_8 b6_8 h6_8 := unit_shut u6_8 trivial
theorem a6_9 : Closes C0 J w6_9 b6_9 h6_9 := unit_shut u6_9 ⟨a6_7, a6_8, trivial⟩
theorem a6_10 : Closes C0 J w6_10 b6_10 h6_10 := unit_shut u6_10 ⟨a6_5, a6_6, a6_9, trivial⟩
theorem a6_11 : Closes C0 J w6_11 b6_11 h6_11 := unit_shut u6_11 ⟨a6_10, trivial⟩
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_11
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem a7_1 : Closes C0 J w7_1 b7_1 h7_1 := unit_shut u7_1 trivial
theorem a7_2 : Closes C0 J w7_2 b7_2 h7_2 := unit_shut u7_2 trivial
theorem a7_3 : Closes C0 J w7_3 b7_3 h7_3 := unit_shut u7_3 trivial
theorem a7_4 : Closes C0 J w7_4 b7_4 h7_4 := unit_shut u7_4 ⟨a7_3, trivial⟩
theorem a7_5 : Closes C0 J w7_5 b7_5 h7_5 := unit_shut u7_5 ⟨a7_1, a7_2, a7_4, trivial⟩
theorem a7_6 : Closes C0 J w7_6 b7_6 h7_6 := unit_shut u7_6 trivial
theorem a7_7 : Closes C0 J w7_7 b7_7 h7_7 := unit_shut u7_7 ⟨a7_6, trivial⟩
theorem a7_8 : Closes C0 J w7_8 b7_8 h7_8 := unit_shut u7_8 ⟨a7_5, a7_7, trivial⟩
theorem a7_9 : Closes C0 J w7_9 b7_9 h7_9 := unit_shut u7_9 trivial
theorem a7_10 : Closes C0 J w7_10 b7_10 h7_10 := unit_shut u7_10 trivial
theorem a7_11 : Closes C0 J w7_11 b7_11 h7_11 := unit_shut u7_11 ⟨a7_10, trivial⟩
theorem a7_12 : Closes C0 J w7_12 b7_12 h7_12 := unit_shut u7_12 trivial
theorem a7_13 : Closes C0 J w7_13 b7_13 h7_13 := unit_shut u7_13 ⟨a7_9, a7_11, a7_12, trivial⟩
theorem a7_14 : Closes C0 J w7_14 b7_14 h7_14 := unit_shut u7_14 trivial
theorem a7_15 : Closes C0 J w7_15 b7_15 h7_15 := unit_shut u7_15 ⟨a7_14, trivial⟩
theorem a7_16 : Closes C0 J w7_16 b7_16 h7_16 := unit_shut u7_16 trivial
theorem a7_17 : Closes C0 J w7_17 b7_17 h7_17 := unit_shut u7_17 ⟨a7_13, a7_15, a7_16, trivial⟩
theorem a7_18 : Closes C0 J w7_18 b7_18 h7_18 := unit_shut u7_18 ⟨a7_0, a7_8, a7_17, trivial⟩
theorem c7 : (⟨R7, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a7_18
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem a8_1 : Closes C0 J w8_1 b8_1 h8_1 := unit_shut u8_1 ⟨a8_0, trivial⟩
theorem a8_2 : Closes C0 J w8_2 b8_2 h8_2 := unit_shut u8_2 ⟨a8_1, trivial⟩
theorem a8_3 : Closes C0 J w8_3 b8_3 h8_3 := unit_shut u8_3 trivial
theorem a8_4 : Closes C0 J w8_4 b8_4 h8_4 := unit_shut u8_4 ⟨a8_3, trivial⟩
theorem a8_5 : Closes C0 J w8_5 b8_5 h8_5 := unit_shut u8_5 trivial
theorem a8_6 : Closes C0 J w8_6 b8_6 h8_6 := unit_shut u8_6 trivial
theorem a8_7 : Closes C0 J w8_7 b8_7 h8_7 := unit_shut u8_7 ⟨a8_6, trivial⟩
theorem a8_8 : Closes C0 J w8_8 b8_8 h8_8 := unit_shut u8_8 ⟨a8_2, a8_4, a8_5, a8_7, trivial⟩
theorem a8_9 : Closes C0 J w8_9 b8_9 h8_9 := unit_shut u8_9 ⟨a8_8, trivial⟩
theorem c8 : (⟨R8, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a8_9
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem a9_1 : Closes C0 J w9_1 b9_1 h9_1 := unit_shut u9_1 trivial
theorem a9_2 : Closes C0 J w9_2 b9_2 h9_2 := unit_shut u9_2 ⟨a9_0, a9_1, trivial⟩
theorem a9_3 : Closes C0 J w9_3 b9_3 h9_3 := unit_shut u9_3 trivial
theorem a9_4 : Closes C0 J w9_4 b9_4 h9_4 := unit_shut u9_4 ⟨a9_3, trivial⟩
theorem a9_5 : Closes C0 J w9_5 b9_5 h9_5 := unit_shut u9_5 trivial
theorem a9_6 : Closes C0 J w9_6 b9_6 h9_6 := unit_shut u9_6 trivial
theorem a9_7 : Closes C0 J w9_7 b9_7 h9_7 := unit_shut u9_7 trivial
theorem a9_8 : Closes C0 J w9_8 b9_8 h9_8 := unit_shut u9_8 ⟨a9_5, a9_6, a9_7, trivial⟩
theorem a9_9 : Closes C0 J w9_9 b9_9 h9_9 := unit_shut u9_9 trivial
theorem a9_10 : Closes C0 J w9_10 b9_10 h9_10 := unit_shut u9_10 trivial
theorem a9_11 : Closes C0 J w9_11 b9_11 h9_11 := unit_shut u9_11 trivial
theorem a9_12 : Closes C0 J w9_12 b9_12 h9_12 := unit_shut u9_12 trivial
theorem a9_13 : Closes C0 J w9_13 b9_13 h9_13 := unit_shut u9_13 ⟨a9_12, trivial⟩
theorem a9_14 : Closes C0 J w9_14 b9_14 h9_14 := unit_shut u9_14 ⟨a9_9, a9_10, a9_11, a9_13, trivial⟩
theorem a9_15 : Closes C0 J w9_15 b9_15 h9_15 := unit_shut u9_15 trivial
theorem a9_16 : Closes C0 J w9_16 b9_16 h9_16 := unit_shut u9_16 ⟨a9_8, a9_14, a9_15, trivial⟩
theorem a9_17 : Closes C0 J w9_17 b9_17 h9_17 := unit_shut u9_17 ⟨a9_2, a9_4, a9_16, trivial⟩
theorem a9_18 : Closes C0 J w9_18 b9_18 h9_18 := unit_shut u9_18 trivial
theorem a9_19 : Closes C0 J w9_19 b9_19 h9_19 := unit_shut u9_19 trivial
theorem a9_20 : Closes C0 J w9_20 b9_20 h9_20 := unit_shut u9_20 trivial
theorem a9_21 : Closes C0 J w9_21 b9_21 h9_21 := unit_shut u9_21 trivial
theorem a9_22 : Closes C0 J w9_22 b9_22 h9_22 := unit_shut u9_22 ⟨a9_18, a9_19, a9_20, a9_21, trivial⟩
theorem a9_23 : Closes C0 J w9_23 b9_23 h9_23 := unit_shut u9_23 ⟨a9_17, a9_22, trivial⟩
theorem a9_24 : Closes C0 J w9_24 b9_24 h9_24 := unit_shut u9_24 ⟨a9_23, trivial⟩
theorem c9 : (⟨R9, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a9_24
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem a10_1 : Closes C0 J w10_1 b10_1 h10_1 := unit_shut u10_1 ⟨a10_0, trivial⟩
theorem a10_2 : Closes C0 J w10_2 b10_2 h10_2 := unit_shut u10_2 trivial
theorem a10_3 : Closes C0 J w10_3 b10_3 h10_3 := unit_shut u10_3 trivial
theorem a10_4 : Closes C0 J w10_4 b10_4 h10_4 := unit_shut u10_4 trivial
theorem a10_5 : Closes C0 J w10_5 b10_5 h10_5 := unit_shut u10_5 ⟨a10_3, a10_4, trivial⟩
theorem a10_6 : Closes C0 J w10_6 b10_6 h10_6 := unit_shut u10_6 ⟨a10_1, a10_2, a10_5, trivial⟩
theorem a10_7 : Closes C0 J w10_7 b10_7 h10_7 := unit_shut u10_7 trivial
theorem a10_8 : Closes C0 J w10_8 b10_8 h10_8 := unit_shut u10_8 ⟨a10_7, trivial⟩
theorem a10_9 : Closes C0 J w10_9 b10_9 h10_9 := unit_shut u10_9 trivial
theorem a10_10 : Closes C0 J w10_10 b10_10 h10_10 := unit_shut u10_10 trivial
theorem a10_11 : Closes C0 J w10_11 b10_11 h10_11 := unit_shut u10_11 ⟨a10_10, trivial⟩
theorem a10_12 : Closes C0 J w10_12 b10_12 h10_12 := unit_shut u10_12 trivial
theorem a10_13 : Closes C0 J w10_13 b10_13 h10_13 := unit_shut u10_13 ⟨a10_12, trivial⟩
theorem a10_14 : Closes C0 J w10_14 b10_14 h10_14 := unit_shut u10_14 trivial
theorem a10_15 : Closes C0 J w10_15 b10_15 h10_15 := unit_shut u10_15 trivial
theorem a10_16 : Closes C0 J w10_16 b10_16 h10_16 := unit_shut u10_16 ⟨a10_14, a10_15, trivial⟩
theorem a10_17 : Closes C0 J w10_17 b10_17 h10_17 := unit_shut u10_17 ⟨a10_13, a10_16, trivial⟩
theorem a10_18 : Closes C0 J w10_18 b10_18 h10_18 := unit_shut u10_18 ⟨a10_6, a10_8, a10_9, a10_11, a10_17, trivial⟩
theorem a10_19 : Closes C0 J w10_19 b10_19 h10_19 := unit_shut u10_19 trivial
theorem a10_20 : Closes C0 J w10_20 b10_20 h10_20 := unit_shut u10_20 ⟨a10_19, trivial⟩
theorem a10_21 : Closes C0 J w10_21 b10_21 h10_21 := unit_shut u10_21 trivial
theorem a10_22 : Closes C0 J w10_22 b10_22 h10_22 := unit_shut u10_22 ⟨a10_21, trivial⟩
theorem a10_23 : Closes C0 J w10_23 b10_23 h10_23 := unit_shut u10_23 trivial
theorem a10_24 : Closes C0 J w10_24 b10_24 h10_24 := unit_shut u10_24 trivial
theorem a10_25 : Closes C0 J w10_25 b10_25 h10_25 := unit_shut u10_25 ⟨a10_20, a10_22, a10_23, a10_24, trivial⟩
theorem a10_26 : Closes C0 J w10_26 b10_26 h10_26 := unit_shut u10_26 ⟨a10_18, a10_25, trivial⟩
theorem c10 : (⟨R10, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a10_26
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem a11_1 : Closes C0 J w11_1 b11_1 h11_1 := unit_shut u11_1 trivial
theorem a11_2 : Closes C0 J w11_2 b11_2 h11_2 := unit_shut u11_2 ⟨a11_0, a11_1, trivial⟩
theorem a11_3 : Closes C0 J w11_3 b11_3 h11_3 := unit_shut u11_3 trivial
theorem a11_4 : Closes C0 J w11_4 b11_4 h11_4 := unit_shut u11_4 trivial
theorem a11_5 : Closes C0 J w11_5 b11_5 h11_5 := unit_shut u11_5 trivial
theorem a11_6 : Closes C0 J w11_6 b11_6 h11_6 := unit_shut u11_6 ⟨a11_4, a11_5, trivial⟩
theorem a11_7 : Closes C0 J w11_7 b11_7 h11_7 := unit_shut u11_7 trivial
theorem a11_8 : Closes C0 J w11_8 b11_8 h11_8 := unit_shut u11_8 trivial
theorem a11_9 : Closes C0 J w11_9 b11_9 h11_9 := unit_shut u11_9 trivial
theorem a11_10 : Closes C0 J w11_10 b11_10 h11_10 := unit_shut u11_10 trivial
theorem a11_11 : Closes C0 J w11_11 b11_11 h11_11 := unit_shut u11_11 ⟨a11_10, trivial⟩
theorem a11_12 : Closes C0 J w11_12 b11_12 h11_12 := unit_shut u11_12 ⟨a11_9, a11_11, trivial⟩
theorem a11_13 : Closes C0 J w11_13 b11_13 h11_13 := unit_shut u11_13 trivial
theorem a11_14 : Closes C0 J w11_14 b11_14 h11_14 := unit_shut u11_14 ⟨a11_13, trivial⟩
theorem a11_15 : Closes C0 J w11_15 b11_15 h11_15 := unit_shut u11_15 trivial
theorem a11_16 : Closes C0 J w11_16 b11_16 h11_16 := unit_shut u11_16 ⟨a11_14, a11_15, trivial⟩
theorem a11_17 : Closes C0 J w11_17 b11_17 h11_17 := unit_shut u11_17 trivial
theorem a11_18 : Closes C0 J w11_18 b11_18 h11_18 := unit_shut u11_18 ⟨a11_16, a11_17, trivial⟩
theorem a11_19 : Closes C0 J w11_19 b11_19 h11_19 := unit_shut u11_19 trivial
theorem a11_20 : Closes C0 J w11_20 b11_20 h11_20 := unit_shut u11_20 trivial
theorem a11_21 : Closes C0 J w11_21 b11_21 h11_21 := unit_shut u11_21 ⟨a11_19, a11_20, trivial⟩
theorem a11_22 : Closes C0 J w11_22 b11_22 h11_22 := unit_shut u11_22 ⟨a11_2, a11_3, a11_6, a11_7, a11_8, a11_12, a11_18, a11_21, trivial⟩
theorem a11_23 : Closes C0 J w11_23 b11_23 h11_23 := unit_shut u11_23 trivial
theorem a11_24 : Closes C0 J w11_24 b11_24 h11_24 := unit_shut u11_24 trivial
theorem a11_25 : Closes C0 J w11_25 b11_25 h11_25 := unit_shut u11_25 ⟨a11_24, trivial⟩
theorem a11_26 : Closes C0 J w11_26 b11_26 h11_26 := unit_shut u11_26 trivial
theorem a11_27 : Closes C0 J w11_27 b11_27 h11_27 := unit_shut u11_27 ⟨a11_26, trivial⟩
theorem a11_28 : Closes C0 J w11_28 b11_28 h11_28 := unit_shut u11_28 ⟨a11_27, trivial⟩
theorem a11_29 : Closes C0 J w11_29 b11_29 h11_29 := unit_shut u11_29 ⟨a11_23, a11_25, a11_28, trivial⟩
theorem a11_30 : Closes C0 J w11_30 b11_30 h11_30 := unit_shut u11_30 ⟨a11_22, a11_29, trivial⟩
theorem c11 : (⟨R11, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a11_30
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem a12_1 : Closes C0 J w12_1 b12_1 h12_1 := unit_shut u12_1 trivial
theorem a12_2 : Closes C0 J w12_2 b12_2 h12_2 := unit_shut u12_2 trivial
theorem a12_3 : Closes C0 J w12_3 b12_3 h12_3 := unit_shut u12_3 trivial
theorem a12_4 : Closes C0 J w12_4 b12_4 h12_4 := unit_shut u12_4 trivial
theorem a12_5 : Closes C0 J w12_5 b12_5 h12_5 := unit_shut u12_5 ⟨a12_2, a12_3, a12_4, trivial⟩
theorem a12_6 : Closes C0 J w12_6 b12_6 h12_6 := unit_shut u12_6 trivial
theorem a12_7 : Closes C0 J w12_7 b12_7 h12_7 := unit_shut u12_7 ⟨a12_6, trivial⟩
theorem a12_8 : Closes C0 J w12_8 b12_8 h12_8 := unit_shut u12_8 trivial
theorem a12_9 : Closes C0 J w12_9 b12_9 h12_9 := unit_shut u12_9 ⟨a12_5, a12_7, a12_8, trivial⟩
theorem a12_10 : Closes C0 J w12_10 b12_10 h12_10 := unit_shut u12_10 trivial
theorem a12_11 : Closes C0 J w12_11 b12_11 h12_11 := unit_shut u12_11 trivial
theorem a12_12 : Closes C0 J w12_12 b12_12 h12_12 := unit_shut u12_12 ⟨a12_11, trivial⟩
theorem a12_13 : Closes C0 J w12_13 b12_13 h12_13 := unit_shut u12_13 trivial
theorem a12_14 : Closes C0 J w12_14 b12_14 h12_14 := unit_shut u12_14 ⟨a12_10, a12_12, a12_13, trivial⟩
theorem a12_15 : Closes C0 J w12_15 b12_15 h12_15 := unit_shut u12_15 trivial
theorem a12_16 : Closes C0 J w12_16 b12_16 h12_16 := unit_shut u12_16 ⟨a12_14, a12_15, trivial⟩
theorem a12_17 : Closes C0 J w12_17 b12_17 h12_17 := unit_shut u12_17 trivial
theorem a12_18 : Closes C0 J w12_18 b12_18 h12_18 := unit_shut u12_18 trivial
theorem a12_19 : Closes C0 J w12_19 b12_19 h12_19 := unit_shut u12_19 ⟨a12_18, trivial⟩
theorem a12_20 : Closes C0 J w12_20 b12_20 h12_20 := unit_shut u12_20 trivial
theorem a12_21 : Closes C0 J w12_21 b12_21 h12_21 := unit_shut u12_21 trivial
theorem a12_22 : Closes C0 J w12_22 b12_22 h12_22 := unit_shut u12_22 trivial
theorem a12_23 : Closes C0 J w12_23 b12_23 h12_23 := unit_shut u12_23 ⟨a12_16, a12_17, a12_19, a12_20, a12_21, a12_22, trivial⟩
theorem a12_24 : Closes C0 J w12_24 b12_24 h12_24 := unit_shut u12_24 trivial
theorem a12_25 : Closes C0 J w12_25 b12_25 h12_25 := unit_shut u12_25 trivial
theorem a12_26 : Closes C0 J w12_26 b12_26 h12_26 := unit_shut u12_26 ⟨a12_24, a12_25, trivial⟩
theorem a12_27 : Closes C0 J w12_27 b12_27 h12_27 := unit_shut u12_27 trivial
theorem a12_28 : Closes C0 J w12_28 b12_28 h12_28 := unit_shut u12_28 ⟨a12_23, a12_26, a12_27, trivial⟩
theorem a12_29 : Closes C0 J w12_29 b12_29 h12_29 := unit_shut u12_29 ⟨a12_0, a12_1, a12_9, a12_28, trivial⟩
theorem a12_30 : Closes C0 J w12_30 b12_30 h12_30 := unit_shut u12_30 trivial
theorem a12_31 : Closes C0 J w12_31 b12_31 h12_31 := unit_shut u12_31 trivial
theorem a12_32 : Closes C0 J w12_32 b12_32 h12_32 := unit_shut u12_32 ⟨a12_31, trivial⟩
theorem a12_33 : Closes C0 J w12_33 b12_33 h12_33 := unit_shut u12_33 trivial
theorem a12_34 : Closes C0 J w12_34 b12_34 h12_34 := unit_shut u12_34 ⟨a12_33, trivial⟩
theorem a12_35 : Closes C0 J w12_35 b12_35 h12_35 := unit_shut u12_35 ⟨a12_30, a12_32, a12_34, trivial⟩
theorem a12_36 : Closes C0 J w12_36 b12_36 h12_36 := unit_shut u12_36 ⟨a12_29, a12_35, trivial⟩
theorem c12 : (⟨R12, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a12_36
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem a13_1 : Closes C0 J w13_1 b13_1 h13_1 := unit_shut u13_1 trivial
theorem a13_2 : Closes C0 J w13_2 b13_2 h13_2 := unit_shut u13_2 trivial
theorem a13_3 : Closes C0 J w13_3 b13_3 h13_3 := unit_shut u13_3 trivial
theorem a13_4 : Closes C0 J w13_4 b13_4 h13_4 := unit_shut u13_4 trivial
theorem a13_5 : Closes C0 J w13_5 b13_5 h13_5 := unit_shut u13_5 ⟨a13_4, trivial⟩
theorem a13_6 : Closes C0 J w13_6 b13_6 h13_6 := unit_shut u13_6 ⟨a13_5, trivial⟩
theorem a13_7 : Closes C0 J w13_7 b13_7 h13_7 := unit_shut u13_7 trivial
theorem a13_8 : Closes C0 J w13_8 b13_8 h13_8 := unit_shut u13_8 trivial
theorem a13_9 : Closes C0 J w13_9 b13_9 h13_9 := unit_shut u13_9 ⟨a13_8, trivial⟩
theorem a13_10 : Closes C0 J w13_10 b13_10 h13_10 := unit_shut u13_10 ⟨a13_7, a13_9, trivial⟩
theorem a13_11 : Closes C0 J w13_11 b13_11 h13_11 := unit_shut u13_11 trivial
theorem a13_12 : Closes C0 J w13_12 b13_12 h13_12 := unit_shut u13_12 trivial
theorem a13_13 : Closes C0 J w13_13 b13_13 h13_13 := unit_shut u13_13 ⟨a13_12, trivial⟩
theorem a13_14 : Closes C0 J w13_14 b13_14 h13_14 := unit_shut u13_14 ⟨a13_11, a13_13, trivial⟩
theorem a13_15 : Closes C0 J w13_15 b13_15 h13_15 := unit_shut u13_15 ⟨a13_0, a13_1, a13_2, a13_3, a13_6, a13_10, a13_14, trivial⟩
theorem a13_16 : Closes C0 J w13_16 b13_16 h13_16 := unit_shut u13_16 trivial
theorem a13_17 : Closes C0 J w13_17 b13_17 h13_17 := unit_shut u13_17 trivial
theorem a13_18 : Closes C0 J w13_18 b13_18 h13_18 := unit_shut u13_18 ⟨a13_16, a13_17, trivial⟩
theorem a13_19 : Closes C0 J w13_19 b13_19 h13_19 := unit_shut u13_19 trivial
theorem a13_20 : Closes C0 J w13_20 b13_20 h13_20 := unit_shut u13_20 ⟨a13_19, trivial⟩
theorem a13_21 : Closes C0 J w13_21 b13_21 h13_21 := unit_shut u13_21 ⟨a13_18, a13_20, trivial⟩
theorem a13_22 : Closes C0 J w13_22 b13_22 h13_22 := unit_shut u13_22 trivial
theorem a13_23 : Closes C0 J w13_23 b13_23 h13_23 := unit_shut u13_23 trivial
theorem a13_24 : Closes C0 J w13_24 b13_24 h13_24 := unit_shut u13_24 ⟨a13_23, trivial⟩
theorem a13_25 : Closes C0 J w13_25 b13_25 h13_25 := unit_shut u13_25 ⟨a13_22, a13_24, trivial⟩
theorem a13_26 : Closes C0 J w13_26 b13_26 h13_26 := unit_shut u13_26 trivial
theorem a13_27 : Closes C0 J w13_27 b13_27 h13_27 := unit_shut u13_27 ⟨a13_26, trivial⟩
theorem a13_28 : Closes C0 J w13_28 b13_28 h13_28 := unit_shut u13_28 trivial
theorem a13_29 : Closes C0 J w13_29 b13_29 h13_29 := unit_shut u13_29 trivial
theorem a13_30 : Closes C0 J w13_30 b13_30 h13_30 := unit_shut u13_30 trivial
theorem a13_31 : Closes C0 J w13_31 b13_31 h13_31 := unit_shut u13_31 trivial
theorem a13_32 : Closes C0 J w13_32 b13_32 h13_32 := unit_shut u13_32 ⟨a13_25, a13_27, a13_28, a13_29, a13_30, a13_31, trivial⟩
theorem a13_33 : Closes C0 J w13_33 b13_33 h13_33 := unit_shut u13_33 trivial
theorem a13_34 : Closes C0 J w13_34 b13_34 h13_34 := unit_shut u13_34 trivial
theorem a13_35 : Closes C0 J w13_35 b13_35 h13_35 := unit_shut u13_35 ⟨a13_34, trivial⟩
theorem a13_36 : Closes C0 J w13_36 b13_36 h13_36 := unit_shut u13_36 ⟨a13_33, a13_35, trivial⟩
theorem a13_37 : Closes C0 J w13_37 b13_37 h13_37 := unit_shut u13_37 trivial
theorem a13_38 : Closes C0 J w13_38 b13_38 h13_38 := unit_shut u13_38 ⟨a13_36, a13_37, trivial⟩
theorem a13_39 : Closes C0 J w13_39 b13_39 h13_39 := unit_shut u13_39 trivial
theorem a13_40 : Closes C0 J w13_40 b13_40 h13_40 := unit_shut u13_40 trivial
theorem a13_41 : Closes C0 J w13_41 b13_41 h13_41 := unit_shut u13_41 trivial
theorem a13_42 : Closes C0 J w13_42 b13_42 h13_42 := unit_shut u13_42 ⟨a13_40, a13_41, trivial⟩
theorem a13_43 : Closes C0 J w13_43 b13_43 h13_43 := unit_shut u13_43 trivial
theorem a13_44 : Closes C0 J w13_44 b13_44 h13_44 := unit_shut u13_44 ⟨a13_42, a13_43, trivial⟩
theorem a13_45 : Closes C0 J w13_45 b13_45 h13_45 := unit_shut u13_45 ⟨a13_15, a13_21, a13_32, a13_38, a13_39, a13_44, trivial⟩
theorem c13 : (⟨R13, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a13_45
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem a14_1 : Closes C0 J w14_1 b14_1 h14_1 := unit_shut u14_1 trivial
theorem a14_2 : Closes C0 J w14_2 b14_2 h14_2 := unit_shut u14_2 trivial
theorem a14_3 : Closes C0 J w14_3 b14_3 h14_3 := unit_shut u14_3 ⟨a14_1, a14_2, trivial⟩
theorem a14_4 : Closes C0 J w14_4 b14_4 h14_4 := unit_shut u14_4 ⟨a14_0, a14_3, trivial⟩
theorem a14_5 : Closes C0 J w14_5 b14_5 h14_5 := unit_shut u14_5 ⟨a14_4, trivial⟩
theorem a14_6 : Closes C0 J w14_6 b14_6 h14_6 := unit_shut u14_6 trivial
theorem a14_7 : Closes C0 J w14_7 b14_7 h14_7 := unit_shut u14_7 ⟨a14_6, trivial⟩
theorem a14_8 : Closes C0 J w14_8 b14_8 h14_8 := unit_shut u14_8 trivial
theorem a14_9 : Closes C0 J w14_9 b14_9 h14_9 := unit_shut u14_9 trivial
theorem a14_10 : Closes C0 J w14_10 b14_10 h14_10 := unit_shut u14_10 trivial
theorem a14_11 : Closes C0 J w14_11 b14_11 h14_11 := unit_shut u14_11 ⟨a14_9, a14_10, trivial⟩
theorem a14_12 : Closes C0 J w14_12 b14_12 h14_12 := unit_shut u14_12 trivial
theorem a14_13 : Closes C0 J w14_13 b14_13 h14_13 := unit_shut u14_13 ⟨a14_11, a14_12, trivial⟩
theorem a14_14 : Closes C0 J w14_14 b14_14 h14_14 := unit_shut u14_14 ⟨a14_7, a14_8, a14_13, trivial⟩
theorem a14_15 : Closes C0 J w14_15 b14_15 h14_15 := unit_shut u14_15 trivial
theorem a14_16 : Closes C0 J w14_16 b14_16 h14_16 := unit_shut u14_16 ⟨a14_5, a14_14, a14_15, trivial⟩
theorem a14_17 : Closes C0 J w14_17 b14_17 h14_17 := unit_shut u14_17 ⟨a14_16, trivial⟩
theorem a14_18 : Closes C0 J w14_18 b14_18 h14_18 := unit_shut u14_18 ⟨a14_17, trivial⟩
theorem c14 : (⟨R14, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a14_18
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem a15_1 : Closes C0 J w15_1 b15_1 h15_1 := unit_shut u15_1 ⟨a15_0, trivial⟩
theorem a15_2 : Closes C0 J w15_2 b15_2 h15_2 := unit_shut u15_2 trivial
theorem a15_3 : Closes C0 J w15_3 b15_3 h15_3 := unit_shut u15_3 trivial
theorem a15_4 : Closes C0 J w15_4 b15_4 h15_4 := unit_shut u15_4 trivial
theorem a15_5 : Closes C0 J w15_5 b15_5 h15_5 := unit_shut u15_5 ⟨a15_4, trivial⟩
theorem a15_6 : Closes C0 J w15_6 b15_6 h15_6 := unit_shut u15_6 trivial
theorem a15_7 : Closes C0 J w15_7 b15_7 h15_7 := unit_shut u15_7 trivial
theorem a15_8 : Closes C0 J w15_8 b15_8 h15_8 := unit_shut u15_8 ⟨a15_7, trivial⟩
theorem a15_9 : Closes C0 J w15_9 b15_9 h15_9 := unit_shut u15_9 ⟨a15_5, a15_6, a15_8, trivial⟩
theorem a15_10 : Closes C0 J w15_10 b15_10 h15_10 := unit_shut u15_10 ⟨a15_2, a15_3, a15_9, trivial⟩
theorem a15_11 : Closes C0 J w15_11 b15_11 h15_11 := unit_shut u15_11 trivial
theorem a15_12 : Closes C0 J w15_12 b15_12 h15_12 := unit_shut u15_12 trivial
theorem a15_13 : Closes C0 J w15_13 b15_13 h15_13 := unit_shut u15_13 trivial
theorem a15_14 : Closes C0 J w15_14 b15_14 h15_14 := unit_shut u15_14 ⟨a15_13, trivial⟩
theorem a15_15 : Closes C0 J w15_15 b15_15 h15_15 := unit_shut u15_15 trivial
theorem a15_16 : Closes C0 J w15_16 b15_16 h15_16 := unit_shut u15_16 trivial
theorem a15_17 : Closes C0 J w15_17 b15_17 h15_17 := unit_shut u15_17 trivial
theorem a15_18 : Closes C0 J w15_18 b15_18 h15_18 := unit_shut u15_18 trivial
theorem a15_19 : Closes C0 J w15_19 b15_19 h15_19 := unit_shut u15_19 ⟨a15_15, a15_16, a15_17, a15_18, trivial⟩
theorem a15_20 : Closes C0 J w15_20 b15_20 h15_20 := unit_shut u15_20 trivial
theorem a15_21 : Closes C0 J w15_21 b15_21 h15_21 := unit_shut u15_21 ⟨a15_11, a15_12, a15_14, a15_19, a15_20, trivial⟩
theorem a15_22 : Closes C0 J w15_22 b15_22 h15_22 := unit_shut u15_22 trivial
theorem a15_23 : Closes C0 J w15_23 b15_23 h15_23 := unit_shut u15_23 ⟨a15_22, trivial⟩
theorem a15_24 : Closes C0 J w15_24 b15_24 h15_24 := unit_shut u15_24 ⟨a15_21, a15_23, trivial⟩
theorem a15_25 : Closes C0 J w15_25 b15_25 h15_25 := unit_shut u15_25 trivial
theorem a15_26 : Closes C0 J w15_26 b15_26 h15_26 := unit_shut u15_26 ⟨a15_1, a15_10, a15_24, a15_25, trivial⟩
theorem a15_27 : Closes C0 J w15_27 b15_27 h15_27 := unit_shut u15_27 ⟨a15_26, trivial⟩
theorem c15 : (⟨R15, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a15_27
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem a16_1 : Closes C0 J w16_1 b16_1 h16_1 := unit_shut u16_1 trivial
theorem a16_2 : Closes C0 J w16_2 b16_2 h16_2 := unit_shut u16_2 ⟨a16_1, trivial⟩
theorem a16_3 : Closes C0 J w16_3 b16_3 h16_3 := unit_shut u16_3 trivial
theorem a16_4 : Closes C0 J w16_4 b16_4 h16_4 := unit_shut u16_4 ⟨a16_2, a16_3, trivial⟩
theorem a16_5 : Closes C0 J w16_5 b16_5 h16_5 := unit_shut u16_5 trivial
theorem a16_6 : Closes C0 J w16_6 b16_6 h16_6 := unit_shut u16_6 ⟨a16_5, trivial⟩
theorem a16_7 : Closes C0 J w16_7 b16_7 h16_7 := unit_shut u16_7 trivial
theorem a16_8 : Closes C0 J w16_8 b16_8 h16_8 := unit_shut u16_8 ⟨a16_0, a16_4, a16_6, a16_7, trivial⟩
theorem a16_9 : Closes C0 J w16_9 b16_9 h16_9 := unit_shut u16_9 trivial
theorem a16_10 : Closes C0 J w16_10 b16_10 h16_10 := unit_shut u16_10 ⟨a16_9, trivial⟩
theorem a16_11 : Closes C0 J w16_11 b16_11 h16_11 := unit_shut u16_11 trivial
theorem a16_12 : Closes C0 J w16_12 b16_12 h16_12 := unit_shut u16_12 trivial
theorem a16_13 : Closes C0 J w16_13 b16_13 h16_13 := unit_shut u16_13 trivial
theorem a16_14 : Closes C0 J w16_14 b16_14 h16_14 := unit_shut u16_14 trivial
theorem a16_15 : Closes C0 J w16_15 b16_15 h16_15 := unit_shut u16_15 trivial
theorem a16_16 : Closes C0 J w16_16 b16_16 h16_16 := unit_shut u16_16 ⟨a16_11, a16_12, a16_13, a16_14, a16_15, trivial⟩
theorem a16_17 : Closes C0 J w16_17 b16_17 h16_17 := unit_shut u16_17 trivial
theorem a16_18 : Closes C0 J w16_18 b16_18 h16_18 := unit_shut u16_18 trivial
theorem a16_19 : Closes C0 J w16_19 b16_19 h16_19 := unit_shut u16_19 trivial
theorem a16_20 : Closes C0 J w16_20 b16_20 h16_20 := unit_shut u16_20 trivial
theorem a16_21 : Closes C0 J w16_21 b16_21 h16_21 := unit_shut u16_21 trivial
theorem a16_22 : Closes C0 J w16_22 b16_22 h16_22 := unit_shut u16_22 ⟨a16_19, a16_20, a16_21, trivial⟩
theorem a16_23 : Closes C0 J w16_23 b16_23 h16_23 := unit_shut u16_23 trivial
theorem a16_24 : Closes C0 J w16_24 b16_24 h16_24 := unit_shut u16_24 trivial
theorem a16_25 : Closes C0 J w16_25 b16_25 h16_25 := unit_shut u16_25 trivial
theorem a16_26 : Closes C0 J w16_26 b16_26 h16_26 := unit_shut u16_26 trivial
theorem a16_27 : Closes C0 J w16_27 b16_27 h16_27 := unit_shut u16_27 ⟨a16_16, a16_17, a16_18, a16_22, a16_23, a16_24, a16_25, a16_26, trivial⟩
theorem a16_28 : Closes C0 J w16_28 b16_28 h16_28 := unit_shut u16_28 ⟨a16_8, a16_10, a16_27, trivial⟩
theorem a16_29 : Closes C0 J w16_29 b16_29 h16_29 := unit_shut u16_29 trivial
theorem a16_30 : Closes C0 J w16_30 b16_30 h16_30 := unit_shut u16_30 ⟨a16_29, trivial⟩
theorem a16_31 : Closes C0 J w16_31 b16_31 h16_31 := unit_shut u16_31 ⟨a16_30, trivial⟩
theorem a16_32 : Closes C0 J w16_32 b16_32 h16_32 := unit_shut u16_32 trivial
theorem a16_33 : Closes C0 J w16_33 b16_33 h16_33 := unit_shut u16_33 ⟨a16_32, trivial⟩
theorem a16_34 : Closes C0 J w16_34 b16_34 h16_34 := unit_shut u16_34 ⟨a16_33, trivial⟩
theorem a16_35 : Closes C0 J w16_35 b16_35 h16_35 := unit_shut u16_35 ⟨a16_34, trivial⟩
theorem a16_36 : Closes C0 J w16_36 b16_36 h16_36 := unit_shut u16_36 trivial
theorem a16_37 : Closes C0 J w16_37 b16_37 h16_37 := unit_shut u16_37 trivial
theorem a16_38 : Closes C0 J w16_38 b16_38 h16_38 := unit_shut u16_38 trivial
theorem a16_39 : Closes C0 J w16_39 b16_39 h16_39 := unit_shut u16_39 ⟨a16_37, a16_38, trivial⟩
theorem a16_40 : Closes C0 J w16_40 b16_40 h16_40 := unit_shut u16_40 ⟨a16_39, trivial⟩
theorem a16_41 : Closes C0 J w16_41 b16_41 h16_41 := unit_shut u16_41 ⟨a16_40, trivial⟩
theorem a16_42 : Closes C0 J w16_42 b16_42 h16_42 := unit_shut u16_42 ⟨a16_31, a16_35, a16_36, a16_41, trivial⟩
theorem a16_43 : Closes C0 J w16_43 b16_43 h16_43 := unit_shut u16_43 trivial
theorem a16_44 : Closes C0 J w16_44 b16_44 h16_44 := unit_shut u16_44 ⟨a16_43, trivial⟩
theorem a16_45 : Closes C0 J w16_45 b16_45 h16_45 := unit_shut u16_45 trivial
theorem a16_46 : Closes C0 J w16_46 b16_46 h16_46 := unit_shut u16_46 trivial
theorem a16_47 : Closes C0 J w16_47 b16_47 h16_47 := unit_shut u16_47 ⟨a16_28, a16_42, a16_44, a16_45, a16_46, trivial⟩
theorem c16 : (⟨R16, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a16_47
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem a17_1 : Closes C0 J w17_1 b17_1 h17_1 := unit_shut u17_1 trivial
theorem a17_2 : Closes C0 J w17_2 b17_2 h17_2 := unit_shut u17_2 trivial
theorem a17_3 : Closes C0 J w17_3 b17_3 h17_3 := unit_shut u17_3 trivial
theorem a17_4 : Closes C0 J w17_4 b17_4 h17_4 := unit_shut u17_4 ⟨a17_3, trivial⟩
theorem a17_5 : Closes C0 J w17_5 b17_5 h17_5 := unit_shut u17_5 ⟨a17_4, trivial⟩
theorem a17_6 : Closes C0 J w17_6 b17_6 h17_6 := unit_shut u17_6 trivial
theorem a17_7 : Closes C0 J w17_7 b17_7 h17_7 := unit_shut u17_7 ⟨a17_2, a17_5, a17_6, trivial⟩
theorem a17_8 : Closes C0 J w17_8 b17_8 h17_8 := unit_shut u17_8 ⟨a17_7, trivial⟩
theorem a17_9 : Closes C0 J w17_9 b17_9 h17_9 := unit_shut u17_9 trivial
theorem a17_10 : Closes C0 J w17_10 b17_10 h17_10 := unit_shut u17_10 trivial
theorem a17_11 : Closes C0 J w17_11 b17_11 h17_11 := unit_shut u17_11 ⟨a17_10, trivial⟩
theorem a17_12 : Closes C0 J w17_12 b17_12 h17_12 := unit_shut u17_12 trivial
theorem a17_13 : Closes C0 J w17_13 b17_13 h17_13 := unit_shut u17_13 ⟨a17_9, a17_11, a17_12, trivial⟩
theorem a17_14 : Closes C0 J w17_14 b17_14 h17_14 := unit_shut u17_14 trivial
theorem a17_15 : Closes C0 J w17_15 b17_15 h17_15 := unit_shut u17_15 ⟨a17_13, a17_14, trivial⟩
theorem a17_16 : Closes C0 J w17_16 b17_16 h17_16 := unit_shut u17_16 trivial
theorem a17_17 : Closes C0 J w17_17 b17_17 h17_17 := unit_shut u17_17 ⟨a17_16, trivial⟩
theorem a17_18 : Closes C0 J w17_18 b17_18 h17_18 := unit_shut u17_18 ⟨a17_15, a17_17, trivial⟩
theorem a17_19 : Closes C0 J w17_19 b17_19 h17_19 := unit_shut u17_19 ⟨a17_0, a17_1, a17_8, a17_18, trivial⟩
theorem a17_20 : Closes C0 J w17_20 b17_20 h17_20 := unit_shut u17_20 trivial
theorem a17_21 : Closes C0 J w17_21 b17_21 h17_21 := unit_shut u17_21 ⟨a17_20, trivial⟩
theorem a17_22 : Closes C0 J w17_22 b17_22 h17_22 := unit_shut u17_22 trivial
theorem a17_23 : Closes C0 J w17_23 b17_23 h17_23 := unit_shut u17_23 ⟨a17_22, trivial⟩
theorem a17_24 : Closes C0 J w17_24 b17_24 h17_24 := unit_shut u17_24 ⟨a17_19, a17_21, a17_23, trivial⟩
theorem c17 : (⟨R17, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a17_24
theorem a18_0 : Closes C0 J w18_0 b18_0 h18_0 := unit_shut u18_0 trivial
theorem a18_1 : Closes C0 J w18_1 b18_1 h18_1 := unit_shut u18_1 trivial
theorem a18_2 : Closes C0 J w18_2 b18_2 h18_2 := unit_shut u18_2 trivial
theorem a18_3 : Closes C0 J w18_3 b18_3 h18_3 := unit_shut u18_3 ⟨a18_1, a18_2, trivial⟩
theorem a18_4 : Closes C0 J w18_4 b18_4 h18_4 := unit_shut u18_4 ⟨a18_0, a18_3, trivial⟩
theorem a18_5 : Closes C0 J w18_5 b18_5 h18_5 := unit_shut u18_5 ⟨a18_4, trivial⟩
theorem a18_6 : Closes C0 J w18_6 b18_6 h18_6 := unit_shut u18_6 trivial
theorem a18_7 : Closes C0 J w18_7 b18_7 h18_7 := unit_shut u18_7 ⟨a18_6, trivial⟩
theorem a18_8 : Closes C0 J w18_8 b18_8 h18_8 := unit_shut u18_8 trivial
theorem a18_9 : Closes C0 J w18_9 b18_9 h18_9 := unit_shut u18_9 trivial
theorem a18_10 : Closes C0 J w18_10 b18_10 h18_10 := unit_shut u18_10 ⟨a18_8, a18_9, trivial⟩
theorem a18_11 : Closes C0 J w18_11 b18_11 h18_11 := unit_shut u18_11 ⟨a18_7, a18_10, trivial⟩
theorem a18_12 : Closes C0 J w18_12 b18_12 h18_12 := unit_shut u18_12 trivial
theorem a18_13 : Closes C0 J w18_13 b18_13 h18_13 := unit_shut u18_13 ⟨a18_11, a18_12, trivial⟩
theorem a18_14 : Closes C0 J w18_14 b18_14 h18_14 := unit_shut u18_14 trivial
theorem a18_15 : Closes C0 J w18_15 b18_15 h18_15 := unit_shut u18_15 ⟨a18_14, trivial⟩
theorem a18_16 : Closes C0 J w18_16 b18_16 h18_16 := unit_shut u18_16 trivial
theorem a18_17 : Closes C0 J w18_17 b18_17 h18_17 := unit_shut u18_17 ⟨a18_16, trivial⟩
theorem a18_18 : Closes C0 J w18_18 b18_18 h18_18 := unit_shut u18_18 ⟨a18_17, trivial⟩
theorem a18_19 : Closes C0 J w18_19 b18_19 h18_19 := unit_shut u18_19 ⟨a18_15, a18_18, trivial⟩
theorem a18_20 : Closes C0 J w18_20 b18_20 h18_20 := unit_shut u18_20 ⟨a18_19, trivial⟩
theorem a18_21 : Closes C0 J w18_21 b18_21 h18_21 := unit_shut u18_21 ⟨a18_5, a18_13, a18_20, trivial⟩
theorem a18_22 : Closes C0 J w18_22 b18_22 h18_22 := unit_shut u18_22 trivial
theorem a18_23 : Closes C0 J w18_23 b18_23 h18_23 := unit_shut u18_23 trivial
theorem a18_24 : Closes C0 J w18_24 b18_24 h18_24 := unit_shut u18_24 ⟨a18_21, a18_22, a18_23, trivial⟩
theorem c18 : (⟨R18, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a18_24
theorem a19_0 : Closes C0 J w19_0 b19_0 h19_0 := unit_shut u19_0 trivial
theorem a19_1 : Closes C0 J w19_1 b19_1 h19_1 := unit_shut u19_1 trivial
theorem a19_2 : Closes C0 J w19_2 b19_2 h19_2 := unit_shut u19_2 trivial
theorem a19_3 : Closes C0 J w19_3 b19_3 h19_3 := unit_shut u19_3 trivial
theorem a19_4 : Closes C0 J w19_4 b19_4 h19_4 := unit_shut u19_4 ⟨a19_2, a19_3, trivial⟩
theorem a19_5 : Closes C0 J w19_5 b19_5 h19_5 := unit_shut u19_5 trivial
theorem a19_6 : Closes C0 J w19_6 b19_6 h19_6 := unit_shut u19_6 ⟨a19_5, trivial⟩
theorem a19_7 : Closes C0 J w19_7 b19_7 h19_7 := unit_shut u19_7 trivial
theorem a19_8 : Closes C0 J w19_8 b19_8 h19_8 := unit_shut u19_8 trivial
theorem a19_9 : Closes C0 J w19_9 b19_9 h19_9 := unit_shut u19_9 trivial
theorem a19_10 : Closes C0 J w19_10 b19_10 h19_10 := unit_shut u19_10 ⟨a19_9, trivial⟩
theorem a19_11 : Closes C0 J w19_11 b19_11 h19_11 := unit_shut u19_11 ⟨a19_0, a19_1, a19_4, a19_6, a19_7, a19_8, a19_10, trivial⟩
theorem a19_12 : Closes C0 J w19_12 b19_12 h19_12 := unit_shut u19_12 trivial
theorem a19_13 : Closes C0 J w19_13 b19_13 h19_13 := unit_shut u19_13 trivial
theorem a19_14 : Closes C0 J w19_14 b19_14 h19_14 := unit_shut u19_14 trivial
theorem a19_15 : Closes C0 J w19_15 b19_15 h19_15 := unit_shut u19_15 ⟨a19_11, a19_12, a19_13, a19_14, trivial⟩
theorem c19 : (⟨R19, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a19_15
def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.cons c18 (.cons c19 (.nil))))))))))))))))))))
theorem search : Search J C00 N :=
  roots_ok (rh := 4) (R := Q0) tabOk_C00 (q0)
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 1 3 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C13
#print axioms T23.Gen.C13.among
