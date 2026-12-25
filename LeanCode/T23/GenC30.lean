import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenC30U0
import T23.GenC30U1
import T23.GenC30U2

/-! # Class 30: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C30
open Hull27 Finset

theorem good : goodHulls HH nH 0 = true := by decide +kernel
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_29 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem a0_1 : Closes C0 J w0_1 b0_1 h0_1 := unit_shut u0_1 trivial
theorem a0_2 : Closes C0 J w0_2 b0_2 h0_2 := unit_shut u0_2 trivial
theorem a0_3 : Closes C0 J w0_3 b0_3 h0_3 := unit_shut u0_3 ⟨a0_0, a0_1, a0_2, trivial⟩
theorem a0_4 : Closes C0 J w0_4 b0_4 h0_4 := unit_shut u0_4 trivial
theorem a0_5 : Closes C0 J w0_5 b0_5 h0_5 := unit_shut u0_5 trivial
theorem a0_6 : Closes C0 J w0_6 b0_6 h0_6 := unit_shut u0_6 trivial
theorem a0_7 : Closes C0 J w0_7 b0_7 h0_7 := unit_shut u0_7 ⟨a0_4, a0_5, a0_6, trivial⟩
theorem a0_8 : Closes C0 J w0_8 b0_8 h0_8 := unit_shut u0_8 trivial
theorem a0_9 : Closes C0 J w0_9 b0_9 h0_9 := unit_shut u0_9 trivial
theorem a0_10 : Closes C0 J w0_10 b0_10 h0_10 := unit_shut u0_10 trivial
theorem a0_11 : Closes C0 J w0_11 b0_11 h0_11 := unit_shut u0_11 ⟨a0_3, a0_7, a0_8, a0_9, a0_10, trivial⟩
theorem a0_12 : Closes C0 J w0_12 b0_12 h0_12 := unit_shut u0_12 trivial
theorem a0_13 : Closes C0 J w0_13 b0_13 h0_13 := unit_shut u0_13 trivial
theorem a0_14 : Closes C0 J w0_14 b0_14 h0_14 := unit_shut u0_14 ⟨a0_13, trivial⟩
theorem a0_15 : Closes C0 J w0_15 b0_15 h0_15 := unit_shut u0_15 ⟨a0_11, a0_12, a0_14, trivial⟩
theorem a0_16 : Closes C0 J w0_16 b0_16 h0_16 := unit_shut u0_16 trivial
theorem a0_17 : Closes C0 J w0_17 b0_17 h0_17 := unit_shut u0_17 trivial
theorem a0_18 : Closes C0 J w0_18 b0_18 h0_18 := unit_shut u0_18 ⟨a0_16, a0_17, trivial⟩
theorem a0_19 : Closes C0 J w0_19 b0_19 h0_19 := unit_shut u0_19 trivial
theorem a0_20 : Closes C0 J w0_20 b0_20 h0_20 := unit_shut u0_20 ⟨a0_19, trivial⟩
theorem a0_21 : Closes C0 J w0_21 b0_21 h0_21 := unit_shut u0_21 ⟨a0_18, a0_20, trivial⟩
theorem a0_22 : Closes C0 J w0_22 b0_22 h0_22 := unit_shut u0_22 trivial
theorem a0_23 : Closes C0 J w0_23 b0_23 h0_23 := unit_shut u0_23 ⟨a0_22, trivial⟩
theorem a0_24 : Closes C0 J w0_24 b0_24 h0_24 := unit_shut u0_24 ⟨a0_23, trivial⟩
theorem a0_25 : Closes C0 J w0_25 b0_25 h0_25 := unit_shut u0_25 ⟨a0_21, a0_24, trivial⟩
theorem a0_26 : Closes C0 J w0_26 b0_26 h0_26 := unit_shut u0_26 trivial
theorem a0_27 : Closes C0 J w0_27 b0_27 h0_27 := unit_shut u0_27 ⟨a0_26, trivial⟩
theorem a0_28 : Closes C0 J w0_28 b0_28 h0_28 := unit_shut u0_28 ⟨a0_27, trivial⟩
theorem a0_29 : Closes C0 J w0_29 b0_29 h0_29 := unit_shut u0_29 ⟨a0_15, a0_25, a0_28, trivial⟩
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_29
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem a1_1 : Closes C0 J w1_1 b1_1 h1_1 := unit_shut u1_1 trivial
theorem a1_2 : Closes C0 J w1_2 b1_2 h1_2 := unit_shut u1_2 trivial
theorem a1_3 : Closes C0 J w1_3 b1_3 h1_3 := unit_shut u1_3 ⟨a1_0, a1_1, a1_2, trivial⟩
theorem a1_4 : Closes C0 J w1_4 b1_4 h1_4 := unit_shut u1_4 trivial
theorem a1_5 : Closes C0 J w1_5 b1_5 h1_5 := unit_shut u1_5 ⟨a1_4, trivial⟩
theorem a1_6 : Closes C0 J w1_6 b1_6 h1_6 := unit_shut u1_6 ⟨a1_3, a1_5, trivial⟩
theorem a1_7 : Closes C0 J w1_7 b1_7 h1_7 := unit_shut u1_7 trivial
theorem a1_8 : Closes C0 J w1_8 b1_8 h1_8 := unit_shut u1_8 ⟨a1_7, trivial⟩
theorem a1_9 : Closes C0 J w1_9 b1_9 h1_9 := unit_shut u1_9 ⟨a1_8, trivial⟩
theorem a1_10 : Closes C0 J w1_10 b1_10 h1_10 := unit_shut u1_10 ⟨a1_6, a1_9, trivial⟩
theorem a1_11 : Closes C0 J w1_11 b1_11 h1_11 := unit_shut u1_11 ⟨a1_10, trivial⟩
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_11
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem a2_1 : Closes C0 J w2_1 b2_1 h2_1 := unit_shut u2_1 ⟨a2_0, trivial⟩
theorem a2_2 : Closes C0 J w2_2 b2_2 h2_2 := unit_shut u2_2 ⟨a2_1, trivial⟩
theorem a2_3 : Closes C0 J w2_3 b2_3 h2_3 := unit_shut u2_3 ⟨a2_2, trivial⟩
theorem a2_4 : Closes C0 J w2_4 b2_4 h2_4 := unit_shut u2_4 ⟨a2_3, trivial⟩
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_4
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem a3_1 : Closes C0 J w3_1 b3_1 h3_1 := unit_shut u3_1 ⟨a3_0, trivial⟩
theorem a3_2 : Closes C0 J w3_2 b3_2 h3_2 := unit_shut u3_2 ⟨a3_1, trivial⟩
theorem a3_3 : Closes C0 J w3_3 b3_3 h3_3 := unit_shut u3_3 ⟨a3_2, trivial⟩
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_3
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem c4 : (⟨R4, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a4_0
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem c5 : (⟨R5, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a5_0
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem a6_1 : Closes C0 J w6_1 b6_1 h6_1 := unit_shut u6_1 ⟨a6_0, trivial⟩
theorem a6_2 : Closes C0 J w6_2 b6_2 h6_2 := unit_shut u6_2 ⟨a6_1, trivial⟩
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_2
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
def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.nil))))))))))))))))))
theorem search : Search J C00 N :=
  roots_ok (rh := 4) (R := Q0) tabOk_C00 (q0)
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 3 0 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C30
#print axioms T23.Gen.C30.among
