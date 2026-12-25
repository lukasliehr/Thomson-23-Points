import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGoodP
import T23.GenC12G0
import T23.GenC12G1
import T23.GenC12G2
import T23.GenC12G3
import T23.GenC12G4
import T23.GenC12G5
import T23.GenC12G6
import T23.GenC12G7
import T23.GenC12U0
import T23.GenC12U1
import T23.GenC12U2
import T23.GenC12U3
import T23.GenC12U4
import T23.GenC12U5
import T23.GenC12U6
import T23.GenC12U7
import T23.GenC12U8
import T23.GenC12U9
import T23.GenC12U10
import T23.GenC12U11

/-! # Class 12: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C12
open Hull27 Finset

theorem good : goodHulls HH nH 0 = true := (((((((((GoodTo.nil.snoc g0).snoc g1).snoc g2).snoc g3).snoc g4).snoc g5).snoc g6).snoc g7) : GoodTo HH nH).all
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_0 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_0
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_0
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem a2_1 : Closes C0 J w2_1 b2_1 h2_1 := unit_shut u2_1 ⟨a2_0, trivial⟩
theorem a2_2 : Closes C0 J w2_2 b2_2 h2_2 := unit_shut u2_2 ⟨a2_1, trivial⟩
theorem a2_3 : Closes C0 J w2_3 b2_3 h2_3 := unit_shut u2_3 trivial
theorem a2_4 : Closes C0 J w2_4 b2_4 h2_4 := unit_shut u2_4 ⟨a2_3, trivial⟩
theorem a2_5 : Closes C0 J w2_5 b2_5 h2_5 := unit_shut u2_5 trivial
theorem a2_6 : Closes C0 J w2_6 b2_6 h2_6 := unit_shut u2_6 trivial
theorem a2_7 : Closes C0 J w2_7 b2_7 h2_7 := unit_shut u2_7 ⟨a2_6, trivial⟩
theorem a2_8 : Closes C0 J w2_8 b2_8 h2_8 := unit_shut u2_8 ⟨a2_2, a2_4, a2_5, a2_7, trivial⟩
theorem a2_9 : Closes C0 J w2_9 b2_9 h2_9 := unit_shut u2_9 ⟨a2_8, trivial⟩
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_9
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem a3_1 : Closes C0 J w3_1 b3_1 h3_1 := unit_shut u3_1 trivial
theorem a3_2 : Closes C0 J w3_2 b3_2 h3_2 := unit_shut u3_2 trivial
theorem a3_3 : Closes C0 J w3_3 b3_3 h3_3 := unit_shut u3_3 ⟨a3_1, a3_2, trivial⟩
theorem a3_4 : Closes C0 J w3_4 b3_4 h3_4 := unit_shut u3_4 ⟨a3_0, a3_3, trivial⟩
theorem a3_5 : Closes C0 J w3_5 b3_5 h3_5 := unit_shut u3_5 trivial
theorem a3_6 : Closes C0 J w3_6 b3_6 h3_6 := unit_shut u3_6 trivial
theorem a3_7 : Closes C0 J w3_7 b3_7 h3_7 := unit_shut u3_7 trivial
theorem a3_8 : Closes C0 J w3_8 b3_8 h3_8 := unit_shut u3_8 ⟨a3_6, a3_7, trivial⟩
theorem a3_9 : Closes C0 J w3_9 b3_9 h3_9 := unit_shut u3_9 trivial
theorem a3_10 : Closes C0 J w3_10 b3_10 h3_10 := unit_shut u3_10 ⟨a3_5, a3_8, a3_9, trivial⟩
theorem a3_11 : Closes C0 J w3_11 b3_11 h3_11 := unit_shut u3_11 trivial
theorem a3_12 : Closes C0 J w3_12 b3_12 h3_12 := unit_shut u3_12 trivial
theorem a3_13 : Closes C0 J w3_13 b3_13 h3_13 := unit_shut u3_13 trivial
theorem a3_14 : Closes C0 J w3_14 b3_14 h3_14 := unit_shut u3_14 trivial
theorem a3_15 : Closes C0 J w3_15 b3_15 h3_15 := unit_shut u3_15 trivial
theorem a3_16 : Closes C0 J w3_16 b3_16 h3_16 := unit_shut u3_16 ⟨a3_11, a3_12, a3_13, a3_14, a3_15, trivial⟩
theorem a3_17 : Closes C0 J w3_17 b3_17 h3_17 := unit_shut u3_17 trivial
theorem a3_18 : Closes C0 J w3_18 b3_18 h3_18 := unit_shut u3_18 trivial
theorem a3_19 : Closes C0 J w3_19 b3_19 h3_19 := unit_shut u3_19 trivial
theorem a3_20 : Closes C0 J w3_20 b3_20 h3_20 := unit_shut u3_20 trivial
theorem a3_21 : Closes C0 J w3_21 b3_21 h3_21 := unit_shut u3_21 ⟨a3_20, trivial⟩
theorem a3_22 : Closes C0 J w3_22 b3_22 h3_22 := unit_shut u3_22 trivial
theorem a3_23 : Closes C0 J w3_23 b3_23 h3_23 := unit_shut u3_23 ⟨a3_22, trivial⟩
theorem a3_24 : Closes C0 J w3_24 b3_24 h3_24 := unit_shut u3_24 trivial
theorem a3_25 : Closes C0 J w3_25 b3_25 h3_25 := unit_shut u3_25 trivial
theorem a3_26 : Closes C0 J w3_26 b3_26 h3_26 := unit_shut u3_26 ⟨a3_25, trivial⟩
theorem a3_27 : Closes C0 J w3_27 b3_27 h3_27 := unit_shut u3_27 ⟨a3_16, a3_17, a3_18, a3_19, a3_21, a3_23, a3_24, a3_26, trivial⟩
theorem a3_28 : Closes C0 J w3_28 b3_28 h3_28 := unit_shut u3_28 ⟨a3_4, a3_10, a3_27, trivial⟩
theorem a3_29 : Closes C0 J w3_29 b3_29 h3_29 := unit_shut u3_29 ⟨a3_28, trivial⟩
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_29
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
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_1
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem a7_1 : Closes C0 J w7_1 b7_1 h7_1 := unit_shut u7_1 trivial
theorem a7_2 : Closes C0 J w7_2 b7_2 h7_2 := unit_shut u7_2 trivial
theorem a7_3 : Closes C0 J w7_3 b7_3 h7_3 := unit_shut u7_3 ⟨a7_0, a7_1, a7_2, trivial⟩
theorem a7_4 : Closes C0 J w7_4 b7_4 h7_4 := unit_shut u7_4 trivial
theorem a7_5 : Closes C0 J w7_5 b7_5 h7_5 := unit_shut u7_5 trivial
theorem a7_6 : Closes C0 J w7_6 b7_6 h7_6 := unit_shut u7_6 ⟨a7_4, a7_5, trivial⟩
theorem a7_7 : Closes C0 J w7_7 b7_7 h7_7 := unit_shut u7_7 trivial
theorem a7_8 : Closes C0 J w7_8 b7_8 h7_8 := unit_shut u7_8 ⟨a7_7, trivial⟩
theorem a7_9 : Closes C0 J w7_9 b7_9 h7_9 := unit_shut u7_9 trivial
theorem a7_10 : Closes C0 J w7_10 b7_10 h7_10 := unit_shut u7_10 trivial
theorem a7_11 : Closes C0 J w7_11 b7_11 h7_11 := unit_shut u7_11 ⟨a7_6, a7_8, a7_9, a7_10, trivial⟩
theorem a7_12 : Closes C0 J w7_12 b7_12 h7_12 := unit_shut u7_12 trivial
theorem a7_13 : Closes C0 J w7_13 b7_13 h7_13 := unit_shut u7_13 trivial
theorem a7_14 : Closes C0 J w7_14 b7_14 h7_14 := unit_shut u7_14 ⟨a7_3, a7_11, a7_12, a7_13, trivial⟩
theorem a7_15 : Closes C0 J w7_15 b7_15 h7_15 := unit_shut u7_15 ⟨a7_14, trivial⟩
theorem c7 : (⟨R7, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a7_15
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem a8_1 : Closes C0 J w8_1 b8_1 h8_1 := unit_shut u8_1 trivial
theorem a8_2 : Closes C0 J w8_2 b8_2 h8_2 := unit_shut u8_2 trivial
theorem a8_3 : Closes C0 J w8_3 b8_3 h8_3 := unit_shut u8_3 ⟨a8_2, trivial⟩
theorem a8_4 : Closes C0 J w8_4 b8_4 h8_4 := unit_shut u8_4 ⟨a8_0, a8_1, a8_3, trivial⟩
theorem a8_5 : Closes C0 J w8_5 b8_5 h8_5 := unit_shut u8_5 trivial
theorem a8_6 : Closes C0 J w8_6 b8_6 h8_6 := unit_shut u8_6 ⟨a8_5, trivial⟩
theorem a8_7 : Closes C0 J w8_7 b8_7 h8_7 := unit_shut u8_7 trivial
theorem a8_8 : Closes C0 J w8_8 b8_8 h8_8 := unit_shut u8_8 ⟨a8_7, trivial⟩
theorem a8_9 : Closes C0 J w8_9 b8_9 h8_9 := unit_shut u8_9 trivial
theorem a8_10 : Closes C0 J w8_10 b8_10 h8_10 := unit_shut u8_10 ⟨a8_8, a8_9, trivial⟩
theorem a8_11 : Closes C0 J w8_11 b8_11 h8_11 := unit_shut u8_11 ⟨a8_6, a8_10, trivial⟩
theorem a8_12 : Closes C0 J w8_12 b8_12 h8_12 := unit_shut u8_12 ⟨a8_4, a8_11, trivial⟩
theorem a8_13 : Closes C0 J w8_13 b8_13 h8_13 := unit_shut u8_13 trivial
theorem a8_14 : Closes C0 J w8_14 b8_14 h8_14 := unit_shut u8_14 trivial
theorem a8_15 : Closes C0 J w8_15 b8_15 h8_15 := unit_shut u8_15 ⟨a8_13, a8_14, trivial⟩
theorem a8_16 : Closes C0 J w8_16 b8_16 h8_16 := unit_shut u8_16 trivial
theorem a8_17 : Closes C0 J w8_17 b8_17 h8_17 := unit_shut u8_17 ⟨a8_12, a8_15, a8_16, trivial⟩
theorem a8_18 : Closes C0 J w8_18 b8_18 h8_18 := unit_shut u8_18 ⟨a8_17, trivial⟩
theorem c8 : (⟨R8, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a8_18
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem a9_1 : Closes C0 J w9_1 b9_1 h9_1 := unit_shut u9_1 trivial
theorem a9_2 : Closes C0 J w9_2 b9_2 h9_2 := unit_shut u9_2 trivial
theorem a9_3 : Closes C0 J w9_3 b9_3 h9_3 := unit_shut u9_3 trivial
theorem a9_4 : Closes C0 J w9_4 b9_4 h9_4 := unit_shut u9_4 ⟨a9_3, trivial⟩
theorem a9_5 : Closes C0 J w9_5 b9_5 h9_5 := unit_shut u9_5 trivial
theorem a9_6 : Closes C0 J w9_6 b9_6 h9_6 := unit_shut u9_6 ⟨a9_4, a9_5, trivial⟩
theorem a9_7 : Closes C0 J w9_7 b9_7 h9_7 := unit_shut u9_7 trivial
theorem a9_8 : Closes C0 J w9_8 b9_8 h9_8 := unit_shut u9_8 trivial
theorem a9_9 : Closes C0 J w9_9 b9_9 h9_9 := unit_shut u9_9 trivial
theorem a9_10 : Closes C0 J w9_10 b9_10 h9_10 := unit_shut u9_10 ⟨a9_2, a9_6, a9_7, a9_8, a9_9, trivial⟩
theorem a9_11 : Closes C0 J w9_11 b9_11 h9_11 := unit_shut u9_11 ⟨a9_0, a9_1, a9_10, trivial⟩
theorem a9_12 : Closes C0 J w9_12 b9_12 h9_12 := unit_shut u9_12 trivial
theorem a9_13 : Closes C0 J w9_13 b9_13 h9_13 := unit_shut u9_13 trivial
theorem a9_14 : Closes C0 J w9_14 b9_14 h9_14 := unit_shut u9_14 ⟨a9_13, trivial⟩
theorem a9_15 : Closes C0 J w9_15 b9_15 h9_15 := unit_shut u9_15 trivial
theorem a9_16 : Closes C0 J w9_16 b9_16 h9_16 := unit_shut u9_16 trivial
theorem a9_17 : Closes C0 J w9_17 b9_17 h9_17 := unit_shut u9_17 trivial
theorem a9_18 : Closes C0 J w9_18 b9_18 h9_18 := unit_shut u9_18 ⟨a9_17, trivial⟩
theorem a9_19 : Closes C0 J w9_19 b9_19 h9_19 := unit_shut u9_19 trivial
theorem a9_20 : Closes C0 J w9_20 b9_20 h9_20 := unit_shut u9_20 ⟨a9_18, a9_19, trivial⟩
theorem a9_21 : Closes C0 J w9_21 b9_21 h9_21 := unit_shut u9_21 trivial
theorem a9_22 : Closes C0 J w9_22 b9_22 h9_22 := unit_shut u9_22 ⟨a9_20, a9_21, trivial⟩
theorem a9_23 : Closes C0 J w9_23 b9_23 h9_23 := unit_shut u9_23 trivial
theorem a9_24 : Closes C0 J w9_24 b9_24 h9_24 := unit_shut u9_24 ⟨a9_23, trivial⟩
theorem a9_25 : Closes C0 J w9_25 b9_25 h9_25 := unit_shut u9_25 ⟨a9_12, a9_14, a9_15, a9_16, a9_22, a9_24, trivial⟩
theorem a9_26 : Closes C0 J w9_26 b9_26 h9_26 := unit_shut u9_26 trivial
theorem a9_27 : Closes C0 J w9_27 b9_27 h9_27 := unit_shut u9_27 trivial
theorem a9_28 : Closes C0 J w9_28 b9_28 h9_28 := unit_shut u9_28 ⟨a9_27, trivial⟩
theorem a9_29 : Closes C0 J w9_29 b9_29 h9_29 := unit_shut u9_29 trivial
theorem a9_30 : Closes C0 J w9_30 b9_30 h9_30 := unit_shut u9_30 ⟨a9_29, trivial⟩
theorem a9_31 : Closes C0 J w9_31 b9_31 h9_31 := unit_shut u9_31 ⟨a9_26, a9_28, a9_30, trivial⟩
theorem a9_32 : Closes C0 J w9_32 b9_32 h9_32 := unit_shut u9_32 ⟨a9_11, a9_25, a9_31, trivial⟩
theorem c9 : (⟨R9, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a9_32
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem a10_1 : Closes C0 J w10_1 b10_1 h10_1 := unit_shut u10_1 trivial
theorem a10_2 : Closes C0 J w10_2 b10_2 h10_2 := unit_shut u10_2 trivial
theorem a10_3 : Closes C0 J w10_3 b10_3 h10_3 := unit_shut u10_3 trivial
theorem a10_4 : Closes C0 J w10_4 b10_4 h10_4 := unit_shut u10_4 ⟨a10_0, a10_1, a10_2, a10_3, trivial⟩
theorem a10_5 : Closes C0 J w10_5 b10_5 h10_5 := unit_shut u10_5 trivial
theorem a10_6 : Closes C0 J w10_6 b10_6 h10_6 := unit_shut u10_6 ⟨a10_4, a10_5, trivial⟩
theorem a10_7 : Closes C0 J w10_7 b10_7 h10_7 := unit_shut u10_7 trivial
theorem a10_8 : Closes C0 J w10_8 b10_8 h10_8 := unit_shut u10_8 ⟨a10_7, trivial⟩
theorem a10_9 : Closes C0 J w10_9 b10_9 h10_9 := unit_shut u10_9 ⟨a10_8, trivial⟩
theorem a10_10 : Closes C0 J w10_10 b10_10 h10_10 := unit_shut u10_10 trivial
theorem a10_11 : Closes C0 J w10_11 b10_11 h10_11 := unit_shut u10_11 ⟨a10_10, trivial⟩
theorem a10_12 : Closes C0 J w10_12 b10_12 h10_12 := unit_shut u10_12 trivial
theorem a10_13 : Closes C0 J w10_13 b10_13 h10_13 := unit_shut u10_13 trivial
theorem a10_14 : Closes C0 J w10_14 b10_14 h10_14 := unit_shut u10_14 trivial
theorem a10_15 : Closes C0 J w10_15 b10_15 h10_15 := unit_shut u10_15 ⟨a10_9, a10_11, a10_12, a10_13, a10_14, trivial⟩
theorem a10_16 : Closes C0 J w10_16 b10_16 h10_16 := unit_shut u10_16 trivial
theorem a10_17 : Closes C0 J w10_17 b10_17 h10_17 := unit_shut u10_17 trivial
theorem a10_18 : Closes C0 J w10_18 b10_18 h10_18 := unit_shut u10_18 trivial
theorem a10_19 : Closes C0 J w10_19 b10_19 h10_19 := unit_shut u10_19 ⟨a10_17, a10_18, trivial⟩
theorem a10_20 : Closes C0 J w10_20 b10_20 h10_20 := unit_shut u10_20 ⟨a10_6, a10_15, a10_16, a10_19, trivial⟩
theorem c10 : (⟨R10, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a10_20
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem a11_1 : Closes C0 J w11_1 b11_1 h11_1 := unit_shut u11_1 ⟨a11_0, trivial⟩
theorem a11_2 : Closes C0 J w11_2 b11_2 h11_2 := unit_shut u11_2 ⟨a11_1, trivial⟩
theorem a11_3 : Closes C0 J w11_3 b11_3 h11_3 := unit_shut u11_3 trivial
theorem a11_4 : Closes C0 J w11_4 b11_4 h11_4 := unit_shut u11_4 ⟨a11_3, trivial⟩
theorem a11_5 : Closes C0 J w11_5 b11_5 h11_5 := unit_shut u11_5 trivial
theorem a11_6 : Closes C0 J w11_6 b11_6 h11_6 := unit_shut u11_6 ⟨a11_5, trivial⟩
theorem a11_7 : Closes C0 J w11_7 b11_7 h11_7 := unit_shut u11_7 trivial
theorem a11_8 : Closes C0 J w11_8 b11_8 h11_8 := unit_shut u11_8 ⟨a11_7, trivial⟩
theorem a11_9 : Closes C0 J w11_9 b11_9 h11_9 := unit_shut u11_9 ⟨a11_8, trivial⟩
theorem a11_10 : Closes C0 J w11_10 b11_10 h11_10 := unit_shut u11_10 ⟨a11_4, a11_6, a11_9, trivial⟩
theorem a11_11 : Closes C0 J w11_11 b11_11 h11_11 := unit_shut u11_11 trivial
theorem a11_12 : Closes C0 J w11_12 b11_12 h11_12 := unit_shut u11_12 trivial
theorem a11_13 : Closes C0 J w11_13 b11_13 h11_13 := unit_shut u11_13 ⟨a11_11, a11_12, trivial⟩
theorem a11_14 : Closes C0 J w11_14 b11_14 h11_14 := unit_shut u11_14 trivial
theorem a11_15 : Closes C0 J w11_15 b11_15 h11_15 := unit_shut u11_15 ⟨a11_14, trivial⟩
theorem a11_16 : Closes C0 J w11_16 b11_16 h11_16 := unit_shut u11_16 ⟨a11_15, trivial⟩
theorem a11_17 : Closes C0 J w11_17 b11_17 h11_17 := unit_shut u11_17 trivial
theorem a11_18 : Closes C0 J w11_18 b11_18 h11_18 := unit_shut u11_18 ⟨a11_17, trivial⟩
theorem a11_19 : Closes C0 J w11_19 b11_19 h11_19 := unit_shut u11_19 trivial
theorem a11_20 : Closes C0 J w11_20 b11_20 h11_20 := unit_shut u11_20 ⟨a11_19, trivial⟩
theorem a11_21 : Closes C0 J w11_21 b11_21 h11_21 := unit_shut u11_21 trivial
theorem a11_22 : Closes C0 J w11_22 b11_22 h11_22 := unit_shut u11_22 ⟨a11_21, trivial⟩
theorem a11_23 : Closes C0 J w11_23 b11_23 h11_23 := unit_shut u11_23 ⟨a11_22, trivial⟩
theorem a11_24 : Closes C0 J w11_24 b11_24 h11_24 := unit_shut u11_24 trivial
theorem a11_25 : Closes C0 J w11_25 b11_25 h11_25 := unit_shut u11_25 trivial
theorem a11_26 : Closes C0 J w11_26 b11_26 h11_26 := unit_shut u11_26 ⟨a11_23, a11_24, a11_25, trivial⟩
theorem a11_27 : Closes C0 J w11_27 b11_27 h11_27 := unit_shut u11_27 ⟨a11_26, trivial⟩
theorem a11_28 : Closes C0 J w11_28 b11_28 h11_28 := unit_shut u11_28 ⟨a11_20, a11_27, trivial⟩
theorem a11_29 : Closes C0 J w11_29 b11_29 h11_29 := unit_shut u11_29 ⟨a11_2, a11_10, a11_13, a11_16, a11_18, a11_28, trivial⟩
theorem a11_30 : Closes C0 J w11_30 b11_30 h11_30 := unit_shut u11_30 trivial
theorem a11_31 : Closes C0 J w11_31 b11_31 h11_31 := unit_shut u11_31 ⟨a11_30, trivial⟩
theorem a11_32 : Closes C0 J w11_32 b11_32 h11_32 := unit_shut u11_32 ⟨a11_31, trivial⟩
theorem a11_33 : Closes C0 J w11_33 b11_33 h11_33 := unit_shut u11_33 trivial
theorem a11_34 : Closes C0 J w11_34 b11_34 h11_34 := unit_shut u11_34 trivial
theorem a11_35 : Closes C0 J w11_35 b11_35 h11_35 := unit_shut u11_35 trivial
theorem a11_36 : Closes C0 J w11_36 b11_36 h11_36 := unit_shut u11_36 ⟨a11_29, a11_32, a11_33, a11_34, a11_35, trivial⟩
theorem c11 : (⟨R11, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a11_36
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem a12_1 : Closes C0 J w12_1 b12_1 h12_1 := unit_shut u12_1 ⟨a12_0, trivial⟩
theorem a12_2 : Closes C0 J w12_2 b12_2 h12_2 := unit_shut u12_2 ⟨a12_1, trivial⟩
theorem c12 : (⟨R12, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a12_2
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem a13_1 : Closes C0 J w13_1 b13_1 h13_1 := unit_shut u13_1 trivial
theorem a13_2 : Closes C0 J w13_2 b13_2 h13_2 := unit_shut u13_2 ⟨a13_1, trivial⟩
theorem a13_3 : Closes C0 J w13_3 b13_3 h13_3 := unit_shut u13_3 trivial
theorem a13_4 : Closes C0 J w13_4 b13_4 h13_4 := unit_shut u13_4 trivial
theorem a13_5 : Closes C0 J w13_5 b13_5 h13_5 := unit_shut u13_5 ⟨a13_3, a13_4, trivial⟩
theorem a13_6 : Closes C0 J w13_6 b13_6 h13_6 := unit_shut u13_6 ⟨a13_2, a13_5, trivial⟩
theorem a13_7 : Closes C0 J w13_7 b13_7 h13_7 := unit_shut u13_7 trivial
theorem a13_8 : Closes C0 J w13_8 b13_8 h13_8 := unit_shut u13_8 ⟨a13_7, trivial⟩
theorem a13_9 : Closes C0 J w13_9 b13_9 h13_9 := unit_shut u13_9 ⟨a13_8, trivial⟩
theorem a13_10 : Closes C0 J w13_10 b13_10 h13_10 := unit_shut u13_10 trivial
theorem a13_11 : Closes C0 J w13_11 b13_11 h13_11 := unit_shut u13_11 trivial
theorem a13_12 : Closes C0 J w13_12 b13_12 h13_12 := unit_shut u13_12 ⟨a13_10, a13_11, trivial⟩
theorem a13_13 : Closes C0 J w13_13 b13_13 h13_13 := unit_shut u13_13 trivial
theorem a13_14 : Closes C0 J w13_14 b13_14 h13_14 := unit_shut u13_14 ⟨a13_9, a13_12, a13_13, trivial⟩
theorem a13_15 : Closes C0 J w13_15 b13_15 h13_15 := unit_shut u13_15 ⟨a13_0, a13_6, a13_14, trivial⟩
theorem a13_16 : Closes C0 J w13_16 b13_16 h13_16 := unit_shut u13_16 ⟨a13_15, trivial⟩
theorem c13 : (⟨R13, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a13_16
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem a14_1 : Closes C0 J w14_1 b14_1 h14_1 := unit_shut u14_1 trivial
theorem a14_2 : Closes C0 J w14_2 b14_2 h14_2 := unit_shut u14_2 ⟨a14_1, trivial⟩
theorem a14_3 : Closes C0 J w14_3 b14_3 h14_3 := unit_shut u14_3 trivial
theorem a14_4 : Closes C0 J w14_4 b14_4 h14_4 := unit_shut u14_4 trivial
theorem a14_5 : Closes C0 J w14_5 b14_5 h14_5 := unit_shut u14_5 ⟨a14_0, a14_2, a14_3, a14_4, trivial⟩
theorem a14_6 : Closes C0 J w14_6 b14_6 h14_6 := unit_shut u14_6 trivial
theorem a14_7 : Closes C0 J w14_7 b14_7 h14_7 := unit_shut u14_7 ⟨a14_5, a14_6, trivial⟩
theorem a14_8 : Closes C0 J w14_8 b14_8 h14_8 := unit_shut u14_8 trivial
theorem a14_9 : Closes C0 J w14_9 b14_9 h14_9 := unit_shut u14_9 ⟨a14_8, trivial⟩
theorem a14_10 : Closes C0 J w14_10 b14_10 h14_10 := unit_shut u14_10 trivial
theorem a14_11 : Closes C0 J w14_11 b14_11 h14_11 := unit_shut u14_11 trivial
theorem a14_12 : Closes C0 J w14_12 b14_12 h14_12 := unit_shut u14_12 trivial
theorem a14_13 : Closes C0 J w14_13 b14_13 h14_13 := unit_shut u14_13 trivial
theorem a14_14 : Closes C0 J w14_14 b14_14 h14_14 := unit_shut u14_14 ⟨a14_10, a14_11, a14_12, a14_13, trivial⟩
theorem a14_15 : Closes C0 J w14_15 b14_15 h14_15 := unit_shut u14_15 trivial
theorem a14_16 : Closes C0 J w14_16 b14_16 h14_16 := unit_shut u14_16 trivial
theorem a14_17 : Closes C0 J w14_17 b14_17 h14_17 := unit_shut u14_17 trivial
theorem a14_18 : Closes C0 J w14_18 b14_18 h14_18 := unit_shut u14_18 trivial
theorem a14_19 : Closes C0 J w14_19 b14_19 h14_19 := unit_shut u14_19 trivial
theorem a14_20 : Closes C0 J w14_20 b14_20 h14_20 := unit_shut u14_20 ⟨a14_19, trivial⟩
theorem a14_21 : Closes C0 J w14_21 b14_21 h14_21 := unit_shut u14_21 ⟨a14_9, a14_14, a14_15, a14_16, a14_17, a14_18, a14_20, trivial⟩
theorem a14_22 : Closes C0 J w14_22 b14_22 h14_22 := unit_shut u14_22 trivial
theorem a14_23 : Closes C0 J w14_23 b14_23 h14_23 := unit_shut u14_23 trivial
theorem a14_24 : Closes C0 J w14_24 b14_24 h14_24 := unit_shut u14_24 trivial
theorem a14_25 : Closes C0 J w14_25 b14_25 h14_25 := unit_shut u14_25 ⟨a14_24, trivial⟩
theorem a14_26 : Closes C0 J w14_26 b14_26 h14_26 := unit_shut u14_26 ⟨a14_21, a14_22, a14_23, a14_25, trivial⟩
theorem a14_27 : Closes C0 J w14_27 b14_27 h14_27 := unit_shut u14_27 trivial
theorem a14_28 : Closes C0 J w14_28 b14_28 h14_28 := unit_shut u14_28 trivial
theorem a14_29 : Closes C0 J w14_29 b14_29 h14_29 := unit_shut u14_29 ⟨a14_28, trivial⟩
theorem a14_30 : Closes C0 J w14_30 b14_30 h14_30 := unit_shut u14_30 ⟨a14_29, trivial⟩
theorem a14_31 : Closes C0 J w14_31 b14_31 h14_31 := unit_shut u14_31 ⟨a14_30, trivial⟩
theorem a14_32 : Closes C0 J w14_32 b14_32 h14_32 := unit_shut u14_32 ⟨a14_27, a14_31, trivial⟩
theorem a14_33 : Closes C0 J w14_33 b14_33 h14_33 := unit_shut u14_33 trivial
theorem a14_34 : Closes C0 J w14_34 b14_34 h14_34 := unit_shut u14_34 trivial
theorem a14_35 : Closes C0 J w14_35 b14_35 h14_35 := unit_shut u14_35 ⟨a14_33, a14_34, trivial⟩
theorem a14_36 : Closes C0 J w14_36 b14_36 h14_36 := unit_shut u14_36 ⟨a14_35, trivial⟩
theorem a14_37 : Closes C0 J w14_37 b14_37 h14_37 := unit_shut u14_37 ⟨a14_32, a14_36, trivial⟩
theorem a14_38 : Closes C0 J w14_38 b14_38 h14_38 := unit_shut u14_38 trivial
theorem a14_39 : Closes C0 J w14_39 b14_39 h14_39 := unit_shut u14_39 ⟨a14_7, a14_26, a14_37, a14_38, trivial⟩
theorem c14 : (⟨R14, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a14_39
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem a15_1 : Closes C0 J w15_1 b15_1 h15_1 := unit_shut u15_1 trivial
theorem a15_2 : Closes C0 J w15_2 b15_2 h15_2 := unit_shut u15_2 ⟨a15_1, trivial⟩
theorem a15_3 : Closes C0 J w15_3 b15_3 h15_3 := unit_shut u15_3 ⟨a15_0, a15_2, trivial⟩
theorem a15_4 : Closes C0 J w15_4 b15_4 h15_4 := unit_shut u15_4 trivial
theorem a15_5 : Closes C0 J w15_5 b15_5 h15_5 := unit_shut u15_5 ⟨a15_4, trivial⟩
theorem a15_6 : Closes C0 J w15_6 b15_6 h15_6 := unit_shut u15_6 trivial
theorem a15_7 : Closes C0 J w15_7 b15_7 h15_7 := unit_shut u15_7 ⟨a15_5, a15_6, trivial⟩
theorem a15_8 : Closes C0 J w15_8 b15_8 h15_8 := unit_shut u15_8 ⟨a15_3, a15_7, trivial⟩
theorem a15_9 : Closes C0 J w15_9 b15_9 h15_9 := unit_shut u15_9 trivial
theorem a15_10 : Closes C0 J w15_10 b15_10 h15_10 := unit_shut u15_10 trivial
theorem a15_11 : Closes C0 J w15_11 b15_11 h15_11 := unit_shut u15_11 ⟨a15_8, a15_9, a15_10, trivial⟩
theorem c15 : (⟨R15, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a15_11
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem a16_1 : Closes C0 J w16_1 b16_1 h16_1 := unit_shut u16_1 trivial
theorem a16_2 : Closes C0 J w16_2 b16_2 h16_2 := unit_shut u16_2 ⟨a16_1, trivial⟩
theorem a16_3 : Closes C0 J w16_3 b16_3 h16_3 := unit_shut u16_3 trivial
theorem a16_4 : Closes C0 J w16_4 b16_4 h16_4 := unit_shut u16_4 ⟨a16_3, trivial⟩
theorem a16_5 : Closes C0 J w16_5 b16_5 h16_5 := unit_shut u16_5 trivial
theorem a16_6 : Closes C0 J w16_6 b16_6 h16_6 := unit_shut u16_6 trivial
theorem a16_7 : Closes C0 J w16_7 b16_7 h16_7 := unit_shut u16_7 ⟨a16_5, a16_6, trivial⟩
theorem a16_8 : Closes C0 J w16_8 b16_8 h16_8 := unit_shut u16_8 ⟨a16_4, a16_7, trivial⟩
theorem a16_9 : Closes C0 J w16_9 b16_9 h16_9 := unit_shut u16_9 trivial
theorem a16_10 : Closes C0 J w16_10 b16_10 h16_10 := unit_shut u16_10 ⟨a16_8, a16_9, trivial⟩
theorem a16_11 : Closes C0 J w16_11 b16_11 h16_11 := unit_shut u16_11 trivial
theorem a16_12 : Closes C0 J w16_12 b16_12 h16_12 := unit_shut u16_12 ⟨a16_11, trivial⟩
theorem a16_13 : Closes C0 J w16_13 b16_13 h16_13 := unit_shut u16_13 trivial
theorem a16_14 : Closes C0 J w16_14 b16_14 h16_14 := unit_shut u16_14 ⟨a16_13, trivial⟩
theorem a16_15 : Closes C0 J w16_15 b16_15 h16_15 := unit_shut u16_15 ⟨a16_12, a16_14, trivial⟩
theorem a16_16 : Closes C0 J w16_16 b16_16 h16_16 := unit_shut u16_16 ⟨a16_15, trivial⟩
theorem a16_17 : Closes C0 J w16_17 b16_17 h16_17 := unit_shut u16_17 trivial
theorem a16_18 : Closes C0 J w16_18 b16_18 h16_18 := unit_shut u16_18 ⟨a16_0, a16_2, a16_10, a16_16, a16_17, trivial⟩
theorem a16_19 : Closes C0 J w16_19 b16_19 h16_19 := unit_shut u16_19 trivial
theorem a16_20 : Closes C0 J w16_20 b16_20 h16_20 := unit_shut u16_20 ⟨a16_18, a16_19, trivial⟩
theorem c16 : (⟨R16, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a16_20
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem a17_1 : Closes C0 J w17_1 b17_1 h17_1 := unit_shut u17_1 trivial
theorem a17_2 : Closes C0 J w17_2 b17_2 h17_2 := unit_shut u17_2 trivial
theorem a17_3 : Closes C0 J w17_3 b17_3 h17_3 := unit_shut u17_3 ⟨a17_1, a17_2, trivial⟩
theorem a17_4 : Closes C0 J w17_4 b17_4 h17_4 := unit_shut u17_4 ⟨a17_0, a17_3, trivial⟩
theorem a17_5 : Closes C0 J w17_5 b17_5 h17_5 := unit_shut u17_5 trivial
theorem a17_6 : Closes C0 J w17_6 b17_6 h17_6 := unit_shut u17_6 trivial
theorem a17_7 : Closes C0 J w17_7 b17_7 h17_7 := unit_shut u17_7 ⟨a17_4, a17_5, a17_6, trivial⟩
theorem c17 : (⟨R17, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a17_7
def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.nil))))))))))))))))))
theorem search : Search J C00 N :=
  roots_ok (rh := 4) (R := Q0) tabOk_C00 (q0)
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 1 2 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C12
#print axioms T23.Gen.C12.among
