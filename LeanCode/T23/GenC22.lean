import T23.GenRoot
import T23.GenUnit
import T23.GenZero
import T23.GenGood
import T23.GenBlk
import T23.GenC22G0
import T23.GenC22G1
import T23.GenC22G2
import T23.GenC22G3
import T23.GenC22G4
import T23.GenC22G5
import T23.GenC22G6
import T23.GenC22G7
import T23.GenC22G8
import T23.GenC22G9
import T23.GenC22G10
import T23.GenC22G11
import T23.GenC22G12
import T23.GenC22G13
import T23.GenC22G14
import T23.GenC22G15
import T23.GenC22G16
import T23.GenC22G17
import T23.GenC22G18
import T23.GenC22G19
import T23.GenC22G20
import T23.GenC22G21
import T23.GenC22G22
import T23.GenC22G23
import T23.GenC22G24
import T23.GenC22G25
import T23.GenC22G26
import T23.GenC22G27
import T23.GenC22G28
import T23.GenC22G29
import T23.GenC22G30
import T23.GenC22G31
import T23.GenC22G32
import T23.GenC22G33
import T23.GenC22G34
import T23.GenC22G35
import T23.GenC22G36
import T23.GenC22G37
import T23.GenC22G38
import T23.GenC22G39
import T23.GenC22G40
import T23.GenC22G41
import T23.GenC22G42
import T23.GenC22G43
import T23.GenC22G44
import T23.GenC22G45
import T23.GenC22G46
import T23.GenC22G47
import T23.GenC22G48
import T23.GenC22G49
import T23.GenC22G50
import T23.GenC22U0
import T23.GenC22U1
import T23.GenC22U2
import T23.GenC22U3
import T23.GenC22U4
import T23.GenC22U5
import T23.GenC22U6
import T23.GenC22U7
import T23.GenC22U8
import T23.GenC22U9
import T23.GenC22U10
import T23.GenC22U11
import T23.GenC22U12
import T23.GenC22U13
import T23.GenC22U14
import T23.GenC22U15
import T23.GenC22U16
import T23.GenC22U17
import T23.GenC22U18
import T23.GenC22U19
import T23.GenC22U20
import T23.GenC22U21
import T23.GenC22U22
import T23.GenC22U23
import T23.GenC22U24
import T23.GenC22U25
import T23.GenC22U26
import T23.GenC22U27
import T23.GenC22U28
import T23.GenC22U29
import T23.GenC22U30
import T23.GenC22U31
import T23.GenC22U32
import T23.GenC22U33
import T23.GenC22U34
import T23.GenC22U35
import T23.GenC22U36
import T23.GenC22U37
import T23.GenC22U38
import T23.GenC22U39
import T23.GenC22U40
import T23.GenC22U41
import T23.GenC22U42
import T23.GenC22U43
import T23.GenC22U44
import T23.GenC22U45
import T23.GenC22U46
import T23.GenC22U47
import T23.GenC22U48
import T23.GenC22U49
import T23.GenC22U50
import T23.GenC22U51
import T23.GenC22U52
import T23.GenC22U53
import T23.GenC22U54
import T23.GenC22U55
import T23.GenC22U56
import T23.GenC22U57
import T23.GenC22U58
import T23.GenC22U59
import T23.GenC22U60
import T23.GenC22U61
import T23.GenC22U62
import T23.GenC22U63
import T23.GenC22U64
import T23.GenC22U65
import T23.GenC22U66
import T23.GenC22U67
import T23.GenC22U68
import T23.GenC22U69
import T23.GenC22U70
import T23.GenC22U71
import T23.GenC22U72
import T23.GenC22U73
import T23.GenC22U74
import T23.GenC22U75
import T23.GenC22U76
import T23.GenC22U77
import T23.GenC22U78
import T23.GenC22U79
import T23.GenC22U80
import T23.GenC22U81
import T23.GenC22U82
import T23.GenC22U83
import T23.GenC22U84
import T23.GenC22U85
import T23.GenC22U86
import T23.GenC22U87
import T23.GenC22U88
import T23.GenC22U89
import T23.GenC22U90
import T23.GenC22U91
import T23.GenC22U92
import T23.GenC22U93
import T23.GenC22U94
import T23.GenC22U95
import T23.GenC22U96
import T23.GenC22U97
import T23.GenC22U98
import T23.GenC22U99
import T23.GenC22U100
import T23.GenC22U101
import T23.GenC22U102
import T23.GenC22U103
import T23.GenC22U104
import T23.GenC22U105
import T23.GenC22U106
import T23.GenC22U107
import T23.GenC22U108
import T23.GenC22U109
import T23.GenC22U110
import T23.GenC22U111
import T23.GenC22U112
import T23.GenC22U113
import T23.GenC22U114
import T23.GenC22U115
import T23.GenC22U116
import T23.GenC22U117
import T23.GenC22U118
import T23.GenC22U119
import T23.GenC22U120
import T23.GenC22U121

/-! # Class 22: the hull of a minimizer is excluded by the test with nine labels, or it is a hull of the list, or its mirror image -/

set_option maxRecDepth 100000
set_option Elab.async false
namespace T23.Gen.C22
open Hull27 Finset

/-- the list as one number -/
noncomputable def HH : ℕ := listB HT nH
theorem bl0 : Blks Good HT nH 0 := Blks.nil
theorem bl25 : Blks Good HT nH 25 := (((((((((((((((((((((((((bl0.snoc (inBlk_good_full g0) (by decide +kernel)).snoc (inBlk_good_full g1) (by decide +kernel)).snoc (inBlk_good_full g2) (by decide +kernel)).snoc (inBlk_good_full g3) (by decide +kernel)).snoc (inBlk_good_full g4) (by decide +kernel)).snoc (inBlk_good_full g5) (by decide +kernel)).snoc (inBlk_good_full g6) (by decide +kernel)).snoc (inBlk_good_full g7) (by decide +kernel)).snoc (inBlk_good_full g8) (by decide +kernel)).snoc (inBlk_good_full g9) (by decide +kernel)).snoc (inBlk_good_full g10) (by decide +kernel)).snoc (inBlk_good_full g11) (by decide +kernel)).snoc (inBlk_good_full g12) (by decide +kernel)).snoc (inBlk_good_full g13) (by decide +kernel)).snoc (inBlk_good_full g14) (by decide +kernel)).snoc (inBlk_good_full g15) (by decide +kernel)).snoc (inBlk_good_full g16) (by decide +kernel)).snoc (inBlk_good_full g17) (by decide +kernel)).snoc (inBlk_good_full g18) (by decide +kernel)).snoc (inBlk_good_full g19) (by decide +kernel)).snoc (inBlk_good_full g20) (by decide +kernel)).snoc (inBlk_good_full g21) (by decide +kernel)).snoc (inBlk_good_full g22) (by decide +kernel)).snoc (inBlk_good_full g23) (by decide +kernel)).snoc (inBlk_good_full g24) (by decide +kernel))
theorem bl50 : Blks Good HT nH 50 := (((((((((((((((((((((((((bl25.snoc (inBlk_good_full g25) (by decide +kernel)).snoc (inBlk_good_full g26) (by decide +kernel)).snoc (inBlk_good_full g27) (by decide +kernel)).snoc (inBlk_good_full g28) (by decide +kernel)).snoc (inBlk_good_full g29) (by decide +kernel)).snoc (inBlk_good_full g30) (by decide +kernel)).snoc (inBlk_good_full g31) (by decide +kernel)).snoc (inBlk_good_full g32) (by decide +kernel)).snoc (inBlk_good_full g33) (by decide +kernel)).snoc (inBlk_good_full g34) (by decide +kernel)).snoc (inBlk_good_full g35) (by decide +kernel)).snoc (inBlk_good_full g36) (by decide +kernel)).snoc (inBlk_good_full g37) (by decide +kernel)).snoc (inBlk_good_full g38) (by decide +kernel)).snoc (inBlk_good_full g39) (by decide +kernel)).snoc (inBlk_good_full g40) (by decide +kernel)).snoc (inBlk_good_full g41) (by decide +kernel)).snoc (inBlk_good_full g42) (by decide +kernel)).snoc (inBlk_good_full g43) (by decide +kernel)).snoc (inBlk_good_full g44) (by decide +kernel)).snoc (inBlk_good_full g45) (by decide +kernel)).snoc (inBlk_good_full g46) (by decide +kernel)).snoc (inBlk_good_full g47) (by decide +kernel)).snoc (inBlk_good_full g48) (by decide +kernel)).snoc (inBlk_good_full g49) (by decide +kernel))
theorem bl75 : Blks Good HT nH 75 := (((((((((((((((((((((((((bl50.snoc (inBlk_good_full g50) (by decide +kernel)).snoc (inBlk_good_full g51) (by decide +kernel)).snoc (inBlk_good_full g52) (by decide +kernel)).snoc (inBlk_good_full g53) (by decide +kernel)).snoc (inBlk_good_full g54) (by decide +kernel)).snoc (inBlk_good_full g55) (by decide +kernel)).snoc (inBlk_good_full g56) (by decide +kernel)).snoc (inBlk_good_full g57) (by decide +kernel)).snoc (inBlk_good_full g58) (by decide +kernel)).snoc (inBlk_good_full g59) (by decide +kernel)).snoc (inBlk_good_full g60) (by decide +kernel)).snoc (inBlk_good_full g61) (by decide +kernel)).snoc (inBlk_good_full g62) (by decide +kernel)).snoc (inBlk_good_full g63) (by decide +kernel)).snoc (inBlk_good_full g64) (by decide +kernel)).snoc (inBlk_good_full g65) (by decide +kernel)).snoc (inBlk_good_full g66) (by decide +kernel)).snoc (inBlk_good_full g67) (by decide +kernel)).snoc (inBlk_good_full g68) (by decide +kernel)).snoc (inBlk_good_full g69) (by decide +kernel)).snoc (inBlk_good_full g70) (by decide +kernel)).snoc (inBlk_good_full g71) (by decide +kernel)).snoc (inBlk_good_full g72) (by decide +kernel)).snoc (inBlk_good_full g73) (by decide +kernel)).snoc (inBlk_good_full g74) (by decide +kernel))
theorem bl100 : Blks Good HT nH 100 := (((((((((((((((((((((((((bl75.snoc (inBlk_good_full g75) (by decide +kernel)).snoc (inBlk_good_full g76) (by decide +kernel)).snoc (inBlk_good_full g77) (by decide +kernel)).snoc (inBlk_good_full g78) (by decide +kernel)).snoc (inBlk_good_full g79) (by decide +kernel)).snoc (inBlk_good_full g80) (by decide +kernel)).snoc (inBlk_good_full g81) (by decide +kernel)).snoc (inBlk_good_full g82) (by decide +kernel)).snoc (inBlk_good_full g83) (by decide +kernel)).snoc (inBlk_good_full g84) (by decide +kernel)).snoc (inBlk_good_full g85) (by decide +kernel)).snoc (inBlk_good_full g86) (by decide +kernel)).snoc (inBlk_good_full g87) (by decide +kernel)).snoc (inBlk_good_full g88) (by decide +kernel)).snoc (inBlk_good_full g89) (by decide +kernel)).snoc (inBlk_good_full g90) (by decide +kernel)).snoc (inBlk_good_full g91) (by decide +kernel)).snoc (inBlk_good_full g92) (by decide +kernel)).snoc (inBlk_good_full g93) (by decide +kernel)).snoc (inBlk_good_full g94) (by decide +kernel)).snoc (inBlk_good_full g95) (by decide +kernel)).snoc (inBlk_good_full g96) (by decide +kernel)).snoc (inBlk_good_full g97) (by decide +kernel)).snoc (inBlk_good_full g98) (by decide +kernel)).snoc (inBlk_good_full g99) (by decide +kernel))
theorem bl125 : Blks Good HT nH 125 := (((((((((((((((((((((((((bl100.snoc (inBlk_good_full g100) (by decide +kernel)).snoc (inBlk_good_full g101) (by decide +kernel)).snoc (inBlk_good_full g102) (by decide +kernel)).snoc (inBlk_good_full g103) (by decide +kernel)).snoc (inBlk_good_full g104) (by decide +kernel)).snoc (inBlk_good_full g105) (by decide +kernel)).snoc (inBlk_good_full g106) (by decide +kernel)).snoc (inBlk_good_full g107) (by decide +kernel)).snoc (inBlk_good_full g108) (by decide +kernel)).snoc (inBlk_good_full g109) (by decide +kernel)).snoc (inBlk_good_full g110) (by decide +kernel)).snoc (inBlk_good_full g111) (by decide +kernel)).snoc (inBlk_good_full g112) (by decide +kernel)).snoc (inBlk_good_full g113) (by decide +kernel)).snoc (inBlk_good_full g114) (by decide +kernel)).snoc (inBlk_good_full g115) (by decide +kernel)).snoc (inBlk_good_full g116) (by decide +kernel)).snoc (inBlk_good_full g117) (by decide +kernel)).snoc (inBlk_good_full g118) (by decide +kernel)).snoc (inBlk_good_full g119) (by decide +kernel)).snoc (inBlk_good_full g120) (by decide +kernel)).snoc (inBlk_good_full g121) (by decide +kernel)).snoc (inBlk_good_full g122) (by decide +kernel)).snoc (inBlk_good_full g123) (by decide +kernel)).snoc (inBlk_good_full g124) (by decide +kernel))
theorem bl150 : Blks Good HT nH 150 := (((((((((((((((((((((((((bl125.snoc (inBlk_good_full g125) (by decide +kernel)).snoc (inBlk_good_full g126) (by decide +kernel)).snoc (inBlk_good_full g127) (by decide +kernel)).snoc (inBlk_good_full g128) (by decide +kernel)).snoc (inBlk_good_full g129) (by decide +kernel)).snoc (inBlk_good_full g130) (by decide +kernel)).snoc (inBlk_good_full g131) (by decide +kernel)).snoc (inBlk_good_full g132) (by decide +kernel)).snoc (inBlk_good_full g133) (by decide +kernel)).snoc (inBlk_good_full g134) (by decide +kernel)).snoc (inBlk_good_full g135) (by decide +kernel)).snoc (inBlk_good_full g136) (by decide +kernel)).snoc (inBlk_good_full g137) (by decide +kernel)).snoc (inBlk_good_full g138) (by decide +kernel)).snoc (inBlk_good_full g139) (by decide +kernel)).snoc (inBlk_good_full g140) (by decide +kernel)).snoc (inBlk_good_full g141) (by decide +kernel)).snoc (inBlk_good_full g142) (by decide +kernel)).snoc (inBlk_good_full g143) (by decide +kernel)).snoc (inBlk_good_full g144) (by decide +kernel)).snoc (inBlk_good_full g145) (by decide +kernel)).snoc (inBlk_good_full g146) (by decide +kernel)).snoc (inBlk_good_full g147) (by decide +kernel)).snoc (inBlk_good_full g148) (by decide +kernel)).snoc (inBlk_good_full g149) (by decide +kernel))
theorem bl175 : Blks Good HT nH 175 := (((((((((((((((((((((((((bl150.snoc (inBlk_good_full g150) (by decide +kernel)).snoc (inBlk_good_full g151) (by decide +kernel)).snoc (inBlk_good_full g152) (by decide +kernel)).snoc (inBlk_good_full g153) (by decide +kernel)).snoc (inBlk_good_full g154) (by decide +kernel)).snoc (inBlk_good_full g155) (by decide +kernel)).snoc (inBlk_good_full g156) (by decide +kernel)).snoc (inBlk_good_full g157) (by decide +kernel)).snoc (inBlk_good_full g158) (by decide +kernel)).snoc (inBlk_good_full g159) (by decide +kernel)).snoc (inBlk_good_full g160) (by decide +kernel)).snoc (inBlk_good_full g161) (by decide +kernel)).snoc (inBlk_good_full g162) (by decide +kernel)).snoc (inBlk_good_full g163) (by decide +kernel)).snoc (inBlk_good_full g164) (by decide +kernel)).snoc (inBlk_good_full g165) (by decide +kernel)).snoc (inBlk_good_full g166) (by decide +kernel)).snoc (inBlk_good_full g167) (by decide +kernel)).snoc (inBlk_good_full g168) (by decide +kernel)).snoc (inBlk_good_full g169) (by decide +kernel)).snoc (inBlk_good_full g170) (by decide +kernel)).snoc (inBlk_good_full g171) (by decide +kernel)).snoc (inBlk_good_full g172) (by decide +kernel)).snoc (inBlk_good_full g173) (by decide +kernel)).snoc (inBlk_good_full g174) (by decide +kernel))
theorem bl200 : Blks Good HT nH 200 := (((((((((((((((((((((((((bl175.snoc (inBlk_good_full g175) (by decide +kernel)).snoc (inBlk_good_full g176) (by decide +kernel)).snoc (inBlk_good_full g177) (by decide +kernel)).snoc (inBlk_good_full g178) (by decide +kernel)).snoc (inBlk_good_full g179) (by decide +kernel)).snoc (inBlk_good_full g180) (by decide +kernel)).snoc (inBlk_good_full g181) (by decide +kernel)).snoc (inBlk_good_full g182) (by decide +kernel)).snoc (inBlk_good_full g183) (by decide +kernel)).snoc (inBlk_good_full g184) (by decide +kernel)).snoc (inBlk_good_full g185) (by decide +kernel)).snoc (inBlk_good_full g186) (by decide +kernel)).snoc (inBlk_good_full g187) (by decide +kernel)).snoc (inBlk_good_full g188) (by decide +kernel)).snoc (inBlk_good_full g189) (by decide +kernel)).snoc (inBlk_good_full g190) (by decide +kernel)).snoc (inBlk_good_full g191) (by decide +kernel)).snoc (inBlk_good_full g192) (by decide +kernel)).snoc (inBlk_good_full g193) (by decide +kernel)).snoc (inBlk_good_full g194) (by decide +kernel)).snoc (inBlk_good_full g195) (by decide +kernel)).snoc (inBlk_good_full g196) (by decide +kernel)).snoc (inBlk_good_full g197) (by decide +kernel)).snoc (inBlk_good_full g198) (by decide +kernel)).snoc (inBlk_good_full g199) (by decide +kernel))
theorem bl204 : Blks Good HT nH 204 := ((((bl200.snoc (inBlk_good_full g200) (by decide +kernel)).snoc (inBlk_good_full g201) (by decide +kernel)).snoc (inBlk_good_full g202) (by decide +kernel)).snoc (inBlk_good g203 (by decide)) (by decide +kernel))
theorem good : goodHulls HH nH 0 = true := good_blks bl204 (by decide)
theorem h28 : ∀ k, cn N k ≤ 23 := by
  intro k; unfold cn N; rcases k - 4 with _ | _ | _ | _ | _ <;> simp
theorem e0 : encB w0_1 (stV R0 (cn N)) = true := by decide +kernel
theorem a0_0 : Closes C0 J w0_0 b0_0 h0_0 := unit_shut u0_0 trivial
theorem a0_1 : Closes C0 J w0_1 b0_1 h0_1 := unit_shut u0_1 ⟨a0_0, trivial⟩
theorem c0 : (⟨R0, C0⟩ : Stage).Closed J N := closed_shut e0 h28 a0_1
theorem a1_0 : Closes C0 J w1_0 b1_0 h1_0 := unit_shut u1_0 trivial
theorem a1_1 : Closes C0 J w1_1 b1_1 h1_1 := unit_shut u1_1 ⟨a1_0, trivial⟩
theorem a1_2 : Closes C0 J w1_2 b1_2 h1_2 := unit_shut u1_2 ⟨a1_1, trivial⟩
theorem a1_3 : Closes C0 J w1_3 b1_3 h1_3 := unit_shut u1_3 ⟨a1_2, trivial⟩
theorem a1_4 : Closes C0 J w1_4 b1_4 h1_4 := unit_shut u1_4 ⟨a1_3, trivial⟩
theorem a1_5 : Closes C0 J w1_5 b1_5 h1_5 := unit_shut u1_5 ⟨a1_4, trivial⟩
theorem c1 : (⟨R1, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a1_5
theorem a2_0 : Closes C0 J w2_0 b2_0 h2_0 := unit_shut u2_0 trivial
theorem a2_1 : Closes C0 J w2_1 b2_1 h2_1 := unit_shut u2_1 ⟨a2_0, trivial⟩
theorem c2 : (⟨R2, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a2_1
theorem a3_0 : Closes C0 J w3_0 b3_0 h3_0 := unit_shut u3_0 trivial
theorem a3_1 : Closes C0 J w3_1 b3_1 h3_1 := unit_shut u3_1 ⟨a3_0, trivial⟩
theorem c3 : (⟨R3, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a3_1
theorem a4_0 : Closes C0 J w4_0 b4_0 h4_0 := unit_shut u4_0 trivial
theorem a4_1 : Closes C0 J w4_1 b4_1 h4_1 := unit_shut u4_1 ⟨a4_0, trivial⟩
theorem c4 : (⟨R4, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a4_1
theorem a5_0 : Closes C0 J w5_0 b5_0 h5_0 := unit_shut u5_0 trivial
theorem a5_1 : Closes C0 J w5_1 b5_1 h5_1 := unit_shut u5_1 ⟨a5_0, trivial⟩
theorem a5_2 : Closes C0 J w5_2 b5_2 h5_2 := unit_shut u5_2 ⟨a5_1, trivial⟩
theorem a5_3 : Closes C0 J w5_3 b5_3 h5_3 := unit_shut u5_3 ⟨a5_2, trivial⟩
theorem a5_4 : Closes C0 J w5_4 b5_4 h5_4 := unit_shut u5_4 ⟨a5_3, trivial⟩
theorem a5_5 : Closes C0 J w5_5 b5_5 h5_5 := unit_shut u5_5 ⟨a5_4, trivial⟩
theorem c5 : (⟨R5, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a5_5
theorem a6_0 : Closes C0 J w6_0 b6_0 h6_0 := unit_shut u6_0 trivial
theorem a6_1 : Closes C0 J w6_1 b6_1 h6_1 := unit_shut u6_1 ⟨a6_0, trivial⟩
theorem c6 : (⟨R6, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a6_1
theorem a7_0 : Closes C0 J w7_0 b7_0 h7_0 := unit_shut u7_0 trivial
theorem a7_1 : Closes C0 J w7_1 b7_1 h7_1 := unit_shut u7_1 ⟨a7_0, trivial⟩
theorem a7_2 : Closes C0 J w7_2 b7_2 h7_2 := unit_shut u7_2 ⟨a7_1, trivial⟩
theorem c7 : (⟨R7, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a7_2
theorem a8_0 : Closes C0 J w8_0 b8_0 h8_0 := unit_shut u8_0 trivial
theorem a8_1 : Closes C0 J w8_1 b8_1 h8_1 := unit_shut u8_1 ⟨a8_0, trivial⟩
theorem a8_2 : Closes C0 J w8_2 b8_2 h8_2 := unit_shut u8_2 ⟨a8_1, trivial⟩
theorem c8 : (⟨R8, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a8_2
theorem a9_0 : Closes C0 J w9_0 b9_0 h9_0 := unit_shut u9_0 trivial
theorem a9_1 : Closes C0 J w9_1 b9_1 h9_1 := unit_shut u9_1 ⟨a9_0, trivial⟩
theorem c9 : (⟨R9, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a9_1
theorem a10_0 : Closes C0 J w10_0 b10_0 h10_0 := unit_shut u10_0 trivial
theorem a10_1 : Closes C0 J w10_1 b10_1 h10_1 := unit_shut u10_1 trivial
theorem a10_2 : Closes C0 J w10_2 b10_2 h10_2 := unit_shut u10_2 trivial
theorem a10_3 : Closes C0 J w10_3 b10_3 h10_3 := unit_shut u10_3 ⟨a10_1, a10_2, trivial⟩
theorem a10_4 : Closes C0 J w10_4 b10_4 h10_4 := unit_shut u10_4 ⟨a10_3, trivial⟩
theorem a10_5 : Closes C0 J w10_5 b10_5 h10_5 := unit_shut u10_5 ⟨a10_0, a10_4, trivial⟩
theorem a10_6 : Closes C0 J w10_6 b10_6 h10_6 := unit_shut u10_6 trivial
theorem a10_7 : Closes C0 J w10_7 b10_7 h10_7 := unit_shut u10_7 trivial
theorem a10_8 : Closes C0 J w10_8 b10_8 h10_8 := unit_shut u10_8 ⟨a10_5, a10_6, a10_7, trivial⟩
theorem a10_9 : Closes C0 J w10_9 b10_9 h10_9 := unit_shut u10_9 ⟨a10_8, trivial⟩
theorem a10_10 : Closes C0 J w10_10 b10_10 h10_10 := unit_shut u10_10 ⟨a10_9, trivial⟩
theorem a10_11 : Closes C0 J w10_11 b10_11 h10_11 := unit_shut u10_11 ⟨a10_10, trivial⟩
theorem a10_12 : Closes C0 J w10_12 b10_12 h10_12 := unit_shut u10_12 ⟨a10_11, trivial⟩
theorem c10 : (⟨R10, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a10_12
theorem a11_0 : Closes C0 J w11_0 b11_0 h11_0 := unit_shut u11_0 trivial
theorem a11_1 : Closes C0 J w11_1 b11_1 h11_1 := unit_shut u11_1 ⟨a11_0, trivial⟩
theorem c11 : (⟨R11, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a11_1
theorem a12_0 : Closes C0 J w12_0 b12_0 h12_0 := unit_shut u12_0 trivial
theorem a12_1 : Closes C0 J w12_1 b12_1 h12_1 := unit_shut u12_1 ⟨a12_0, trivial⟩
theorem c12 : (⟨R12, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a12_1
theorem a13_0 : Closes C0 J w13_0 b13_0 h13_0 := unit_shut u13_0 trivial
theorem a13_1 : Closes C0 J w13_1 b13_1 h13_1 := unit_shut u13_1 trivial
theorem a13_2 : Closes C0 J w13_2 b13_2 h13_2 := unit_shut u13_2 trivial
theorem a13_3 : Closes C0 J w13_3 b13_3 h13_3 := unit_shut u13_3 ⟨a13_1, a13_2, trivial⟩
theorem a13_4 : Closes C0 J w13_4 b13_4 h13_4 := unit_shut u13_4 ⟨a13_0, a13_3, trivial⟩
theorem a13_5 : Closes C0 J w13_5 b13_5 h13_5 := unit_shut u13_5 trivial
theorem a13_6 : Closes C0 J w13_6 b13_6 h13_6 := unit_shut u13_6 ⟨a13_5, trivial⟩
theorem a13_7 : Closes C0 J w13_7 b13_7 h13_7 := unit_shut u13_7 ⟨a13_4, a13_6, trivial⟩
theorem a13_8 : Closes C0 J w13_8 b13_8 h13_8 := unit_shut u13_8 ⟨a13_7, trivial⟩
theorem a13_9 : Closes C0 J w13_9 b13_9 h13_9 := unit_shut u13_9 ⟨a13_8, trivial⟩
theorem a13_10 : Closes C0 J w13_10 b13_10 h13_10 := unit_shut u13_10 ⟨a13_9, trivial⟩
theorem c13 : (⟨R13, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a13_10
theorem a14_0 : Closes C0 J w14_0 b14_0 h14_0 := unit_shut u14_0 trivial
theorem a14_1 : Closes C0 J w14_1 b14_1 h14_1 := unit_shut u14_1 ⟨a14_0, trivial⟩
theorem a14_2 : Closes C0 J w14_2 b14_2 h14_2 := unit_shut u14_2 ⟨a14_1, trivial⟩
theorem c14 : (⟨R14, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a14_2
theorem a15_0 : Closes C0 J w15_0 b15_0 h15_0 := unit_shut u15_0 trivial
theorem a15_1 : Closes C0 J w15_1 b15_1 h15_1 := unit_shut u15_1 ⟨a15_0, trivial⟩
theorem a15_2 : Closes C0 J w15_2 b15_2 h15_2 := unit_shut u15_2 ⟨a15_1, trivial⟩
theorem c15 : (⟨R15, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a15_2
theorem a16_0 : Closes C0 J w16_0 b16_0 h16_0 := unit_shut u16_0 trivial
theorem a16_1 : Closes C0 J w16_1 b16_1 h16_1 := unit_shut u16_1 ⟨a16_0, trivial⟩
theorem a16_2 : Closes C0 J w16_2 b16_2 h16_2 := unit_shut u16_2 ⟨a16_1, trivial⟩
theorem a16_3 : Closes C0 J w16_3 b16_3 h16_3 := unit_shut u16_3 ⟨a16_2, trivial⟩
theorem a16_4 : Closes C0 J w16_4 b16_4 h16_4 := unit_shut u16_4 trivial
theorem a16_5 : Closes C0 J w16_5 b16_5 h16_5 := unit_shut u16_5 trivial
theorem a16_6 : Closes C0 J w16_6 b16_6 h16_6 := unit_shut u16_6 ⟨a16_5, trivial⟩
theorem a16_7 : Closes C0 J w16_7 b16_7 h16_7 := unit_shut u16_7 trivial
theorem a16_8 : Closes C0 J w16_8 b16_8 h16_8 := unit_shut u16_8 trivial
theorem a16_9 : Closes C0 J w16_9 b16_9 h16_9 := unit_shut u16_9 ⟨a16_7, a16_8, trivial⟩
theorem a16_10 : Closes C0 J w16_10 b16_10 h16_10 := unit_shut u16_10 trivial
theorem a16_11 : Closes C0 J w16_11 b16_11 h16_11 := unit_shut u16_11 ⟨a16_9, a16_10, trivial⟩
theorem a16_12 : Closes C0 J w16_12 b16_12 h16_12 := unit_shut u16_12 ⟨a16_6, a16_11, trivial⟩
theorem a16_13 : Closes C0 J w16_13 b16_13 h16_13 := unit_shut u16_13 ⟨a16_3, a16_4, a16_12, trivial⟩
theorem a16_14 : Closes C0 J w16_14 b16_14 h16_14 := unit_shut u16_14 trivial
theorem a16_15 : Closes C0 J w16_15 b16_15 h16_15 := unit_shut u16_15 ⟨a16_14, trivial⟩
theorem a16_16 : Closes C0 J w16_16 b16_16 h16_16 := unit_shut u16_16 trivial
theorem a16_17 : Closes C0 J w16_17 b16_17 h16_17 := unit_shut u16_17 trivial
theorem a16_18 : Closes C0 J w16_18 b16_18 h16_18 := unit_shut u16_18 trivial
theorem a16_19 : Closes C0 J w16_19 b16_19 h16_19 := unit_shut u16_19 ⟨a16_16, a16_17, a16_18, trivial⟩
theorem a16_20 : Closes C0 J w16_20 b16_20 h16_20 := unit_shut u16_20 trivial
theorem a16_21 : Closes C0 J w16_21 b16_21 h16_21 := unit_shut u16_21 ⟨a16_13, a16_15, a16_19, a16_20, trivial⟩
theorem a16_22 : Closes C0 J w16_22 b16_22 h16_22 := unit_shut u16_22 ⟨a16_21, trivial⟩
theorem a16_23 : Closes C0 J w16_23 b16_23 h16_23 := unit_shut u16_23 ⟨a16_22, trivial⟩
theorem c16 : (⟨R16, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a16_23
theorem a17_0 : Closes C0 J w17_0 b17_0 h17_0 := unit_shut u17_0 trivial
theorem a17_1 : Closes C0 J w17_1 b17_1 h17_1 := unit_shut u17_1 ⟨a17_0, trivial⟩
theorem c17 : (⟨R17, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a17_1
theorem a18_0 : Closes C0 J w18_0 b18_0 h18_0 := unit_shut u18_0 trivial
theorem a18_1 : Closes C0 J w18_1 b18_1 h18_1 := unit_shut u18_1 ⟨a18_0, trivial⟩
theorem c18 : (⟨R18, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a18_1
theorem a19_0 : Closes C0 J w19_0 b19_0 h19_0 := unit_shut u19_0 trivial
theorem a19_1 : Closes C0 J w19_1 b19_1 h19_1 := unit_shut u19_1 ⟨a19_0, trivial⟩
theorem a19_2 : Closes C0 J w19_2 b19_2 h19_2 := unit_shut u19_2 ⟨a19_1, trivial⟩
theorem c19 : (⟨R19, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a19_2
theorem a20_0 : Closes C0 J w20_0 b20_0 h20_0 := unit_shut u20_0 trivial
theorem a20_1 : Closes C0 J w20_1 b20_1 h20_1 := unit_shut u20_1 trivial
theorem a20_2 : Closes C0 J w20_2 b20_2 h20_2 := unit_shut u20_2 ⟨a20_1, trivial⟩
theorem a20_3 : Closes C0 J w20_3 b20_3 h20_3 := unit_shut u20_3 trivial
theorem a20_4 : Closes C0 J w20_4 b20_4 h20_4 := unit_shut u20_4 ⟨a20_2, a20_3, trivial⟩
theorem a20_5 : Closes C0 J w20_5 b20_5 h20_5 := unit_shut u20_5 trivial
theorem a20_6 : Closes C0 J w20_6 b20_6 h20_6 := unit_shut u20_6 ⟨a20_5, trivial⟩
theorem a20_7 : Closes C0 J w20_7 b20_7 h20_7 := unit_shut u20_7 ⟨a20_0, a20_4, a20_6, trivial⟩
theorem a20_8 : Closes C0 J w20_8 b20_8 h20_8 := unit_shut u20_8 ⟨a20_7, trivial⟩
theorem a20_9 : Closes C0 J w20_9 b20_9 h20_9 := unit_shut u20_9 ⟨a20_8, trivial⟩
theorem a20_10 : Closes C0 J w20_10 b20_10 h20_10 := unit_shut u20_10 ⟨a20_9, trivial⟩
theorem a20_11 : Closes C0 J w20_11 b20_11 h20_11 := unit_shut u20_11 ⟨a20_10, trivial⟩
theorem c20 : (⟨R20, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a20_11
theorem a21_0 : Closes C0 J w21_0 b21_0 h21_0 := unit_shut u21_0 trivial
theorem a21_1 : Closes C0 J w21_1 b21_1 h21_1 := unit_shut u21_1 ⟨a21_0, trivial⟩
theorem a21_2 : Closes C0 J w21_2 b21_2 h21_2 := unit_shut u21_2 ⟨a21_1, trivial⟩
theorem c21 : (⟨R21, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a21_2
theorem a22_0 : Closes C0 J w22_0 b22_0 h22_0 := unit_shut u22_0 trivial
theorem a22_1 : Closes C0 J w22_1 b22_1 h22_1 := unit_shut u22_1 ⟨a22_0, trivial⟩
theorem a22_2 : Closes C0 J w22_2 b22_2 h22_2 := unit_shut u22_2 ⟨a22_1, trivial⟩
theorem c22 : (⟨R22, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a22_2
theorem a23_0 : Closes C0 J w23_0 b23_0 h23_0 := unit_shut u23_0 trivial
theorem a23_1 : Closes C0 J w23_1 b23_1 h23_1 := unit_shut u23_1 ⟨a23_0, trivial⟩
theorem a23_2 : Closes C0 J w23_2 b23_2 h23_2 := unit_shut u23_2 ⟨a23_1, trivial⟩
theorem c23 : (⟨R23, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a23_2
theorem a24_0 : Closes C0 J w24_0 b24_0 h24_0 := unit_shut u24_0 trivial
theorem a24_1 : Closes C0 J w24_1 b24_1 h24_1 := unit_shut u24_1 trivial
theorem a24_2 : Closes C0 J w24_2 b24_2 h24_2 := unit_shut u24_2 trivial
theorem a24_3 : Closes C0 J w24_3 b24_3 h24_3 := unit_shut u24_3 ⟨a24_0, a24_1, a24_2, trivial⟩
theorem a24_4 : Closes C0 J w24_4 b24_4 h24_4 := unit_shut u24_4 ⟨a24_3, trivial⟩
theorem a24_5 : Closes C0 J w24_5 b24_5 h24_5 := unit_shut u24_5 trivial
theorem a24_6 : Closes C0 J w24_6 b24_6 h24_6 := unit_shut u24_6 trivial
theorem a24_7 : Closes C0 J w24_7 b24_7 h24_7 := unit_shut u24_7 trivial
theorem a24_8 : Closes C0 J w24_8 b24_8 h24_8 := unit_shut u24_8 ⟨a24_7, trivial⟩
theorem a24_9 : Closes C0 J w24_9 b24_9 h24_9 := unit_shut u24_9 ⟨a24_8, trivial⟩
theorem a24_10 : Closes C0 J w24_10 b24_10 h24_10 := unit_shut u24_10 ⟨a24_6, a24_9, trivial⟩
theorem a24_11 : Closes C0 J w24_11 b24_11 h24_11 := unit_shut u24_11 trivial
theorem a24_12 : Closes C0 J w24_12 b24_12 h24_12 := unit_shut u24_12 ⟨a24_11, trivial⟩
theorem a24_13 : Closes C0 J w24_13 b24_13 h24_13 := unit_shut u24_13 trivial
theorem a24_14 : Closes C0 J w24_14 b24_14 h24_14 := unit_shut u24_14 ⟨a24_10, a24_12, a24_13, trivial⟩
theorem a24_15 : Closes C0 J w24_15 b24_15 h24_15 := unit_shut u24_15 ⟨a24_4, a24_5, a24_14, trivial⟩
theorem a24_16 : Closes C0 J w24_16 b24_16 h24_16 := unit_shut u24_16 trivial
theorem a24_17 : Closes C0 J w24_17 b24_17 h24_17 := unit_shut u24_17 trivial
theorem a24_18 : Closes C0 J w24_18 b24_18 h24_18 := unit_shut u24_18 trivial
theorem a24_19 : Closes C0 J w24_19 b24_19 h24_19 := unit_shut u24_19 trivial
theorem a24_20 : Closes C0 J w24_20 b24_20 h24_20 := unit_shut u24_20 ⟨a24_19, trivial⟩
theorem a24_21 : Closes C0 J w24_21 b24_21 h24_21 := unit_shut u24_21 ⟨a24_18, a24_20, trivial⟩
theorem a24_22 : Closes C0 J w24_22 b24_22 h24_22 := unit_shut u24_22 ⟨a24_15, a24_16, a24_17, a24_21, trivial⟩
theorem a24_23 : Closes C0 J w24_23 b24_23 h24_23 := unit_shut u24_23 ⟨a24_22, trivial⟩
theorem a24_24 : Closes C0 J w24_24 b24_24 h24_24 := unit_shut u24_24 ⟨a24_23, trivial⟩
theorem a24_25 : Closes C0 J w24_25 b24_25 h24_25 := unit_shut u24_25 ⟨a24_24, trivial⟩
theorem a24_26 : Closes C0 J w24_26 b24_26 h24_26 := unit_shut u24_26 ⟨a24_25, trivial⟩
theorem c24 : (⟨R24, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a24_26
theorem a25_0 : Closes C0 J w25_0 b25_0 h25_0 := unit_shut u25_0 trivial
theorem a25_1 : Closes C0 J w25_1 b25_1 h25_1 := unit_shut u25_1 ⟨a25_0, trivial⟩
theorem a25_2 : Closes C0 J w25_2 b25_2 h25_2 := unit_shut u25_2 ⟨a25_1, trivial⟩
theorem a25_3 : Closes C0 J w25_3 b25_3 h25_3 := unit_shut u25_3 ⟨a25_2, trivial⟩
theorem c25 : (⟨R25, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a25_3
theorem a26_0 : Closes C0 J w26_0 b26_0 h26_0 := unit_shut u26_0 trivial
theorem a26_1 : Closes C0 J w26_1 b26_1 h26_1 := unit_shut u26_1 ⟨a26_0, trivial⟩
theorem c26 : (⟨R26, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a26_1
theorem a27_0 : Closes C0 J w27_0 b27_0 h27_0 := unit_shut u27_0 trivial
theorem a27_1 : Closes C0 J w27_1 b27_1 h27_1 := unit_shut u27_1 ⟨a27_0, trivial⟩
theorem a27_2 : Closes C0 J w27_2 b27_2 h27_2 := unit_shut u27_2 ⟨a27_1, trivial⟩
theorem c27 : (⟨R27, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a27_2
theorem a28_0 : Closes C0 J w28_0 b28_0 h28_0 := unit_shut u28_0 trivial
theorem a28_1 : Closes C0 J w28_1 b28_1 h28_1 := unit_shut u28_1 ⟨a28_0, trivial⟩
theorem c28 : (⟨R28, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a28_1
theorem a29_0 : Closes C0 J w29_0 b29_0 h29_0 := unit_shut u29_0 trivial
theorem a29_1 : Closes C0 J w29_1 b29_1 h29_1 := unit_shut u29_1 ⟨a29_0, trivial⟩
theorem a29_2 : Closes C0 J w29_2 b29_2 h29_2 := unit_shut u29_2 ⟨a29_1, trivial⟩
theorem c29 : (⟨R29, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a29_2
theorem a30_0 : Closes C0 J w30_0 b30_0 h30_0 := unit_shut u30_0 trivial
theorem a30_1 : Closes C0 J w30_1 b30_1 h30_1 := unit_shut u30_1 ⟨a30_0, trivial⟩
theorem a30_2 : Closes C0 J w30_2 b30_2 h30_2 := unit_shut u30_2 trivial
theorem a30_3 : Closes C0 J w30_3 b30_3 h30_3 := unit_shut u30_3 trivial
theorem a30_4 : Closes C0 J w30_4 b30_4 h30_4 := unit_shut u30_4 trivial
theorem a30_5 : Closes C0 J w30_5 b30_5 h30_5 := unit_shut u30_5 ⟨a30_4, trivial⟩
theorem a30_6 : Closes C0 J w30_6 b30_6 h30_6 := unit_shut u30_6 ⟨a30_2, a30_3, a30_5, trivial⟩
theorem a30_7 : Closes C0 J w30_7 b30_7 h30_7 := unit_shut u30_7 trivial
theorem a30_8 : Closes C0 J w30_8 b30_8 h30_8 := unit_shut u30_8 ⟨a30_7, trivial⟩
theorem a30_9 : Closes C0 J w30_9 b30_9 h30_9 := unit_shut u30_9 trivial
theorem a30_10 : Closes C0 J w30_10 b30_10 h30_10 := unit_shut u30_10 ⟨a30_6, a30_8, a30_9, trivial⟩
theorem a30_11 : Closes C0 J w30_11 b30_11 h30_11 := unit_shut u30_11 ⟨a30_1, a30_10, trivial⟩
theorem a30_12 : Closes C0 J w30_12 b30_12 h30_12 := unit_shut u30_12 trivial
theorem a30_13 : Closes C0 J w30_13 b30_13 h30_13 := unit_shut u30_13 trivial
theorem a30_14 : Closes C0 J w30_14 b30_14 h30_14 := unit_shut u30_14 trivial
theorem a30_15 : Closes C0 J w30_15 b30_15 h30_15 := unit_shut u30_15 ⟨a30_12, a30_13, a30_14, trivial⟩
theorem a30_16 : Closes C0 J w30_16 b30_16 h30_16 := unit_shut u30_16 ⟨a30_15, trivial⟩
theorem a30_17 : Closes C0 J w30_17 b30_17 h30_17 := unit_shut u30_17 ⟨a30_11, a30_16, trivial⟩
theorem a30_18 : Closes C0 J w30_18 b30_18 h30_18 := unit_shut u30_18 ⟨a30_17, trivial⟩
theorem a30_19 : Closes C0 J w30_19 b30_19 h30_19 := unit_shut u30_19 ⟨a30_18, trivial⟩
theorem c30 : (⟨R30, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a30_19
theorem a31_0 : Closes C0 J w31_0 b31_0 h31_0 := unit_shut u31_0 trivial
theorem a31_1 : Closes C0 J w31_1 b31_1 h31_1 := unit_shut u31_1 ⟨a31_0, trivial⟩
theorem a31_2 : Closes C0 J w31_2 b31_2 h31_2 := unit_shut u31_2 ⟨a31_1, trivial⟩
theorem a31_3 : Closes C0 J w31_3 b31_3 h31_3 := unit_shut u31_3 ⟨a31_2, trivial⟩
theorem c31 : (⟨R31, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a31_3
theorem a32_0 : Closes C0 J w32_0 b32_0 h32_0 := unit_shut u32_0 trivial
theorem a32_1 : Closes C0 J w32_1 b32_1 h32_1 := unit_shut u32_1 trivial
theorem a32_2 : Closes C0 J w32_2 b32_2 h32_2 := unit_shut u32_2 trivial
theorem a32_3 : Closes C0 J w32_3 b32_3 h32_3 := unit_shut u32_3 trivial
theorem a32_4 : Closes C0 J w32_4 b32_4 h32_4 := unit_shut u32_4 ⟨a32_2, a32_3, trivial⟩
theorem a32_5 : Closes C0 J w32_5 b32_5 h32_5 := unit_shut u32_5 ⟨a32_1, a32_4, trivial⟩
theorem a32_6 : Closes C0 J w32_6 b32_6 h32_6 := unit_shut u32_6 trivial
theorem a32_7 : Closes C0 J w32_7 b32_7 h32_7 := unit_shut u32_7 trivial
theorem a32_8 : Closes C0 J w32_8 b32_8 h32_8 := unit_shut u32_8 ⟨a32_5, a32_6, a32_7, trivial⟩
theorem a32_9 : Closes C0 J w32_9 b32_9 h32_9 := unit_shut u32_9 trivial
theorem a32_10 : Closes C0 J w32_10 b32_10 h32_10 := unit_shut u32_10 ⟨a32_9, trivial⟩
theorem a32_11 : Closes C0 J w32_11 b32_11 h32_11 := unit_shut u32_11 trivial
theorem a32_12 : Closes C0 J w32_12 b32_12 h32_12 := unit_shut u32_12 trivial
theorem a32_13 : Closes C0 J w32_13 b32_13 h32_13 := unit_shut u32_13 trivial
theorem a32_14 : Closes C0 J w32_14 b32_14 h32_14 := unit_shut u32_14 ⟨a32_12, a32_13, trivial⟩
theorem a32_15 : Closes C0 J w32_15 b32_15 h32_15 := unit_shut u32_15 trivial
theorem a32_16 : Closes C0 J w32_16 b32_16 h32_16 := unit_shut u32_16 ⟨a32_14, a32_15, trivial⟩
theorem a32_17 : Closes C0 J w32_17 b32_17 h32_17 := unit_shut u32_17 trivial
theorem a32_18 : Closes C0 J w32_18 b32_18 h32_18 := unit_shut u32_18 ⟨a32_17, trivial⟩
theorem a32_19 : Closes C0 J w32_19 b32_19 h32_19 := unit_shut u32_19 trivial
theorem a32_20 : Closes C0 J w32_20 b32_20 h32_20 := unit_shut u32_20 ⟨a32_18, a32_19, trivial⟩
theorem a32_21 : Closes C0 J w32_21 b32_21 h32_21 := unit_shut u32_21 trivial
theorem a32_22 : Closes C0 J w32_22 b32_22 h32_22 := unit_shut u32_22 ⟨a32_11, a32_16, a32_20, a32_21, trivial⟩
theorem a32_23 : Closes C0 J w32_23 b32_23 h32_23 := unit_shut u32_23 ⟨a32_0, a32_8, a32_10, a32_22, trivial⟩
theorem a32_24 : Closes C0 J w32_24 b32_24 h32_24 := unit_shut u32_24 trivial
theorem a32_25 : Closes C0 J w32_25 b32_25 h32_25 := unit_shut u32_25 ⟨a32_24, trivial⟩
theorem a32_26 : Closes C0 J w32_26 b32_26 h32_26 := unit_shut u32_26 trivial
theorem a32_27 : Closes C0 J w32_27 b32_27 h32_27 := unit_shut u32_27 trivial
theorem a32_28 : Closes C0 J w32_28 b32_28 h32_28 := unit_shut u32_28 trivial
theorem a32_29 : Closes C0 J w32_29 b32_29 h32_29 := unit_shut u32_29 ⟨a32_26, a32_27, a32_28, trivial⟩
theorem a32_30 : Closes C0 J w32_30 b32_30 h32_30 := unit_shut u32_30 ⟨a32_29, trivial⟩
theorem a32_31 : Closes C0 J w32_31 b32_31 h32_31 := unit_shut u32_31 ⟨a32_23, a32_25, a32_30, trivial⟩
theorem a32_32 : Closes C0 J w32_32 b32_32 h32_32 := unit_shut u32_32 ⟨a32_31, trivial⟩
theorem a32_33 : Closes C0 J w32_33 b32_33 h32_33 := unit_shut u32_33 ⟨a32_32, trivial⟩
theorem c32 : (⟨R32, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a32_33
theorem a33_0 : Closes C0 J w33_0 b33_0 h33_0 := unit_shut u33_0 trivial
theorem a33_1 : Closes C0 J w33_1 b33_1 h33_1 := unit_shut u33_1 ⟨a33_0, trivial⟩
theorem a33_2 : Closes C0 J w33_2 b33_2 h33_2 := unit_shut u33_2 ⟨a33_1, trivial⟩
theorem c33 : (⟨R33, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a33_2
theorem a34_0 : Closes C0 J w34_0 b34_0 h34_0 := unit_shut u34_0 trivial
theorem a34_1 : Closes C0 J w34_1 b34_1 h34_1 := unit_shut u34_1 trivial
theorem a34_2 : Closes C0 J w34_2 b34_2 h34_2 := unit_shut u34_2 trivial
theorem a34_3 : Closes C0 J w34_3 b34_3 h34_3 := unit_shut u34_3 trivial
theorem a34_4 : Closes C0 J w34_4 b34_4 h34_4 := unit_shut u34_4 ⟨a34_1, a34_2, a34_3, trivial⟩
theorem a34_5 : Closes C0 J w34_5 b34_5 h34_5 := unit_shut u34_5 trivial
theorem a34_6 : Closes C0 J w34_6 b34_6 h34_6 := unit_shut u34_6 ⟨a34_4, a34_5, trivial⟩
theorem a34_7 : Closes C0 J w34_7 b34_7 h34_7 := unit_shut u34_7 trivial
theorem a34_8 : Closes C0 J w34_8 b34_8 h34_8 := unit_shut u34_8 ⟨a34_7, trivial⟩
theorem a34_9 : Closes C0 J w34_9 b34_9 h34_9 := unit_shut u34_9 trivial
theorem a34_10 : Closes C0 J w34_10 b34_10 h34_10 := unit_shut u34_10 trivial
theorem a34_11 : Closes C0 J w34_11 b34_11 h34_11 := unit_shut u34_11 ⟨a34_9, a34_10, trivial⟩
theorem a34_12 : Closes C0 J w34_12 b34_12 h34_12 := unit_shut u34_12 ⟨a34_8, a34_11, trivial⟩
theorem a34_13 : Closes C0 J w34_13 b34_13 h34_13 := unit_shut u34_13 trivial
theorem a34_14 : Closes C0 J w34_14 b34_14 h34_14 := unit_shut u34_14 ⟨a34_13, trivial⟩
theorem a34_15 : Closes C0 J w34_15 b34_15 h34_15 := unit_shut u34_15 ⟨a34_12, a34_14, trivial⟩
theorem a34_16 : Closes C0 J w34_16 b34_16 h34_16 := unit_shut u34_16 ⟨a34_0, a34_6, a34_15, trivial⟩
theorem a34_17 : Closes C0 J w34_17 b34_17 h34_17 := unit_shut u34_17 trivial
theorem a34_18 : Closes C0 J w34_18 b34_18 h34_18 := unit_shut u34_18 ⟨a34_17, trivial⟩
theorem a34_19 : Closes C0 J w34_19 b34_19 h34_19 := unit_shut u34_19 ⟨a34_18, trivial⟩
theorem a34_20 : Closes C0 J w34_20 b34_20 h34_20 := unit_shut u34_20 trivial
theorem a34_21 : Closes C0 J w34_21 b34_21 h34_21 := unit_shut u34_21 trivial
theorem a34_22 : Closes C0 J w34_22 b34_22 h34_22 := unit_shut u34_22 ⟨a34_19, a34_20, a34_21, trivial⟩
theorem a34_23 : Closes C0 J w34_23 b34_23 h34_23 := unit_shut u34_23 trivial
theorem a34_24 : Closes C0 J w34_24 b34_24 h34_24 := unit_shut u34_24 ⟨a34_16, a34_22, a34_23, trivial⟩
theorem a34_25 : Closes C0 J w34_25 b34_25 h34_25 := unit_shut u34_25 ⟨a34_24, trivial⟩
theorem c34 : (⟨R34, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a34_25
theorem a35_0 : Closes C0 J w35_0 b35_0 h35_0 := unit_shut u35_0 trivial
theorem a35_1 : Closes C0 J w35_1 b35_1 h35_1 := unit_shut u35_1 ⟨a35_0, trivial⟩
theorem c35 : (⟨R35, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a35_1
theorem a36_0 : Closes C0 J w36_0 b36_0 h36_0 := unit_shut u36_0 trivial
theorem a36_1 : Closes C0 J w36_1 b36_1 h36_1 := unit_shut u36_1 ⟨a36_0, trivial⟩
theorem a36_2 : Closes C0 J w36_2 b36_2 h36_2 := unit_shut u36_2 ⟨a36_1, trivial⟩
theorem c36 : (⟨R36, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a36_2
theorem a37_0 : Closes C0 J w37_0 b37_0 h37_0 := unit_shut u37_0 trivial
theorem a37_1 : Closes C0 J w37_1 b37_1 h37_1 := unit_shut u37_1 ⟨a37_0, trivial⟩
theorem a37_2 : Closes C0 J w37_2 b37_2 h37_2 := unit_shut u37_2 trivial
theorem a37_3 : Closes C0 J w37_3 b37_3 h37_3 := unit_shut u37_3 trivial
theorem a37_4 : Closes C0 J w37_4 b37_4 h37_4 := unit_shut u37_4 trivial
theorem a37_5 : Closes C0 J w37_5 b37_5 h37_5 := unit_shut u37_5 ⟨a37_4, trivial⟩
theorem a37_6 : Closes C0 J w37_6 b37_6 h37_6 := unit_shut u37_6 ⟨a37_2, a37_3, a37_5, trivial⟩
theorem a37_7 : Closes C0 J w37_7 b37_7 h37_7 := unit_shut u37_7 trivial
theorem a37_8 : Closes C0 J w37_8 b37_8 h37_8 := unit_shut u37_8 ⟨a37_7, trivial⟩
theorem a37_9 : Closes C0 J w37_9 b37_9 h37_9 := unit_shut u37_9 trivial
theorem a37_10 : Closes C0 J w37_10 b37_10 h37_10 := unit_shut u37_10 ⟨a37_6, a37_8, a37_9, trivial⟩
theorem a37_11 : Closes C0 J w37_11 b37_11 h37_11 := unit_shut u37_11 ⟨a37_1, a37_10, trivial⟩
theorem a37_12 : Closes C0 J w37_12 b37_12 h37_12 := unit_shut u37_12 trivial
theorem a37_13 : Closes C0 J w37_13 b37_13 h37_13 := unit_shut u37_13 trivial
theorem a37_14 : Closes C0 J w37_14 b37_14 h37_14 := unit_shut u37_14 trivial
theorem a37_15 : Closes C0 J w37_15 b37_15 h37_15 := unit_shut u37_15 ⟨a37_12, a37_13, a37_14, trivial⟩
theorem a37_16 : Closes C0 J w37_16 b37_16 h37_16 := unit_shut u37_16 ⟨a37_15, trivial⟩
theorem a37_17 : Closes C0 J w37_17 b37_17 h37_17 := unit_shut u37_17 ⟨a37_11, a37_16, trivial⟩
theorem a37_18 : Closes C0 J w37_18 b37_18 h37_18 := unit_shut u37_18 ⟨a37_17, trivial⟩
theorem a37_19 : Closes C0 J w37_19 b37_19 h37_19 := unit_shut u37_19 ⟨a37_18, trivial⟩
theorem a37_20 : Closes C0 J w37_20 b37_20 h37_20 := unit_shut u37_20 ⟨a37_19, trivial⟩
theorem c37 : (⟨R37, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a37_20
theorem a38_0 : Closes C0 J w38_0 b38_0 h38_0 := unit_shut u38_0 trivial
theorem a38_1 : Closes C0 J w38_1 b38_1 h38_1 := unit_shut u38_1 ⟨a38_0, trivial⟩
theorem a38_2 : Closes C0 J w38_2 b38_2 h38_2 := unit_shut u38_2 ⟨a38_1, trivial⟩
theorem a38_3 : Closes C0 J w38_3 b38_3 h38_3 := unit_shut u38_3 ⟨a38_2, trivial⟩
theorem c38 : (⟨R38, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a38_3
theorem a39_0 : Closes C0 J w39_0 b39_0 h39_0 := unit_shut u39_0 trivial
theorem a39_1 : Closes C0 J w39_1 b39_1 h39_1 := unit_shut u39_1 ⟨a39_0, trivial⟩
theorem a39_2 : Closes C0 J w39_2 b39_2 h39_2 := unit_shut u39_2 ⟨a39_1, trivial⟩
theorem c39 : (⟨R39, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a39_2
theorem a40_0 : Closes C0 J w40_0 b40_0 h40_0 := unit_shut u40_0 trivial
theorem a40_1 : Closes C0 J w40_1 b40_1 h40_1 := unit_shut u40_1 ⟨a40_0, trivial⟩
theorem a40_2 : Closes C0 J w40_2 b40_2 h40_2 := unit_shut u40_2 ⟨a40_1, trivial⟩
theorem c40 : (⟨R40, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a40_2
theorem a41_0 : Closes C0 J w41_0 b41_0 h41_0 := unit_shut u41_0 trivial
theorem a41_1 : Closes C0 J w41_1 b41_1 h41_1 := unit_shut u41_1 trivial
theorem a41_2 : Closes C0 J w41_2 b41_2 h41_2 := unit_shut u41_2 trivial
theorem a41_3 : Closes C0 J w41_3 b41_3 h41_3 := unit_shut u41_3 ⟨a41_0, a41_1, a41_2, trivial⟩
theorem a41_4 : Closes C0 J w41_4 b41_4 h41_4 := unit_shut u41_4 trivial
theorem a41_5 : Closes C0 J w41_5 b41_5 h41_5 := unit_shut u41_5 ⟨a41_3, a41_4, trivial⟩
theorem a41_6 : Closes C0 J w41_6 b41_6 h41_6 := unit_shut u41_6 ⟨a41_5, trivial⟩
theorem a41_7 : Closes C0 J w41_7 b41_7 h41_7 := unit_shut u41_7 trivial
theorem a41_8 : Closes C0 J w41_8 b41_8 h41_8 := unit_shut u41_8 ⟨a41_7, trivial⟩
theorem a41_9 : Closes C0 J w41_9 b41_9 h41_9 := unit_shut u41_9 trivial
theorem a41_10 : Closes C0 J w41_10 b41_10 h41_10 := unit_shut u41_10 trivial
theorem a41_11 : Closes C0 J w41_11 b41_11 h41_11 := unit_shut u41_11 ⟨a41_9, a41_10, trivial⟩
theorem a41_12 : Closes C0 J w41_12 b41_12 h41_12 := unit_shut u41_12 trivial
theorem a41_13 : Closes C0 J w41_13 b41_13 h41_13 := unit_shut u41_13 ⟨a41_11, a41_12, trivial⟩
theorem a41_14 : Closes C0 J w41_14 b41_14 h41_14 := unit_shut u41_14 ⟨a41_13, trivial⟩
theorem a41_15 : Closes C0 J w41_15 b41_15 h41_15 := unit_shut u41_15 trivial
theorem a41_16 : Closes C0 J w41_16 b41_16 h41_16 := unit_shut u41_16 ⟨a41_15, trivial⟩
theorem a41_17 : Closes C0 J w41_17 b41_17 h41_17 := unit_shut u41_17 trivial
theorem a41_18 : Closes C0 J w41_18 b41_18 h41_18 := unit_shut u41_18 ⟨a41_16, a41_17, trivial⟩
theorem a41_19 : Closes C0 J w41_19 b41_19 h41_19 := unit_shut u41_19 trivial
theorem a41_20 : Closes C0 J w41_20 b41_20 h41_20 := unit_shut u41_20 ⟨a41_14, a41_18, a41_19, trivial⟩
theorem a41_21 : Closes C0 J w41_21 b41_21 h41_21 := unit_shut u41_21 trivial
theorem a41_22 : Closes C0 J w41_22 b41_22 h41_22 := unit_shut u41_22 ⟨a41_21, trivial⟩
theorem a41_23 : Closes C0 J w41_23 b41_23 h41_23 := unit_shut u41_23 trivial
theorem a41_24 : Closes C0 J w41_24 b41_24 h41_24 := unit_shut u41_24 trivial
theorem a41_25 : Closes C0 J w41_25 b41_25 h41_25 := unit_shut u41_25 ⟨a41_23, a41_24, trivial⟩
theorem a41_26 : Closes C0 J w41_26 b41_26 h41_26 := unit_shut u41_26 trivial
theorem a41_27 : Closes C0 J w41_27 b41_27 h41_27 := unit_shut u41_27 ⟨a41_26, trivial⟩
theorem a41_28 : Closes C0 J w41_28 b41_28 h41_28 := unit_shut u41_28 ⟨a41_6, a41_8, a41_20, a41_22, a41_25, a41_27, trivial⟩
theorem a41_29 : Closes C0 J w41_29 b41_29 h41_29 := unit_shut u41_29 ⟨a41_28, trivial⟩
theorem c41 : (⟨R41, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a41_29
theorem a42_0 : Closes C0 J w42_0 b42_0 h42_0 := unit_shut u42_0 trivial
theorem a42_1 : Closes C0 J w42_1 b42_1 h42_1 := unit_shut u42_1 ⟨a42_0, trivial⟩
theorem a42_2 : Closes C0 J w42_2 b42_2 h42_2 := unit_shut u42_2 ⟨a42_1, trivial⟩
theorem a42_3 : Closes C0 J w42_3 b42_3 h42_3 := unit_shut u42_3 ⟨a42_2, trivial⟩
theorem c42 : (⟨R42, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a42_3
theorem a43_0 : Closes C0 J w43_0 b43_0 h43_0 := unit_shut u43_0 trivial
theorem a43_1 : Closes C0 J w43_1 b43_1 h43_1 := unit_shut u43_1 trivial
theorem a43_2 : Closes C0 J w43_2 b43_2 h43_2 := unit_shut u43_2 trivial
theorem a43_3 : Closes C0 J w43_3 b43_3 h43_3 := unit_shut u43_3 ⟨a43_1, a43_2, trivial⟩
theorem a43_4 : Closes C0 J w43_4 b43_4 h43_4 := unit_shut u43_4 trivial
theorem a43_5 : Closes C0 J w43_5 b43_5 h43_5 := unit_shut u43_5 ⟨a43_4, trivial⟩
theorem a43_6 : Closes C0 J w43_6 b43_6 h43_6 := unit_shut u43_6 ⟨a43_3, a43_5, trivial⟩
theorem a43_7 : Closes C0 J w43_7 b43_7 h43_7 := unit_shut u43_7 ⟨a43_6, trivial⟩
theorem a43_8 : Closes C0 J w43_8 b43_8 h43_8 := unit_shut u43_8 trivial
theorem a43_9 : Closes C0 J w43_9 b43_9 h43_9 := unit_shut u43_9 ⟨a43_8, trivial⟩
theorem a43_10 : Closes C0 J w43_10 b43_10 h43_10 := unit_shut u43_10 trivial
theorem a43_11 : Closes C0 J w43_11 b43_11 h43_11 := unit_shut u43_11 ⟨a43_9, a43_10, trivial⟩
theorem a43_12 : Closes C0 J w43_12 b43_12 h43_12 := unit_shut u43_12 ⟨a43_11, trivial⟩
theorem a43_13 : Closes C0 J w43_13 b43_13 h43_13 := unit_shut u43_13 trivial
theorem a43_14 : Closes C0 J w43_14 b43_14 h43_14 := unit_shut u43_14 ⟨a43_13, trivial⟩
theorem a43_15 : Closes C0 J w43_15 b43_15 h43_15 := unit_shut u43_15 trivial
theorem a43_16 : Closes C0 J w43_16 b43_16 h43_16 := unit_shut u43_16 trivial
theorem a43_17 : Closes C0 J w43_17 b43_17 h43_17 := unit_shut u43_17 trivial
theorem a43_18 : Closes C0 J w43_18 b43_18 h43_18 := unit_shut u43_18 ⟨a43_0, a43_7, a43_12, a43_14, a43_15, a43_16, a43_17, trivial⟩
theorem a43_19 : Closes C0 J w43_19 b43_19 h43_19 := unit_shut u43_19 trivial
theorem a43_20 : Closes C0 J w43_20 b43_20 h43_20 := unit_shut u43_20 ⟨a43_19, trivial⟩
theorem a43_21 : Closes C0 J w43_21 b43_21 h43_21 := unit_shut u43_21 ⟨a43_20, trivial⟩
theorem a43_22 : Closes C0 J w43_22 b43_22 h43_22 := unit_shut u43_22 ⟨a43_18, a43_21, trivial⟩
theorem a43_23 : Closes C0 J w43_23 b43_23 h43_23 := unit_shut u43_23 ⟨a43_22, trivial⟩
theorem c43 : (⟨R43, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a43_23
theorem a44_0 : Closes C0 J w44_0 b44_0 h44_0 := unit_shut u44_0 trivial
theorem a44_1 : Closes C0 J w44_1 b44_1 h44_1 := unit_shut u44_1 ⟨a44_0, trivial⟩
theorem a44_2 : Closes C0 J w44_2 b44_2 h44_2 := unit_shut u44_2 ⟨a44_1, trivial⟩
theorem c44 : (⟨R44, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a44_2
theorem a45_0 : Closes C0 J w45_0 b45_0 h45_0 := unit_shut u45_0 trivial
theorem a45_1 : Closes C0 J w45_1 b45_1 h45_1 := unit_shut u45_1 ⟨a45_0, trivial⟩
theorem a45_2 : Closes C0 J w45_2 b45_2 h45_2 := unit_shut u45_2 ⟨a45_1, trivial⟩
theorem c45 : (⟨R45, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a45_2
theorem a46_0 : Closes C0 J w46_0 b46_0 h46_0 := unit_shut u46_0 trivial
theorem a46_1 : Closes C0 J w46_1 b46_1 h46_1 := unit_shut u46_1 trivial
theorem a46_2 : Closes C0 J w46_2 b46_2 h46_2 := unit_shut u46_2 ⟨a46_0, a46_1, trivial⟩
theorem a46_3 : Closes C0 J w46_3 b46_3 h46_3 := unit_shut u46_3 trivial
theorem a46_4 : Closes C0 J w46_4 b46_4 h46_4 := unit_shut u46_4 ⟨a46_2, a46_3, trivial⟩
theorem a46_5 : Closes C0 J w46_5 b46_5 h46_5 := unit_shut u46_5 trivial
theorem a46_6 : Closes C0 J w46_6 b46_6 h46_6 := unit_shut u46_6 ⟨a46_5, trivial⟩
theorem a46_7 : Closes C0 J w46_7 b46_7 h46_7 := unit_shut u46_7 trivial
theorem a46_8 : Closes C0 J w46_8 b46_8 h46_8 := unit_shut u46_8 ⟨a46_7, trivial⟩
theorem a46_9 : Closes C0 J w46_9 b46_9 h46_9 := unit_shut u46_9 trivial
theorem a46_10 : Closes C0 J w46_10 b46_10 h46_10 := unit_shut u46_10 ⟨a46_9, trivial⟩
theorem a46_11 : Closes C0 J w46_11 b46_11 h46_11 := unit_shut u46_11 trivial
theorem a46_12 : Closes C0 J w46_12 b46_12 h46_12 := unit_shut u46_12 ⟨a46_6, a46_8, a46_10, a46_11, trivial⟩
theorem a46_13 : Closes C0 J w46_13 b46_13 h46_13 := unit_shut u46_13 trivial
theorem a46_14 : Closes C0 J w46_14 b46_14 h46_14 := unit_shut u46_14 ⟨a46_13, trivial⟩
theorem a46_15 : Closes C0 J w46_15 b46_15 h46_15 := unit_shut u46_15 trivial
theorem a46_16 : Closes C0 J w46_16 b46_16 h46_16 := unit_shut u46_16 ⟨a46_12, a46_14, a46_15, trivial⟩
theorem a46_17 : Closes C0 J w46_17 b46_17 h46_17 := unit_shut u46_17 ⟨a46_4, a46_16, trivial⟩
theorem a46_18 : Closes C0 J w46_18 b46_18 h46_18 := unit_shut u46_18 trivial
theorem a46_19 : Closes C0 J w46_19 b46_19 h46_19 := unit_shut u46_19 ⟨a46_18, trivial⟩
theorem a46_20 : Closes C0 J w46_20 b46_20 h46_20 := unit_shut u46_20 ⟨a46_19, trivial⟩
theorem a46_21 : Closes C0 J w46_21 b46_21 h46_21 := unit_shut u46_21 trivial
theorem a46_22 : Closes C0 J w46_22 b46_22 h46_22 := unit_shut u46_22 trivial
theorem a46_23 : Closes C0 J w46_23 b46_23 h46_23 := unit_shut u46_23 ⟨a46_20, a46_21, a46_22, trivial⟩
theorem a46_24 : Closes C0 J w46_24 b46_24 h46_24 := unit_shut u46_24 ⟨a46_17, a46_23, trivial⟩
theorem a46_25 : Closes C0 J w46_25 b46_25 h46_25 := unit_shut u46_25 ⟨a46_24, trivial⟩
theorem c46 : (⟨R46, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a46_25
theorem a47_0 : Closes C0 J w47_0 b47_0 h47_0 := unit_shut u47_0 trivial
theorem a47_1 : Closes C0 J w47_1 b47_1 h47_1 := unit_shut u47_1 trivial
theorem a47_2 : Closes C0 J w47_2 b47_2 h47_2 := unit_shut u47_2 ⟨a47_0, a47_1, trivial⟩
theorem a47_3 : Closes C0 J w47_3 b47_3 h47_3 := unit_shut u47_3 ⟨a47_2, trivial⟩
theorem c47 : (⟨R47, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a47_3
theorem a48_0 : Closes C0 J w48_0 b48_0 h48_0 := unit_shut u48_0 trivial
theorem a48_1 : Closes C0 J w48_1 b48_1 h48_1 := unit_shut u48_1 trivial
theorem a48_2 : Closes C0 J w48_2 b48_2 h48_2 := unit_shut u48_2 ⟨a48_1, trivial⟩
theorem a48_3 : Closes C0 J w48_3 b48_3 h48_3 := unit_shut u48_3 trivial
theorem a48_4 : Closes C0 J w48_4 b48_4 h48_4 := unit_shut u48_4 trivial
theorem a48_5 : Closes C0 J w48_5 b48_5 h48_5 := unit_shut u48_5 ⟨a48_2, a48_3, a48_4, trivial⟩
theorem a48_6 : Closes C0 J w48_6 b48_6 h48_6 := unit_shut u48_6 trivial
theorem a48_7 : Closes C0 J w48_7 b48_7 h48_7 := unit_shut u48_7 ⟨a48_5, a48_6, trivial⟩
theorem a48_8 : Closes C0 J w48_8 b48_8 h48_8 := unit_shut u48_8 trivial
theorem a48_9 : Closes C0 J w48_9 b48_9 h48_9 := unit_shut u48_9 ⟨a48_8, trivial⟩
theorem a48_10 : Closes C0 J w48_10 b48_10 h48_10 := unit_shut u48_10 trivial
theorem a48_11 : Closes C0 J w48_11 b48_11 h48_11 := unit_shut u48_11 ⟨a48_10, trivial⟩
theorem a48_12 : Closes C0 J w48_12 b48_12 h48_12 := unit_shut u48_12 trivial
theorem a48_13 : Closes C0 J w48_13 b48_13 h48_13 := unit_shut u48_13 ⟨a48_11, a48_12, trivial⟩
theorem a48_14 : Closes C0 J w48_14 b48_14 h48_14 := unit_shut u48_14 trivial
theorem a48_15 : Closes C0 J w48_15 b48_15 h48_15 := unit_shut u48_15 ⟨a48_13, a48_14, trivial⟩
theorem a48_16 : Closes C0 J w48_16 b48_16 h48_16 := unit_shut u48_16 trivial
theorem a48_17 : Closes C0 J w48_17 b48_17 h48_17 := unit_shut u48_17 trivial
theorem a48_18 : Closes C0 J w48_18 b48_18 h48_18 := unit_shut u48_18 ⟨a48_16, a48_17, trivial⟩
theorem a48_19 : Closes C0 J w48_19 b48_19 h48_19 := unit_shut u48_19 ⟨a48_18, trivial⟩
theorem a48_20 : Closes C0 J w48_20 b48_20 h48_20 := unit_shut u48_20 ⟨a48_0, a48_7, a48_9, a48_15, a48_19, trivial⟩
theorem a48_21 : Closes C0 J w48_21 b48_21 h48_21 := unit_shut u48_21 trivial
theorem a48_22 : Closes C0 J w48_22 b48_22 h48_22 := unit_shut u48_22 trivial
theorem a48_23 : Closes C0 J w48_23 b48_23 h48_23 := unit_shut u48_23 ⟨a48_22, trivial⟩
theorem a48_24 : Closes C0 J w48_24 b48_24 h48_24 := unit_shut u48_24 ⟨a48_23, trivial⟩
theorem a48_25 : Closes C0 J w48_25 b48_25 h48_25 := unit_shut u48_25 ⟨a48_24, trivial⟩
theorem a48_26 : Closes C0 J w48_26 b48_26 h48_26 := unit_shut u48_26 ⟨a48_20, a48_21, a48_25, trivial⟩
theorem a48_27 : Closes C0 J w48_27 b48_27 h48_27 := unit_shut u48_27 ⟨a48_26, trivial⟩
theorem c48 : (⟨R48, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a48_27
theorem a49_0 : Closes C0 J w49_0 b49_0 h49_0 := unit_shut u49_0 trivial
theorem a49_1 : Closes C0 J w49_1 b49_1 h49_1 := unit_shut u49_1 ⟨a49_0, trivial⟩
theorem a49_2 : Closes C0 J w49_2 b49_2 h49_2 := unit_shut u49_2 ⟨a49_1, trivial⟩
theorem c49 : (⟨R49, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a49_2
theorem a50_0 : Closes C0 J w50_0 b50_0 h50_0 := unit_shut u50_0 trivial
theorem a50_1 : Closes C0 J w50_1 b50_1 h50_1 := unit_shut u50_1 trivial
theorem a50_2 : Closes C0 J w50_2 b50_2 h50_2 := unit_shut u50_2 ⟨a50_1, trivial⟩
theorem a50_3 : Closes C0 J w50_3 b50_3 h50_3 := unit_shut u50_3 trivial
theorem a50_4 : Closes C0 J w50_4 b50_4 h50_4 := unit_shut u50_4 ⟨a50_3, trivial⟩
theorem a50_5 : Closes C0 J w50_5 b50_5 h50_5 := unit_shut u50_5 ⟨a50_2, a50_4, trivial⟩
theorem a50_6 : Closes C0 J w50_6 b50_6 h50_6 := unit_shut u50_6 ⟨a50_5, trivial⟩
theorem a50_7 : Closes C0 J w50_7 b50_7 h50_7 := unit_shut u50_7 trivial
theorem a50_8 : Closes C0 J w50_8 b50_8 h50_8 := unit_shut u50_8 trivial
theorem a50_9 : Closes C0 J w50_9 b50_9 h50_9 := unit_shut u50_9 ⟨a50_7, a50_8, trivial⟩
theorem a50_10 : Closes C0 J w50_10 b50_10 h50_10 := unit_shut u50_10 ⟨a50_9, trivial⟩
theorem a50_11 : Closes C0 J w50_11 b50_11 h50_11 := unit_shut u50_11 trivial
theorem a50_12 : Closes C0 J w50_12 b50_12 h50_12 := unit_shut u50_12 ⟨a50_11, trivial⟩
theorem a50_13 : Closes C0 J w50_13 b50_13 h50_13 := unit_shut u50_13 trivial
theorem a50_14 : Closes C0 J w50_14 b50_14 h50_14 := unit_shut u50_14 ⟨a50_10, a50_12, a50_13, trivial⟩
theorem a50_15 : Closes C0 J w50_15 b50_15 h50_15 := unit_shut u50_15 trivial
theorem a50_16 : Closes C0 J w50_16 b50_16 h50_16 := unit_shut u50_16 ⟨a50_15, trivial⟩
theorem a50_17 : Closes C0 J w50_17 b50_17 h50_17 := unit_shut u50_17 trivial
theorem a50_18 : Closes C0 J w50_18 b50_18 h50_18 := unit_shut u50_18 ⟨a50_17, trivial⟩
theorem a50_19 : Closes C0 J w50_19 b50_19 h50_19 := unit_shut u50_19 trivial
theorem a50_20 : Closes C0 J w50_20 b50_20 h50_20 := unit_shut u50_20 ⟨a50_19, trivial⟩
theorem a50_21 : Closes C0 J w50_21 b50_21 h50_21 := unit_shut u50_21 ⟨a50_18, a50_20, trivial⟩
theorem a50_22 : Closes C0 J w50_22 b50_22 h50_22 := unit_shut u50_22 ⟨a50_0, a50_6, a50_14, a50_16, a50_21, trivial⟩
theorem a50_23 : Closes C0 J w50_23 b50_23 h50_23 := unit_shut u50_23 ⟨a50_22, trivial⟩
theorem c50 : (⟨R50, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a50_23
theorem a51_0 : Closes C0 J w51_0 b51_0 h51_0 := unit_shut u51_0 trivial
theorem a51_1 : Closes C0 J w51_1 b51_1 h51_1 := unit_shut u51_1 ⟨a51_0, trivial⟩
theorem c51 : (⟨R51, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a51_1
theorem a52_0 : Closes C0 J w52_0 b52_0 h52_0 := unit_shut u52_0 trivial
theorem a52_1 : Closes C0 J w52_1 b52_1 h52_1 := unit_shut u52_1 trivial
theorem a52_2 : Closes C0 J w52_2 b52_2 h52_2 := unit_shut u52_2 ⟨a52_1, trivial⟩
theorem a52_3 : Closes C0 J w52_3 b52_3 h52_3 := unit_shut u52_3 ⟨a52_2, trivial⟩
theorem a52_4 : Closes C0 J w52_4 b52_4 h52_4 := unit_shut u52_4 trivial
theorem a52_5 : Closes C0 J w52_5 b52_5 h52_5 := unit_shut u52_5 ⟨a52_4, trivial⟩
theorem a52_6 : Closes C0 J w52_6 b52_6 h52_6 := unit_shut u52_6 ⟨a52_3, a52_5, trivial⟩
theorem a52_7 : Closes C0 J w52_7 b52_7 h52_7 := unit_shut u52_7 trivial
theorem a52_8 : Closes C0 J w52_8 b52_8 h52_8 := unit_shut u52_8 ⟨a52_7, trivial⟩
theorem a52_9 : Closes C0 J w52_9 b52_9 h52_9 := unit_shut u52_9 trivial
theorem a52_10 : Closes C0 J w52_10 b52_10 h52_10 := unit_shut u52_10 trivial
theorem a52_11 : Closes C0 J w52_11 b52_11 h52_11 := unit_shut u52_11 ⟨a52_8, a52_9, a52_10, trivial⟩
theorem a52_12 : Closes C0 J w52_12 b52_12 h52_12 := unit_shut u52_12 ⟨a52_0, a52_6, a52_11, trivial⟩
theorem a52_13 : Closes C0 J w52_13 b52_13 h52_13 := unit_shut u52_13 trivial
theorem a52_14 : Closes C0 J w52_14 b52_14 h52_14 := unit_shut u52_14 ⟨a52_13, trivial⟩
theorem a52_15 : Closes C0 J w52_15 b52_15 h52_15 := unit_shut u52_15 ⟨a52_12, a52_14, trivial⟩
theorem c52 : (⟨R52, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a52_15
theorem a53_0 : Closes C0 J w53_0 b53_0 h53_0 := unit_shut u53_0 trivial
theorem a53_1 : Closes C0 J w53_1 b53_1 h53_1 := unit_shut u53_1 ⟨a53_0, trivial⟩
theorem a53_2 : Closes C0 J w53_2 b53_2 h53_2 := unit_shut u53_2 ⟨a53_1, trivial⟩
theorem a53_3 : Closes C0 J w53_3 b53_3 h53_3 := unit_shut u53_3 trivial
theorem a53_4 : Closes C0 J w53_4 b53_4 h53_4 := unit_shut u53_4 ⟨a53_2, a53_3, trivial⟩
theorem a53_5 : Closes C0 J w53_5 b53_5 h53_5 := unit_shut u53_5 ⟨a53_4, trivial⟩
theorem c53 : (⟨R53, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a53_5
theorem a54_0 : Closes C0 J w54_0 b54_0 h54_0 := unit_shut u54_0 trivial
theorem c54 : (⟨R54, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a54_0
theorem a55_0 : Closes C0 J w55_0 b55_0 h55_0 := unit_shut u55_0 trivial
theorem c55 : (⟨R55, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a55_0
theorem a56_0 : Closes C0 J w56_0 b56_0 h56_0 := unit_shut u56_0 trivial
theorem c56 : (⟨R56, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a56_0
theorem a57_0 : Closes C0 J w57_0 b57_0 h57_0 := unit_shut u57_0 trivial
theorem a57_1 : Closes C0 J w57_1 b57_1 h57_1 := unit_shut u57_1 ⟨a57_0, trivial⟩
theorem a57_2 : Closes C0 J w57_2 b57_2 h57_2 := unit_shut u57_2 ⟨a57_1, trivial⟩
theorem c57 : (⟨R57, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a57_2
theorem a58_0 : Closes C0 J w58_0 b58_0 h58_0 := unit_shut u58_0 trivial
theorem c58 : (⟨R58, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a58_0
theorem a59_0 : Closes C0 J w59_0 b59_0 h59_0 := unit_shut u59_0 trivial
theorem c59 : (⟨R59, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a59_0
theorem a60_0 : Closes C0 J w60_0 b60_0 h60_0 := unit_shut u60_0 trivial
theorem a60_1 : Closes C0 J w60_1 b60_1 h60_1 := unit_shut u60_1 ⟨a60_0, trivial⟩
theorem c60 : (⟨R60, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a60_1
theorem a61_0 : Closes C0 J w61_0 b61_0 h61_0 := unit_shut u61_0 trivial
theorem c61 : (⟨R61, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a61_0
theorem a62_0 : Closes C0 J w62_0 b62_0 h62_0 := unit_shut u62_0 trivial
theorem a62_1 : Closes C0 J w62_1 b62_1 h62_1 := unit_shut u62_1 ⟨a62_0, trivial⟩
theorem c62 : (⟨R62, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a62_1
theorem a63_0 : Closes C0 J w63_0 b63_0 h63_0 := unit_shut u63_0 trivial
theorem c63 : (⟨R63, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a63_0
theorem a64_0 : Closes C0 J w64_0 b64_0 h64_0 := unit_shut u64_0 trivial
theorem c64 : (⟨R64, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a64_0
theorem a65_0 : Closes C0 J w65_0 b65_0 h65_0 := unit_shut u65_0 trivial
theorem c65 : (⟨R65, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a65_0
theorem a66_0 : Closes C0 J w66_0 b66_0 h66_0 := unit_shut u66_0 trivial
theorem c66 : (⟨R66, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a66_0
theorem a67_0 : Closes C0 J w67_0 b67_0 h67_0 := unit_shut u67_0 trivial
theorem a67_1 : Closes C0 J w67_1 b67_1 h67_1 := unit_shut u67_1 trivial
theorem a67_2 : Closes C0 J w67_2 b67_2 h67_2 := unit_shut u67_2 ⟨a67_1, trivial⟩
theorem a67_3 : Closes C0 J w67_3 b67_3 h67_3 := unit_shut u67_3 ⟨a67_2, trivial⟩
theorem a67_4 : Closes C0 J w67_4 b67_4 h67_4 := unit_shut u67_4 trivial
theorem a67_5 : Closes C0 J w67_5 b67_5 h67_5 := unit_shut u67_5 ⟨a67_0, a67_3, a67_4, trivial⟩
theorem a67_6 : Closes C0 J w67_6 b67_6 h67_6 := unit_shut u67_6 ⟨a67_5, trivial⟩
theorem c67 : (⟨R67, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a67_6
theorem a68_0 : Closes C0 J w68_0 b68_0 h68_0 := unit_shut u68_0 trivial
theorem a68_1 : Closes C0 J w68_1 b68_1 h68_1 := unit_shut u68_1 ⟨a68_0, trivial⟩
theorem c68 : (⟨R68, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a68_1
theorem a69_0 : Closes C0 J w69_0 b69_0 h69_0 := unit_shut u69_0 trivial
theorem a69_1 : Closes C0 J w69_1 b69_1 h69_1 := unit_shut u69_1 ⟨a69_0, trivial⟩
theorem c69 : (⟨R69, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a69_1
theorem a70_0 : Closes C0 J w70_0 b70_0 h70_0 := unit_shut u70_0 trivial
theorem a70_1 : Closes C0 J w70_1 b70_1 h70_1 := unit_shut u70_1 ⟨a70_0, trivial⟩
theorem c70 : (⟨R70, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a70_1
theorem a71_0 : Closes C0 J w71_0 b71_0 h71_0 := unit_shut u71_0 trivial
theorem a71_1 : Closes C0 J w71_1 b71_1 h71_1 := unit_shut u71_1 trivial
theorem a71_2 : Closes C0 J w71_2 b71_2 h71_2 := unit_shut u71_2 ⟨a71_1, trivial⟩
theorem a71_3 : Closes C0 J w71_3 b71_3 h71_3 := unit_shut u71_3 ⟨a71_0, a71_2, trivial⟩
theorem a71_4 : Closes C0 J w71_4 b71_4 h71_4 := unit_shut u71_4 trivial
theorem a71_5 : Closes C0 J w71_5 b71_5 h71_5 := unit_shut u71_5 ⟨a71_4, trivial⟩
theorem a71_6 : Closes C0 J w71_6 b71_6 h71_6 := unit_shut u71_6 trivial
theorem a71_7 : Closes C0 J w71_7 b71_7 h71_7 := unit_shut u71_7 trivial
theorem a71_8 : Closes C0 J w71_8 b71_8 h71_8 := unit_shut u71_8 ⟨a71_5, a71_6, a71_7, trivial⟩
theorem a71_9 : Closes C0 J w71_9 b71_9 h71_9 := unit_shut u71_9 ⟨a71_8, trivial⟩
theorem a71_10 : Closes C0 J w71_10 b71_10 h71_10 := unit_shut u71_10 trivial
theorem a71_11 : Closes C0 J w71_11 b71_11 h71_11 := unit_shut u71_11 ⟨a71_3, a71_9, a71_10, trivial⟩
theorem a71_12 : Closes C0 J w71_12 b71_12 h71_12 := unit_shut u71_12 ⟨a71_11, trivial⟩
theorem c71 : (⟨R71, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a71_12
theorem a72_0 : Closes C0 J w72_0 b72_0 h72_0 := unit_shut u72_0 trivial
theorem a72_1 : Closes C0 J w72_1 b72_1 h72_1 := unit_shut u72_1 ⟨a72_0, trivial⟩
theorem a72_2 : Closes C0 J w72_2 b72_2 h72_2 := unit_shut u72_2 ⟨a72_1, trivial⟩
theorem c72 : (⟨R72, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a72_2
theorem a73_0 : Closes C0 J w73_0 b73_0 h73_0 := unit_shut u73_0 trivial
theorem c73 : (⟨R73, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a73_0
theorem a74_0 : Closes C0 J w74_0 b74_0 h74_0 := unit_shut u74_0 trivial
theorem c74 : (⟨R74, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a74_0
theorem a75_0 : Closes C0 J w75_0 b75_0 h75_0 := unit_shut u75_0 trivial
theorem a75_1 : Closes C0 J w75_1 b75_1 h75_1 := unit_shut u75_1 ⟨a75_0, trivial⟩
theorem c75 : (⟨R75, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a75_1
theorem a76_0 : Closes C0 J w76_0 b76_0 h76_0 := unit_shut u76_0 trivial
theorem c76 : (⟨R76, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a76_0
theorem a77_0 : Closes C0 J w77_0 b77_0 h77_0 := unit_shut u77_0 trivial
theorem a77_1 : Closes C0 J w77_1 b77_1 h77_1 := unit_shut u77_1 ⟨a77_0, trivial⟩
theorem c77 : (⟨R77, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a77_1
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
theorem a83_1 : Closes C0 J w83_1 b83_1 h83_1 := unit_shut u83_1 trivial
theorem a83_2 : Closes C0 J w83_2 b83_2 h83_2 := unit_shut u83_2 ⟨a83_1, trivial⟩
theorem a83_3 : Closes C0 J w83_3 b83_3 h83_3 := unit_shut u83_3 ⟨a83_0, a83_2, trivial⟩
theorem a83_4 : Closes C0 J w83_4 b83_4 h83_4 := unit_shut u83_4 ⟨a83_3, trivial⟩
theorem a83_5 : Closes C0 J w83_5 b83_5 h83_5 := unit_shut u83_5 ⟨a83_4, trivial⟩
theorem c83 : (⟨R83, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a83_5
theorem a84_0 : Closes C0 J w84_0 b84_0 h84_0 := unit_shut u84_0 trivial
theorem a84_1 : Closes C0 J w84_1 b84_1 h84_1 := unit_shut u84_1 ⟨a84_0, trivial⟩
theorem c84 : (⟨R84, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a84_1
theorem a85_0 : Closes C0 J w85_0 b85_0 h85_0 := unit_shut u85_0 trivial
theorem a85_1 : Closes C0 J w85_1 b85_1 h85_1 := unit_shut u85_1 ⟨a85_0, trivial⟩
theorem a85_2 : Closes C0 J w85_2 b85_2 h85_2 := unit_shut u85_2 ⟨a85_1, trivial⟩
theorem a85_3 : Closes C0 J w85_3 b85_3 h85_3 := unit_shut u85_3 trivial
theorem a85_4 : Closes C0 J w85_4 b85_4 h85_4 := unit_shut u85_4 ⟨a85_3, trivial⟩
theorem a85_5 : Closes C0 J w85_5 b85_5 h85_5 := unit_shut u85_5 trivial
theorem a85_6 : Closes C0 J w85_6 b85_6 h85_6 := unit_shut u85_6 ⟨a85_5, trivial⟩
theorem a85_7 : Closes C0 J w85_7 b85_7 h85_7 := unit_shut u85_7 ⟨a85_4, a85_6, trivial⟩
theorem a85_8 : Closes C0 J w85_8 b85_8 h85_8 := unit_shut u85_8 trivial
theorem a85_9 : Closes C0 J w85_9 b85_9 h85_9 := unit_shut u85_9 ⟨a85_2, a85_7, a85_8, trivial⟩
theorem a85_10 : Closes C0 J w85_10 b85_10 h85_10 := unit_shut u85_10 ⟨a85_9, trivial⟩
theorem c85 : (⟨R85, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a85_10
theorem a86_0 : Closes C0 J w86_0 b86_0 h86_0 := unit_shut u86_0 trivial
theorem c86 : (⟨R86, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a86_0
theorem a87_0 : Closes C0 J w87_0 b87_0 h87_0 := unit_shut u87_0 trivial
theorem a87_1 : Closes C0 J w87_1 b87_1 h87_1 := unit_shut u87_1 ⟨a87_0, trivial⟩
theorem c87 : (⟨R87, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a87_1
theorem a88_0 : Closes C0 J w88_0 b88_0 h88_0 := unit_shut u88_0 trivial
theorem a88_1 : Closes C0 J w88_1 b88_1 h88_1 := unit_shut u88_1 ⟨a88_0, trivial⟩
theorem c88 : (⟨R88, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a88_1
theorem a89_0 : Closes C0 J w89_0 b89_0 h89_0 := unit_shut u89_0 trivial
theorem a89_1 : Closes C0 J w89_1 b89_1 h89_1 := unit_shut u89_1 trivial
theorem a89_2 : Closes C0 J w89_2 b89_2 h89_2 := unit_shut u89_2 ⟨a89_1, trivial⟩
theorem a89_3 : Closes C0 J w89_3 b89_3 h89_3 := unit_shut u89_3 ⟨a89_0, a89_2, trivial⟩
theorem a89_4 : Closes C0 J w89_4 b89_4 h89_4 := unit_shut u89_4 trivial
theorem a89_5 : Closes C0 J w89_5 b89_5 h89_5 := unit_shut u89_5 trivial
theorem a89_6 : Closes C0 J w89_6 b89_6 h89_6 := unit_shut u89_6 trivial
theorem a89_7 : Closes C0 J w89_7 b89_7 h89_7 := unit_shut u89_7 ⟨a89_4, a89_5, a89_6, trivial⟩
theorem a89_8 : Closes C0 J w89_8 b89_8 h89_8 := unit_shut u89_8 trivial
theorem a89_9 : Closes C0 J w89_9 b89_9 h89_9 := unit_shut u89_9 ⟨a89_3, a89_7, a89_8, trivial⟩
theorem a89_10 : Closes C0 J w89_10 b89_10 h89_10 := unit_shut u89_10 trivial
theorem a89_11 : Closes C0 J w89_11 b89_11 h89_11 := unit_shut u89_11 ⟨a89_9, a89_10, trivial⟩
theorem c89 : (⟨R89, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a89_11
theorem a90_0 : Closes C0 J w90_0 b90_0 h90_0 := unit_shut u90_0 trivial
theorem a90_1 : Closes C0 J w90_1 b90_1 h90_1 := unit_shut u90_1 ⟨a90_0, trivial⟩
theorem a90_2 : Closes C0 J w90_2 b90_2 h90_2 := unit_shut u90_2 ⟨a90_1, trivial⟩
theorem c90 : (⟨R90, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a90_2
theorem a91_0 : Closes C0 J w91_0 b91_0 h91_0 := unit_shut u91_0 trivial
theorem c91 : (⟨R91, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a91_0
theorem a92_0 : Closes C0 J w92_0 b92_0 h92_0 := unit_shut u92_0 trivial
theorem a92_1 : Closes C0 J w92_1 b92_1 h92_1 := unit_shut u92_1 trivial
theorem a92_2 : Closes C0 J w92_2 b92_2 h92_2 := unit_shut u92_2 ⟨a92_0, a92_1, trivial⟩
theorem c92 : (⟨R92, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a92_2
theorem a93_0 : Closes C0 J w93_0 b93_0 h93_0 := unit_shut u93_0 trivial
theorem c93 : (⟨R93, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a93_0
theorem a94_0 : Closes C0 J w94_0 b94_0 h94_0 := unit_shut u94_0 trivial
theorem a94_1 : Closes C0 J w94_1 b94_1 h94_1 := unit_shut u94_1 ⟨a94_0, trivial⟩
theorem c94 : (⟨R94, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a94_1
theorem a95_0 : Closes C0 J w95_0 b95_0 h95_0 := unit_shut u95_0 trivial
theorem c95 : (⟨R95, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a95_0
theorem a96_0 : Closes C0 J w96_0 b96_0 h96_0 := unit_shut u96_0 trivial
theorem a96_1 : Closes C0 J w96_1 b96_1 h96_1 := unit_shut u96_1 ⟨a96_0, trivial⟩
theorem c96 : (⟨R96, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a96_1
theorem a97_0 : Closes C0 J w97_0 b97_0 h97_0 := unit_shut u97_0 trivial
theorem a97_1 : Closes C0 J w97_1 b97_1 h97_1 := unit_shut u97_1 ⟨a97_0, trivial⟩
theorem a97_2 : Closes C0 J w97_2 b97_2 h97_2 := unit_shut u97_2 ⟨a97_1, trivial⟩
theorem a97_3 : Closes C0 J w97_3 b97_3 h97_3 := unit_shut u97_3 trivial
theorem a97_4 : Closes C0 J w97_4 b97_4 h97_4 := unit_shut u97_4 trivial
theorem a97_5 : Closes C0 J w97_5 b97_5 h97_5 := unit_shut u97_5 ⟨a97_4, trivial⟩
theorem a97_6 : Closes C0 J w97_6 b97_6 h97_6 := unit_shut u97_6 ⟨a97_3, a97_5, trivial⟩
theorem a97_7 : Closes C0 J w97_7 b97_7 h97_7 := unit_shut u97_7 trivial
theorem a97_8 : Closes C0 J w97_8 b97_8 h97_8 := unit_shut u97_8 ⟨a97_2, a97_6, a97_7, trivial⟩
theorem a97_9 : Closes C0 J w97_9 b97_9 h97_9 := unit_shut u97_9 ⟨a97_8, trivial⟩
theorem c97 : (⟨R97, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a97_9
theorem a98_0 : Closes C0 J w98_0 b98_0 h98_0 := unit_shut u98_0 trivial
theorem a98_1 : Closes C0 J w98_1 b98_1 h98_1 := unit_shut u98_1 ⟨a98_0, trivial⟩
theorem a98_2 : Closes C0 J w98_2 b98_2 h98_2 := unit_shut u98_2 ⟨a98_1, trivial⟩
theorem c98 : (⟨R98, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a98_2
theorem a99_0 : Closes C0 J w99_0 b99_0 h99_0 := unit_shut u99_0 trivial
theorem a99_1 : Closes C0 J w99_1 b99_1 h99_1 := unit_shut u99_1 trivial
theorem a99_2 : Closes C0 J w99_2 b99_2 h99_2 := unit_shut u99_2 ⟨a99_1, trivial⟩
theorem a99_3 : Closes C0 J w99_3 b99_3 h99_3 := unit_shut u99_3 trivial
theorem a99_4 : Closes C0 J w99_4 b99_4 h99_4 := unit_shut u99_4 trivial
theorem a99_5 : Closes C0 J w99_5 b99_5 h99_5 := unit_shut u99_5 ⟨a99_2, a99_3, a99_4, trivial⟩
theorem a99_6 : Closes C0 J w99_6 b99_6 h99_6 := unit_shut u99_6 ⟨a99_5, trivial⟩
theorem a99_7 : Closes C0 J w99_7 b99_7 h99_7 := unit_shut u99_7 trivial
theorem a99_8 : Closes C0 J w99_8 b99_8 h99_8 := unit_shut u99_8 ⟨a99_7, trivial⟩
theorem a99_9 : Closes C0 J w99_9 b99_9 h99_9 := unit_shut u99_9 ⟨a99_8, trivial⟩
theorem a99_10 : Closes C0 J w99_10 b99_10 h99_10 := unit_shut u99_10 ⟨a99_9, trivial⟩
theorem a99_11 : Closes C0 J w99_11 b99_11 h99_11 := unit_shut u99_11 trivial
theorem a99_12 : Closes C0 J w99_12 b99_12 h99_12 := unit_shut u99_12 ⟨a99_10, a99_11, trivial⟩
theorem a99_13 : Closes C0 J w99_13 b99_13 h99_13 := unit_shut u99_13 ⟨a99_0, a99_6, a99_12, trivial⟩
theorem a99_14 : Closes C0 J w99_14 b99_14 h99_14 := unit_shut u99_14 ⟨a99_13, trivial⟩
theorem c99 : (⟨R99, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a99_14
theorem a100_0 : Closes C0 J w100_0 b100_0 h100_0 := unit_shut u100_0 trivial
theorem c100 : (⟨R100, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a100_0
theorem a101_0 : Closes C0 J w101_0 b101_0 h101_0 := unit_shut u101_0 trivial
theorem a101_1 : Closes C0 J w101_1 b101_1 h101_1 := unit_shut u101_1 ⟨a101_0, trivial⟩
theorem c101 : (⟨R101, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a101_1
theorem a102_0 : Closes C0 J w102_0 b102_0 h102_0 := unit_shut u102_0 trivial
theorem a102_1 : Closes C0 J w102_1 b102_1 h102_1 := unit_shut u102_1 ⟨a102_0, trivial⟩
theorem c102 : (⟨R102, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a102_1
theorem a103_0 : Closes C0 J w103_0 b103_0 h103_0 := unit_shut u103_0 trivial
theorem a103_1 : Closes C0 J w103_1 b103_1 h103_1 := unit_shut u103_1 trivial
theorem a103_2 : Closes C0 J w103_2 b103_2 h103_2 := unit_shut u103_2 trivial
theorem a103_3 : Closes C0 J w103_3 b103_3 h103_3 := unit_shut u103_3 trivial
theorem a103_4 : Closes C0 J w103_4 b103_4 h103_4 := unit_shut u103_4 ⟨a103_1, a103_2, a103_3, trivial⟩
theorem a103_5 : Closes C0 J w103_5 b103_5 h103_5 := unit_shut u103_5 trivial
theorem a103_6 : Closes C0 J w103_6 b103_6 h103_6 := unit_shut u103_6 trivial
theorem a103_7 : Closes C0 J w103_7 b103_7 h103_7 := unit_shut u103_7 ⟨a103_6, trivial⟩
theorem a103_8 : Closes C0 J w103_8 b103_8 h103_8 := unit_shut u103_8 ⟨a103_7, trivial⟩
theorem a103_9 : Closes C0 J w103_9 b103_9 h103_9 := unit_shut u103_9 ⟨a103_8, trivial⟩
theorem a103_10 : Closes C0 J w103_10 b103_10 h103_10 := unit_shut u103_10 trivial
theorem a103_11 : Closes C0 J w103_11 b103_11 h103_11 := unit_shut u103_11 ⟨a103_9, a103_10, trivial⟩
theorem a103_12 : Closes C0 J w103_12 b103_12 h103_12 := unit_shut u103_12 ⟨a103_0, a103_4, a103_5, a103_11, trivial⟩
theorem a103_13 : Closes C0 J w103_13 b103_13 h103_13 := unit_shut u103_13 ⟨a103_12, trivial⟩
theorem c103 : (⟨R103, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a103_13
theorem a104_0 : Closes C0 J w104_0 b104_0 h104_0 := unit_shut u104_0 trivial
theorem a104_1 : Closes C0 J w104_1 b104_1 h104_1 := unit_shut u104_1 ⟨a104_0, trivial⟩
theorem c104 : (⟨R104, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a104_1
theorem a105_0 : Closes C0 J w105_0 b105_0 h105_0 := unit_shut u105_0 trivial
theorem a105_1 : Closes C0 J w105_1 b105_1 h105_1 := unit_shut u105_1 trivial
theorem a105_2 : Closes C0 J w105_2 b105_2 h105_2 := unit_shut u105_2 ⟨a105_1, trivial⟩
theorem a105_3 : Closes C0 J w105_3 b105_3 h105_3 := unit_shut u105_3 ⟨a105_2, trivial⟩
theorem a105_4 : Closes C0 J w105_4 b105_4 h105_4 := unit_shut u105_4 ⟨a105_3, trivial⟩
theorem a105_5 : Closes C0 J w105_5 b105_5 h105_5 := unit_shut u105_5 trivial
theorem a105_6 : Closes C0 J w105_6 b105_6 h105_6 := unit_shut u105_6 ⟨a105_4, a105_5, trivial⟩
theorem a105_7 : Closes C0 J w105_7 b105_7 h105_7 := unit_shut u105_7 trivial
theorem a105_8 : Closes C0 J w105_8 b105_8 h105_8 := unit_shut u105_8 ⟨a105_7, trivial⟩
theorem a105_9 : Closes C0 J w105_9 b105_9 h105_9 := unit_shut u105_9 trivial
theorem a105_10 : Closes C0 J w105_10 b105_10 h105_10 := unit_shut u105_10 ⟨a105_8, a105_9, trivial⟩
theorem a105_11 : Closes C0 J w105_11 b105_11 h105_11 := unit_shut u105_11 ⟨a105_0, a105_6, a105_10, trivial⟩
theorem c105 : (⟨R105, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a105_11
theorem a106_0 : Closes C0 J w106_0 b106_0 h106_0 := unit_shut u106_0 trivial
theorem c106 : (⟨R106, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a106_0
theorem a107_0 : Closes C0 J w107_0 b107_0 h107_0 := unit_shut u107_0 trivial
theorem c107 : (⟨R107, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a107_0
theorem a108_0 : Closes C0 J w108_0 b108_0 h108_0 := unit_shut u108_0 trivial
theorem a108_1 : Closes C0 J w108_1 b108_1 h108_1 := unit_shut u108_1 ⟨a108_0, trivial⟩
theorem c108 : (⟨R108, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a108_1
theorem a109_0 : Closes C0 J w109_0 b109_0 h109_0 := unit_shut u109_0 trivial
theorem c109 : (⟨R109, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a109_0
theorem a110_0 : Closes C0 J w110_0 b110_0 h110_0 := unit_shut u110_0 trivial
theorem c110 : (⟨R110, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a110_0
theorem a111_0 : Closes C0 J w111_0 b111_0 h111_0 := unit_shut u111_0 trivial
theorem c111 : (⟨R111, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a111_0
theorem a112_0 : Closes C0 J w112_0 b112_0 h112_0 := unit_shut u112_0 trivial
theorem a112_1 : Closes C0 J w112_1 b112_1 h112_1 := unit_shut u112_1 ⟨a112_0, trivial⟩
theorem a112_2 : Closes C0 J w112_2 b112_2 h112_2 := unit_shut u112_2 ⟨a112_1, trivial⟩
theorem c112 : (⟨R112, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a112_2
theorem a113_0 : Closes C0 J w113_0 b113_0 h113_0 := unit_shut u113_0 trivial
theorem c113 : (⟨R113, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a113_0
theorem a114_0 : Closes C0 J w114_0 b114_0 h114_0 := unit_shut u114_0 trivial
theorem a114_1 : Closes C0 J w114_1 b114_1 h114_1 := unit_shut u114_1 trivial
theorem a114_2 : Closes C0 J w114_2 b114_2 h114_2 := unit_shut u114_2 ⟨a114_0, a114_1, trivial⟩
theorem a114_3 : Closes C0 J w114_3 b114_3 h114_3 := unit_shut u114_3 ⟨a114_2, trivial⟩
theorem c114 : (⟨R114, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a114_3
theorem a115_0 : Closes C0 J w115_0 b115_0 h115_0 := unit_shut u115_0 trivial
theorem c115 : (⟨R115, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a115_0
theorem a116_0 : Closes C0 J w116_0 b116_0 h116_0 := unit_shut u116_0 trivial
theorem a116_1 : Closes C0 J w116_1 b116_1 h116_1 := unit_shut u116_1 ⟨a116_0, trivial⟩
theorem c116 : (⟨R116, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a116_1
theorem a117_0 : Closes C0 J w117_0 b117_0 h117_0 := unit_shut u117_0 trivial
theorem c117 : (⟨R117, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a117_0
theorem a118_0 : Closes C0 J w118_0 b118_0 h118_0 := unit_shut u118_0 trivial
theorem a118_1 : Closes C0 J w118_1 b118_1 h118_1 := unit_shut u118_1 ⟨a118_0, trivial⟩
theorem c118 : (⟨R118, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a118_1
theorem a119_0 : Closes C0 J w119_0 b119_0 h119_0 := unit_shut u119_0 trivial
theorem a119_1 : Closes C0 J w119_1 b119_1 h119_1 := unit_shut u119_1 ⟨a119_0, trivial⟩
theorem c119 : (⟨R119, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a119_1
theorem a120_0 : Closes C0 J w120_0 b120_0 h120_0 := unit_shut u120_0 trivial
theorem c120 : (⟨R120, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a120_0
theorem a121_0 : Closes C0 J w121_0 b121_0 h121_0 := unit_shut u121_0 trivial
theorem a121_1 : Closes C0 J w121_1 b121_1 h121_1 := unit_shut u121_1 ⟨a121_0, trivial⟩
theorem c121 : (⟨R121, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a121_1
theorem a122_0 : Closes C0 J w122_0 b122_0 h122_0 := unit_shut u122_0 trivial
theorem a122_1 : Closes C0 J w122_1 b122_1 h122_1 := unit_shut u122_1 ⟨a122_0, trivial⟩
theorem a122_2 : Closes C0 J w122_2 b122_2 h122_2 := unit_shut u122_2 ⟨a122_1, trivial⟩
theorem c122 : (⟨R122, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a122_2
theorem a123_0 : Closes C0 J w123_0 b123_0 h123_0 := unit_shut u123_0 trivial
theorem c123 : (⟨R123, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a123_0
theorem a124_0 : Closes C0 J w124_0 b124_0 h124_0 := unit_shut u124_0 trivial
theorem a124_1 : Closes C0 J w124_1 b124_1 h124_1 := unit_shut u124_1 trivial
theorem a124_2 : Closes C0 J w124_2 b124_2 h124_2 := unit_shut u124_2 ⟨a124_0, a124_1, trivial⟩
theorem c124 : (⟨R124, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a124_2
theorem a125_0 : Closes C0 J w125_0 b125_0 h125_0 := unit_shut u125_0 trivial
theorem a125_1 : Closes C0 J w125_1 b125_1 h125_1 := unit_shut u125_1 ⟨a125_0, trivial⟩
theorem c125 : (⟨R125, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a125_1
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
theorem a132_1 : Closes C0 J w132_1 b132_1 h132_1 := unit_shut u132_1 ⟨a132_0, trivial⟩
theorem c132 : (⟨R132, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a132_1
theorem a133_0 : Closes C0 J w133_0 b133_0 h133_0 := unit_shut u133_0 trivial
theorem a133_1 : Closes C0 J w133_1 b133_1 h133_1 := unit_shut u133_1 ⟨a133_0, trivial⟩
theorem c133 : (⟨R133, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a133_1
theorem a134_0 : Closes C0 J w134_0 b134_0 h134_0 := unit_shut u134_0 trivial
theorem c134 : (⟨R134, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a134_0
theorem a135_0 : Closes C0 J w135_0 b135_0 h135_0 := unit_shut u135_0 trivial
theorem c135 : (⟨R135, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a135_0
theorem a136_0 : Closes C0 J w136_0 b136_0 h136_0 := unit_shut u136_0 trivial
theorem c136 : (⟨R136, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a136_0
theorem a137_0 : Closes C0 J w137_0 b137_0 h137_0 := unit_shut u137_0 trivial
theorem a137_1 : Closes C0 J w137_1 b137_1 h137_1 := unit_shut u137_1 ⟨a137_0, trivial⟩
theorem c137 : (⟨R137, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a137_1
theorem a138_0 : Closes C0 J w138_0 b138_0 h138_0 := unit_shut u138_0 trivial
theorem c138 : (⟨R138, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a138_0
theorem a139_0 : Closes C0 J w139_0 b139_0 h139_0 := unit_shut u139_0 trivial
theorem c139 : (⟨R139, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a139_0
theorem a140_0 : Closes C0 J w140_0 b140_0 h140_0 := unit_shut u140_0 trivial
theorem c140 : (⟨R140, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a140_0
theorem a141_0 : Closes C0 J w141_0 b141_0 h141_0 := unit_shut u141_0 trivial
theorem a141_1 : Closes C0 J w141_1 b141_1 h141_1 := unit_shut u141_1 ⟨a141_0, trivial⟩
theorem c141 : (⟨R141, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a141_1
theorem a142_0 : Closes C0 J w142_0 b142_0 h142_0 := unit_shut u142_0 trivial
theorem c142 : (⟨R142, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a142_0
theorem a143_0 : Closes C0 J w143_0 b143_0 h143_0 := unit_shut u143_0 trivial
theorem a143_1 : Closes C0 J w143_1 b143_1 h143_1 := unit_shut u143_1 ⟨a143_0, trivial⟩
theorem a143_2 : Closes C0 J w143_2 b143_2 h143_2 := unit_shut u143_2 ⟨a143_1, trivial⟩
theorem a143_3 : Closes C0 J w143_3 b143_3 h143_3 := unit_shut u143_3 trivial
theorem a143_4 : Closes C0 J w143_4 b143_4 h143_4 := unit_shut u143_4 trivial
theorem a143_5 : Closes C0 J w143_5 b143_5 h143_5 := unit_shut u143_5 ⟨a143_2, a143_3, a143_4, trivial⟩
theorem a143_6 : Closes C0 J w143_6 b143_6 h143_6 := unit_shut u143_6 ⟨a143_5, trivial⟩
theorem c143 : (⟨R143, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a143_6
theorem a144_0 : Closes C0 J w144_0 b144_0 h144_0 := unit_shut u144_0 trivial
theorem a144_1 : Closes C0 J w144_1 b144_1 h144_1 := unit_shut u144_1 trivial
theorem a144_2 : Closes C0 J w144_2 b144_2 h144_2 := unit_shut u144_2 trivial
theorem a144_3 : Closes C0 J w144_3 b144_3 h144_3 := unit_shut u144_3 trivial
theorem a144_4 : Closes C0 J w144_4 b144_4 h144_4 := unit_shut u144_4 ⟨a144_1, a144_2, a144_3, trivial⟩
theorem a144_5 : Closes C0 J w144_5 b144_5 h144_5 := unit_shut u144_5 trivial
theorem a144_6 : Closes C0 J w144_6 b144_6 h144_6 := unit_shut u144_6 ⟨a144_0, a144_4, a144_5, trivial⟩
theorem a144_7 : Closes C0 J w144_7 b144_7 h144_7 := unit_shut u144_7 ⟨a144_6, trivial⟩
theorem a144_8 : Closes C0 J w144_8 b144_8 h144_8 := unit_shut u144_8 ⟨a144_7, trivial⟩
theorem c144 : (⟨R144, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a144_8
theorem a145_0 : Closes C0 J w145_0 b145_0 h145_0 := unit_shut u145_0 trivial
theorem a145_1 : Closes C0 J w145_1 b145_1 h145_1 := unit_shut u145_1 ⟨a145_0, trivial⟩
theorem c145 : (⟨R145, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a145_1
theorem a146_0 : Closes C0 J w146_0 b146_0 h146_0 := unit_shut u146_0 trivial
theorem a146_1 : Closes C0 J w146_1 b146_1 h146_1 := unit_shut u146_1 trivial
theorem a146_2 : Closes C0 J w146_2 b146_2 h146_2 := unit_shut u146_2 ⟨a146_1, trivial⟩
theorem a146_3 : Closes C0 J w146_3 b146_3 h146_3 := unit_shut u146_3 trivial
theorem a146_4 : Closes C0 J w146_4 b146_4 h146_4 := unit_shut u146_4 trivial
theorem a146_5 : Closes C0 J w146_5 b146_5 h146_5 := unit_shut u146_5 ⟨a146_4, trivial⟩
theorem a146_6 : Closes C0 J w146_6 b146_6 h146_6 := unit_shut u146_6 ⟨a146_0, a146_2, a146_3, a146_5, trivial⟩
theorem a146_7 : Closes C0 J w146_7 b146_7 h146_7 := unit_shut u146_7 trivial
theorem a146_8 : Closes C0 J w146_8 b146_8 h146_8 := unit_shut u146_8 ⟨a146_6, a146_7, trivial⟩
theorem a146_9 : Closes C0 J w146_9 b146_9 h146_9 := unit_shut u146_9 ⟨a146_8, trivial⟩
theorem c146 : (⟨R146, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a146_9
theorem a147_0 : Closes C0 J w147_0 b147_0 h147_0 := unit_shut u147_0 trivial
theorem c147 : (⟨R147, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a147_0
theorem a148_0 : Closes C0 J w148_0 b148_0 h148_0 := unit_shut u148_0 trivial
theorem a148_1 : Closes C0 J w148_1 b148_1 h148_1 := unit_shut u148_1 ⟨a148_0, trivial⟩
theorem c148 : (⟨R148, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a148_1
theorem a149_0 : Closes C0 J w149_0 b149_0 h149_0 := unit_shut u149_0 trivial
theorem a149_1 : Closes C0 J w149_1 b149_1 h149_1 := unit_shut u149_1 ⟨a149_0, trivial⟩
theorem c149 : (⟨R149, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a149_1
theorem a150_0 : Closes C0 J w150_0 b150_0 h150_0 := unit_shut u150_0 trivial
theorem a150_1 : Closes C0 J w150_1 b150_1 h150_1 := unit_shut u150_1 ⟨a150_0, trivial⟩
theorem c150 : (⟨R150, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a150_1
theorem a151_0 : Closes C0 J w151_0 b151_0 h151_0 := unit_shut u151_0 trivial
theorem a151_1 : Closes C0 J w151_1 b151_1 h151_1 := unit_shut u151_1 ⟨a151_0, trivial⟩
theorem c151 : (⟨R151, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a151_1
theorem a152_0 : Closes C0 J w152_0 b152_0 h152_0 := unit_shut u152_0 trivial
theorem a152_1 : Closes C0 J w152_1 b152_1 h152_1 := unit_shut u152_1 trivial
theorem a152_2 : Closes C0 J w152_2 b152_2 h152_2 := unit_shut u152_2 ⟨a152_1, trivial⟩
theorem a152_3 : Closes C0 J w152_3 b152_3 h152_3 := unit_shut u152_3 ⟨a152_0, a152_2, trivial⟩
theorem a152_4 : Closes C0 J w152_4 b152_4 h152_4 := unit_shut u152_4 ⟨a152_3, trivial⟩
theorem a152_5 : Closes C0 J w152_5 b152_5 h152_5 := unit_shut u152_5 trivial
theorem a152_6 : Closes C0 J w152_6 b152_6 h152_6 := unit_shut u152_6 ⟨a152_5, trivial⟩
theorem a152_7 : Closes C0 J w152_7 b152_7 h152_7 := unit_shut u152_7 trivial
theorem a152_8 : Closes C0 J w152_8 b152_8 h152_8 := unit_shut u152_8 ⟨a152_7, trivial⟩
theorem a152_9 : Closes C0 J w152_9 b152_9 h152_9 := unit_shut u152_9 ⟨a152_6, a152_8, trivial⟩
theorem a152_10 : Closes C0 J w152_10 b152_10 h152_10 := unit_shut u152_10 ⟨a152_4, a152_9, trivial⟩
theorem a152_11 : Closes C0 J w152_11 b152_11 h152_11 := unit_shut u152_11 trivial
theorem a152_12 : Closes C0 J w152_12 b152_12 h152_12 := unit_shut u152_12 ⟨a152_10, a152_11, trivial⟩
theorem c152 : (⟨R152, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a152_12
theorem a153_0 : Closes C0 J w153_0 b153_0 h153_0 := unit_shut u153_0 trivial
theorem a153_1 : Closes C0 J w153_1 b153_1 h153_1 := unit_shut u153_1 ⟨a153_0, trivial⟩
theorem a153_2 : Closes C0 J w153_2 b153_2 h153_2 := unit_shut u153_2 ⟨a153_1, trivial⟩
theorem c153 : (⟨R153, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a153_2
theorem a154_0 : Closes C0 J w154_0 b154_0 h154_0 := unit_shut u154_0 trivial
theorem a154_1 : Closes C0 J w154_1 b154_1 h154_1 := unit_shut u154_1 ⟨a154_0, trivial⟩
theorem a154_2 : Closes C0 J w154_2 b154_2 h154_2 := unit_shut u154_2 ⟨a154_1, trivial⟩
theorem a154_3 : Closes C0 J w154_3 b154_3 h154_3 := unit_shut u154_3 trivial
theorem a154_4 : Closes C0 J w154_4 b154_4 h154_4 := unit_shut u154_4 trivial
theorem a154_5 : Closes C0 J w154_5 b154_5 h154_5 := unit_shut u154_5 trivial
theorem a154_6 : Closes C0 J w154_6 b154_6 h154_6 := unit_shut u154_6 ⟨a154_5, trivial⟩
theorem a154_7 : Closes C0 J w154_7 b154_7 h154_7 := unit_shut u154_7 ⟨a154_6, trivial⟩
theorem a154_8 : Closes C0 J w154_8 b154_8 h154_8 := unit_shut u154_8 trivial
theorem a154_9 : Closes C0 J w154_9 b154_9 h154_9 := unit_shut u154_9 ⟨a154_2, a154_3, a154_4, a154_7, a154_8, trivial⟩
theorem a154_10 : Closes C0 J w154_10 b154_10 h154_10 := unit_shut u154_10 ⟨a154_9, trivial⟩
theorem c154 : (⟨R154, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a154_10
theorem a155_0 : Closes C0 J w155_0 b155_0 h155_0 := unit_shut u155_0 trivial
theorem c155 : (⟨R155, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a155_0
theorem a156_0 : Closes C0 J w156_0 b156_0 h156_0 := unit_shut u156_0 trivial
theorem a156_1 : Closes C0 J w156_1 b156_1 h156_1 := unit_shut u156_1 ⟨a156_0, trivial⟩
theorem c156 : (⟨R156, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a156_1
theorem a157_0 : Closes C0 J w157_0 b157_0 h157_0 := unit_shut u157_0 trivial
theorem c157 : (⟨R157, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a157_0
theorem a158_0 : Closes C0 J w158_0 b158_0 h158_0 := unit_shut u158_0 trivial
theorem c158 : (⟨R158, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a158_0
theorem a159_0 : Closes C0 J w159_0 b159_0 h159_0 := unit_shut u159_0 trivial
theorem c159 : (⟨R159, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a159_0
theorem a160_0 : Closes C0 J w160_0 b160_0 h160_0 := unit_shut u160_0 trivial
theorem a160_1 : Closes C0 J w160_1 b160_1 h160_1 := unit_shut u160_1 ⟨a160_0, trivial⟩
theorem a160_2 : Closes C0 J w160_2 b160_2 h160_2 := unit_shut u160_2 ⟨a160_1, trivial⟩
theorem c160 : (⟨R160, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a160_2
theorem a161_0 : Closes C0 J w161_0 b161_0 h161_0 := unit_shut u161_0 trivial
theorem c161 : (⟨R161, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a161_0
theorem a162_0 : Closes C0 J w162_0 b162_0 h162_0 := unit_shut u162_0 trivial
theorem c162 : (⟨R162, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a162_0
theorem a163_0 : Closes C0 J w163_0 b163_0 h163_0 := unit_shut u163_0 trivial
theorem a163_1 : Closes C0 J w163_1 b163_1 h163_1 := unit_shut u163_1 ⟨a163_0, trivial⟩
theorem c163 : (⟨R163, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a163_1
theorem a164_0 : Closes C0 J w164_0 b164_0 h164_0 := unit_shut u164_0 trivial
theorem a164_1 : Closes C0 J w164_1 b164_1 h164_1 := unit_shut u164_1 ⟨a164_0, trivial⟩
theorem c164 : (⟨R164, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a164_1
theorem a165_0 : Closes C0 J w165_0 b165_0 h165_0 := unit_shut u165_0 trivial
theorem c165 : (⟨R165, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a165_0
theorem a166_0 : Closes C0 J w166_0 b166_0 h166_0 := unit_shut u166_0 trivial
theorem a166_1 : Closes C0 J w166_1 b166_1 h166_1 := unit_shut u166_1 ⟨a166_0, trivial⟩
theorem c166 : (⟨R166, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a166_1
theorem a167_0 : Closes C0 J w167_0 b167_0 h167_0 := unit_shut u167_0 trivial
theorem a167_1 : Closes C0 J w167_1 b167_1 h167_1 := unit_shut u167_1 ⟨a167_0, trivial⟩
theorem c167 : (⟨R167, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a167_1
theorem a168_0 : Closes C0 J w168_0 b168_0 h168_0 := unit_shut u168_0 trivial
theorem a168_1 : Closes C0 J w168_1 b168_1 h168_1 := unit_shut u168_1 ⟨a168_0, trivial⟩
theorem c168 : (⟨R168, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a168_1
theorem a169_0 : Closes C0 J w169_0 b169_0 h169_0 := unit_shut u169_0 trivial
theorem a169_1 : Closes C0 J w169_1 b169_1 h169_1 := unit_shut u169_1 ⟨a169_0, trivial⟩
theorem a169_2 : Closes C0 J w169_2 b169_2 h169_2 := unit_shut u169_2 trivial
theorem a169_3 : Closes C0 J w169_3 b169_3 h169_3 := unit_shut u169_3 ⟨a169_2, trivial⟩
theorem a169_4 : Closes C0 J w169_4 b169_4 h169_4 := unit_shut u169_4 trivial
theorem a169_5 : Closes C0 J w169_5 b169_5 h169_5 := unit_shut u169_5 ⟨a169_4, trivial⟩
theorem a169_6 : Closes C0 J w169_6 b169_6 h169_6 := unit_shut u169_6 ⟨a169_3, a169_5, trivial⟩
theorem a169_7 : Closes C0 J w169_7 b169_7 h169_7 := unit_shut u169_7 trivial
theorem a169_8 : Closes C0 J w169_8 b169_8 h169_8 := unit_shut u169_8 ⟨a169_1, a169_6, a169_7, trivial⟩
theorem a169_9 : Closes C0 J w169_9 b169_9 h169_9 := unit_shut u169_9 ⟨a169_8, trivial⟩
theorem a169_10 : Closes C0 J w169_10 b169_10 h169_10 := unit_shut u169_10 ⟨a169_9, trivial⟩
theorem c169 : (⟨R169, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a169_10
theorem a170_0 : Closes C0 J w170_0 b170_0 h170_0 := unit_shut u170_0 trivial
theorem a170_1 : Closes C0 J w170_1 b170_1 h170_1 := unit_shut u170_1 ⟨a170_0, trivial⟩
theorem a170_2 : Closes C0 J w170_2 b170_2 h170_2 := unit_shut u170_2 ⟨a170_1, trivial⟩
theorem a170_3 : Closes C0 J w170_3 b170_3 h170_3 := unit_shut u170_3 ⟨a170_2, trivial⟩
theorem a170_4 : Closes C0 J w170_4 b170_4 h170_4 := unit_shut u170_4 trivial
theorem a170_5 : Closes C0 J w170_5 b170_5 h170_5 := unit_shut u170_5 trivial
theorem a170_6 : Closes C0 J w170_6 b170_6 h170_6 := unit_shut u170_6 trivial
theorem a170_7 : Closes C0 J w170_7 b170_7 h170_7 := unit_shut u170_7 ⟨a170_4, a170_5, a170_6, trivial⟩
theorem a170_8 : Closes C0 J w170_8 b170_8 h170_8 := unit_shut u170_8 ⟨a170_7, trivial⟩
theorem a170_9 : Closes C0 J w170_9 b170_9 h170_9 := unit_shut u170_9 trivial
theorem a170_10 : Closes C0 J w170_10 b170_10 h170_10 := unit_shut u170_10 ⟨a170_3, a170_8, a170_9, trivial⟩
theorem a170_11 : Closes C0 J w170_11 b170_11 h170_11 := unit_shut u170_11 ⟨a170_10, trivial⟩
theorem c170 : (⟨R170, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a170_11
theorem a171_0 : Closes C0 J w171_0 b171_0 h171_0 := unit_shut u171_0 trivial
theorem a171_1 : Closes C0 J w171_1 b171_1 h171_1 := unit_shut u171_1 ⟨a171_0, trivial⟩
theorem c171 : (⟨R171, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a171_1
theorem a172_0 : Closes C0 J w172_0 b172_0 h172_0 := unit_shut u172_0 trivial
theorem a172_1 : Closes C0 J w172_1 b172_1 h172_1 := unit_shut u172_1 ⟨a172_0, trivial⟩
theorem a172_2 : Closes C0 J w172_2 b172_2 h172_2 := unit_shut u172_2 ⟨a172_1, trivial⟩
theorem a172_3 : Closes C0 J w172_3 b172_3 h172_3 := unit_shut u172_3 ⟨a172_2, trivial⟩
theorem a172_4 : Closes C0 J w172_4 b172_4 h172_4 := unit_shut u172_4 trivial
theorem a172_5 : Closes C0 J w172_5 b172_5 h172_5 := unit_shut u172_5 trivial
theorem a172_6 : Closes C0 J w172_6 b172_6 h172_6 := unit_shut u172_6 ⟨a172_4, a172_5, trivial⟩
theorem a172_7 : Closes C0 J w172_7 b172_7 h172_7 := unit_shut u172_7 trivial
theorem a172_8 : Closes C0 J w172_8 b172_8 h172_8 := unit_shut u172_8 ⟨a172_7, trivial⟩
theorem a172_9 : Closes C0 J w172_9 b172_9 h172_9 := unit_shut u172_9 trivial
theorem a172_10 : Closes C0 J w172_10 b172_10 h172_10 := unit_shut u172_10 ⟨a172_3, a172_6, a172_8, a172_9, trivial⟩
theorem a172_11 : Closes C0 J w172_11 b172_11 h172_11 := unit_shut u172_11 ⟨a172_10, trivial⟩
theorem c172 : (⟨R172, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a172_11
theorem a173_0 : Closes C0 J w173_0 b173_0 h173_0 := unit_shut u173_0 trivial
theorem c173 : (⟨R173, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a173_0
theorem a174_0 : Closes C0 J w174_0 b174_0 h174_0 := unit_shut u174_0 trivial
theorem a174_1 : Closes C0 J w174_1 b174_1 h174_1 := unit_shut u174_1 ⟨a174_0, trivial⟩
theorem c174 : (⟨R174, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a174_1
theorem a175_0 : Closes C0 J w175_0 b175_0 h175_0 := unit_shut u175_0 trivial
theorem a175_1 : Closes C0 J w175_1 b175_1 h175_1 := unit_shut u175_1 ⟨a175_0, trivial⟩
theorem c175 : (⟨R175, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a175_1
theorem a176_0 : Closes C0 J w176_0 b176_0 h176_0 := unit_shut u176_0 trivial
theorem a176_1 : Closes C0 J w176_1 b176_1 h176_1 := unit_shut u176_1 ⟨a176_0, trivial⟩
theorem c176 : (⟨R176, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a176_1
theorem a177_0 : Closes C0 J w177_0 b177_0 h177_0 := unit_shut u177_0 trivial
theorem a177_1 : Closes C0 J w177_1 b177_1 h177_1 := unit_shut u177_1 ⟨a177_0, trivial⟩
theorem c177 : (⟨R177, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a177_1
theorem a178_0 : Closes C0 J w178_0 b178_0 h178_0 := unit_shut u178_0 trivial
theorem a178_1 : Closes C0 J w178_1 b178_1 h178_1 := unit_shut u178_1 trivial
theorem a178_2 : Closes C0 J w178_2 b178_2 h178_2 := unit_shut u178_2 ⟨a178_1, trivial⟩
theorem a178_3 : Closes C0 J w178_3 b178_3 h178_3 := unit_shut u178_3 ⟨a178_2, trivial⟩
theorem a178_4 : Closes C0 J w178_4 b178_4 h178_4 := unit_shut u178_4 trivial
theorem a178_5 : Closes C0 J w178_5 b178_5 h178_5 := unit_shut u178_5 ⟨a178_4, trivial⟩
theorem a178_6 : Closes C0 J w178_6 b178_6 h178_6 := unit_shut u178_6 trivial
theorem a178_7 : Closes C0 J w178_7 b178_7 h178_7 := unit_shut u178_7 ⟨a178_6, trivial⟩
theorem a178_8 : Closes C0 J w178_8 b178_8 h178_8 := unit_shut u178_8 trivial
theorem a178_9 : Closes C0 J w178_9 b178_9 h178_9 := unit_shut u178_9 ⟨a178_8, trivial⟩
theorem a178_10 : Closes C0 J w178_10 b178_10 h178_10 := unit_shut u178_10 ⟨a178_7, a178_9, trivial⟩
theorem a178_11 : Closes C0 J w178_11 b178_11 h178_11 := unit_shut u178_11 ⟨a178_0, a178_3, a178_5, a178_10, trivial⟩
theorem a178_12 : Closes C0 J w178_12 b178_12 h178_12 := unit_shut u178_12 ⟨a178_11, trivial⟩
theorem a178_13 : Closes C0 J w178_13 b178_13 h178_13 := unit_shut u178_13 ⟨a178_12, trivial⟩
theorem c178 : (⟨R178, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a178_13
theorem a179_0 : Closes C0 J w179_0 b179_0 h179_0 := unit_shut u179_0 trivial
theorem a179_1 : Closes C0 J w179_1 b179_1 h179_1 := unit_shut u179_1 ⟨a179_0, trivial⟩
theorem a179_2 : Closes C0 J w179_2 b179_2 h179_2 := unit_shut u179_2 ⟨a179_1, trivial⟩
theorem a179_3 : Closes C0 J w179_3 b179_3 h179_3 := unit_shut u179_3 ⟨a179_2, trivial⟩
theorem a179_4 : Closes C0 J w179_4 b179_4 h179_4 := unit_shut u179_4 trivial
theorem a179_5 : Closes C0 J w179_5 b179_5 h179_5 := unit_shut u179_5 trivial
theorem a179_6 : Closes C0 J w179_6 b179_6 h179_6 := unit_shut u179_6 ⟨a179_5, trivial⟩
theorem a179_7 : Closes C0 J w179_7 b179_7 h179_7 := unit_shut u179_7 ⟨a179_6, trivial⟩
theorem a179_8 : Closes C0 J w179_8 b179_8 h179_8 := unit_shut u179_8 ⟨a179_3, a179_4, a179_7, trivial⟩
theorem a179_9 : Closes C0 J w179_9 b179_9 h179_9 := unit_shut u179_9 ⟨a179_8, trivial⟩
theorem c179 : (⟨R179, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a179_9
theorem a180_0 : Closes C0 J w180_0 b180_0 h180_0 := unit_shut u180_0 trivial
theorem a180_1 : Closes C0 J w180_1 b180_1 h180_1 := unit_shut u180_1 ⟨a180_0, trivial⟩
theorem a180_2 : Closes C0 J w180_2 b180_2 h180_2 := unit_shut u180_2 ⟨a180_1, trivial⟩
theorem c180 : (⟨R180, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a180_2
theorem a181_0 : Closes C0 J w181_0 b181_0 h181_0 := unit_shut u181_0 trivial
theorem a181_1 : Closes C0 J w181_1 b181_1 h181_1 := unit_shut u181_1 ⟨a181_0, trivial⟩
theorem a181_2 : Closes C0 J w181_2 b181_2 h181_2 := unit_shut u181_2 ⟨a181_1, trivial⟩
theorem a181_3 : Closes C0 J w181_3 b181_3 h181_3 := unit_shut u181_3 ⟨a181_2, trivial⟩
theorem a181_4 : Closes C0 J w181_4 b181_4 h181_4 := unit_shut u181_4 trivial
theorem a181_5 : Closes C0 J w181_5 b181_5 h181_5 := unit_shut u181_5 ⟨a181_4, trivial⟩
theorem a181_6 : Closes C0 J w181_6 b181_6 h181_6 := unit_shut u181_6 trivial
theorem a181_7 : Closes C0 J w181_7 b181_7 h181_7 := unit_shut u181_7 ⟨a181_6, trivial⟩
theorem a181_8 : Closes C0 J w181_8 b181_8 h181_8 := unit_shut u181_8 ⟨a181_3, a181_5, a181_7, trivial⟩
theorem a181_9 : Closes C0 J w181_9 b181_9 h181_9 := unit_shut u181_9 ⟨a181_8, trivial⟩
theorem a181_10 : Closes C0 J w181_10 b181_10 h181_10 := unit_shut u181_10 ⟨a181_9, trivial⟩
theorem c181 : (⟨R181, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a181_10
theorem a182_0 : Closes C0 J w182_0 b182_0 h182_0 := unit_shut u182_0 trivial
theorem c182 : (⟨R182, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a182_0
theorem a183_0 : Closes C0 J w183_0 b183_0 h183_0 := unit_shut u183_0 trivial
theorem a183_1 : Closes C0 J w183_1 b183_1 h183_1 := unit_shut u183_1 ⟨a183_0, trivial⟩
theorem a183_2 : Closes C0 J w183_2 b183_2 h183_2 := unit_shut u183_2 ⟨a183_1, trivial⟩
theorem a183_3 : Closes C0 J w183_3 b183_3 h183_3 := unit_shut u183_3 ⟨a183_2, trivial⟩
theorem c183 : (⟨R183, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a183_3
theorem a184_0 : Closes C0 J w184_0 b184_0 h184_0 := unit_shut u184_0 trivial
theorem c184 : (⟨R184, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a184_0
theorem a185_0 : Closes C0 J w185_0 b185_0 h185_0 := unit_shut u185_0 trivial
theorem c185 : (⟨R185, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a185_0
theorem a186_0 : Closes C0 J w186_0 b186_0 h186_0 := unit_shut u186_0 trivial
theorem c186 : (⟨R186, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a186_0
theorem a187_0 : Closes C0 J w187_0 b187_0 h187_0 := unit_shut u187_0 trivial
theorem c187 : (⟨R187, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a187_0
theorem a188_0 : Closes C0 J w188_0 b188_0 h188_0 := unit_shut u188_0 trivial
theorem c188 : (⟨R188, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a188_0
theorem a189_0 : Closes C0 J w189_0 b189_0 h189_0 := unit_shut u189_0 trivial
theorem c189 : (⟨R189, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a189_0
theorem a190_0 : Closes C0 J w190_0 b190_0 h190_0 := unit_shut u190_0 trivial
theorem c190 : (⟨R190, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a190_0
theorem a191_0 : Closes C0 J w191_0 b191_0 h191_0 := unit_shut u191_0 trivial
theorem a191_1 : Closes C0 J w191_1 b191_1 h191_1 := unit_shut u191_1 ⟨a191_0, trivial⟩
theorem a191_2 : Closes C0 J w191_2 b191_2 h191_2 := unit_shut u191_2 ⟨a191_1, trivial⟩
theorem c191 : (⟨R191, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a191_2
theorem a192_0 : Closes C0 J w192_0 b192_0 h192_0 := unit_shut u192_0 trivial
theorem a192_1 : Closes C0 J w192_1 b192_1 h192_1 := unit_shut u192_1 ⟨a192_0, trivial⟩
theorem a192_2 : Closes C0 J w192_2 b192_2 h192_2 := unit_shut u192_2 ⟨a192_1, trivial⟩
theorem c192 : (⟨R192, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a192_2
theorem a193_0 : Closes C0 J w193_0 b193_0 h193_0 := unit_shut u193_0 trivial
theorem c193 : (⟨R193, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a193_0
theorem a194_0 : Closes C0 J w194_0 b194_0 h194_0 := unit_shut u194_0 trivial
theorem a194_1 : Closes C0 J w194_1 b194_1 h194_1 := unit_shut u194_1 trivial
theorem a194_2 : Closes C0 J w194_2 b194_2 h194_2 := unit_shut u194_2 ⟨a194_0, a194_1, trivial⟩
theorem a194_3 : Closes C0 J w194_3 b194_3 h194_3 := unit_shut u194_3 ⟨a194_2, trivial⟩
theorem c194 : (⟨R194, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a194_3
theorem a195_0 : Closes C0 J w195_0 b195_0 h195_0 := unit_shut u195_0 trivial
theorem c195 : (⟨R195, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a195_0
theorem a196_0 : Closes C0 J w196_0 b196_0 h196_0 := unit_shut u196_0 trivial
theorem c196 : (⟨R196, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a196_0
theorem a197_0 : Closes C0 J w197_0 b197_0 h197_0 := unit_shut u197_0 trivial
theorem c197 : (⟨R197, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a197_0
theorem a198_0 : Closes C0 J w198_0 b198_0 h198_0 := unit_shut u198_0 trivial
theorem a198_1 : Closes C0 J w198_1 b198_1 h198_1 := unit_shut u198_1 ⟨a198_0, trivial⟩
theorem a198_2 : Closes C0 J w198_2 b198_2 h198_2 := unit_shut u198_2 ⟨a198_1, trivial⟩
theorem c198 : (⟨R198, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a198_2
theorem a199_0 : Closes C0 J w199_0 b199_0 h199_0 := unit_shut u199_0 trivial
theorem a199_1 : Closes C0 J w199_1 b199_1 h199_1 := unit_shut u199_1 ⟨a199_0, trivial⟩
theorem c199 : (⟨R199, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a199_1
theorem a200_0 : Closes C0 J w200_0 b200_0 h200_0 := unit_shut u200_0 trivial
theorem a200_1 : Closes C0 J w200_1 b200_1 h200_1 := unit_shut u200_1 ⟨a200_0, trivial⟩
theorem c200 : (⟨R200, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a200_1
theorem a201_0 : Closes C0 J w201_0 b201_0 h201_0 := unit_shut u201_0 trivial
theorem a201_1 : Closes C0 J w201_1 b201_1 h201_1 := unit_shut u201_1 ⟨a201_0, trivial⟩
theorem c201 : (⟨R201, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a201_1
theorem a202_0 : Closes C0 J w202_0 b202_0 h202_0 := unit_shut u202_0 trivial
theorem a202_1 : Closes C0 J w202_1 b202_1 h202_1 := unit_shut u202_1 ⟨a202_0, trivial⟩
theorem c202 : (⟨R202, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a202_1
theorem a203_0 : Closes C0 J w203_0 b203_0 h203_0 := unit_shut u203_0 trivial
theorem c203 : (⟨R203, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a203_0
theorem a204_0 : Closes C0 J w204_0 b204_0 h204_0 := unit_shut u204_0 trivial
theorem a204_1 : Closes C0 J w204_1 b204_1 h204_1 := unit_shut u204_1 ⟨a204_0, trivial⟩
theorem c204 : (⟨R204, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a204_1
theorem a205_0 : Closes C0 J w205_0 b205_0 h205_0 := unit_shut u205_0 trivial
theorem a205_1 : Closes C0 J w205_1 b205_1 h205_1 := unit_shut u205_1 ⟨a205_0, trivial⟩
theorem c205 : (⟨R205, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a205_1
theorem a206_0 : Closes C0 J w206_0 b206_0 h206_0 := unit_shut u206_0 trivial
theorem a206_1 : Closes C0 J w206_1 b206_1 h206_1 := unit_shut u206_1 ⟨a206_0, trivial⟩
theorem c206 : (⟨R206, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a206_1
theorem a207_0 : Closes C0 J w207_0 b207_0 h207_0 := unit_shut u207_0 trivial
theorem c207 : (⟨R207, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a207_0
theorem a208_0 : Closes C0 J w208_0 b208_0 h208_0 := unit_shut u208_0 trivial
theorem c208 : (⟨R208, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a208_0
theorem a209_0 : Closes C0 J w209_0 b209_0 h209_0 := unit_shut u209_0 trivial
theorem c209 : (⟨R209, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a209_0
theorem a210_0 : Closes C0 J w210_0 b210_0 h210_0 := unit_shut u210_0 trivial
theorem c210 : (⟨R210, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a210_0
theorem a211_0 : Closes C0 J w211_0 b211_0 h211_0 := unit_shut u211_0 trivial
theorem c211 : (⟨R211, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a211_0
theorem a212_0 : Closes C0 J w212_0 b212_0 h212_0 := unit_shut u212_0 trivial
theorem a212_1 : Closes C0 J w212_1 b212_1 h212_1 := unit_shut u212_1 ⟨a212_0, trivial⟩
theorem c212 : (⟨R212, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a212_1
theorem a213_0 : Closes C0 J w213_0 b213_0 h213_0 := unit_shut u213_0 trivial
theorem a213_1 : Closes C0 J w213_1 b213_1 h213_1 := unit_shut u213_1 ⟨a213_0, trivial⟩
theorem c213 : (⟨R213, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a213_1
theorem a214_0 : Closes C0 J w214_0 b214_0 h214_0 := unit_shut u214_0 trivial
theorem a214_1 : Closes C0 J w214_1 b214_1 h214_1 := unit_shut u214_1 ⟨a214_0, trivial⟩
theorem c214 : (⟨R214, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a214_1
theorem a215_0 : Closes C0 J w215_0 b215_0 h215_0 := unit_shut u215_0 trivial
theorem c215 : (⟨R215, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a215_0
theorem a216_0 : Closes C0 J w216_0 b216_0 h216_0 := unit_shut u216_0 trivial
theorem c216 : (⟨R216, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a216_0
theorem a217_0 : Closes C0 J w217_0 b217_0 h217_0 := unit_shut u217_0 trivial
theorem a217_1 : Closes C0 J w217_1 b217_1 h217_1 := unit_shut u217_1 ⟨a217_0, trivial⟩
theorem c217 : (⟨R217, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a217_1
theorem a218_0 : Closes C0 J w218_0 b218_0 h218_0 := unit_shut u218_0 trivial
theorem a218_1 : Closes C0 J w218_1 b218_1 h218_1 := unit_shut u218_1 ⟨a218_0, trivial⟩
theorem c218 : (⟨R218, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a218_1
theorem a219_0 : Closes C0 J w219_0 b219_0 h219_0 := unit_shut u219_0 trivial
theorem a219_1 : Closes C0 J w219_1 b219_1 h219_1 := unit_shut u219_1 trivial
theorem a219_2 : Closes C0 J w219_2 b219_2 h219_2 := unit_shut u219_2 ⟨a219_1, trivial⟩
theorem a219_3 : Closes C0 J w219_3 b219_3 h219_3 := unit_shut u219_3 trivial
theorem a219_4 : Closes C0 J w219_4 b219_4 h219_4 := unit_shut u219_4 trivial
theorem a219_5 : Closes C0 J w219_5 b219_5 h219_5 := unit_shut u219_5 ⟨a219_4, trivial⟩
theorem a219_6 : Closes C0 J w219_6 b219_6 h219_6 := unit_shut u219_6 ⟨a219_0, a219_2, a219_3, a219_5, trivial⟩
theorem a219_7 : Closes C0 J w219_7 b219_7 h219_7 := unit_shut u219_7 trivial
theorem a219_8 : Closes C0 J w219_8 b219_8 h219_8 := unit_shut u219_8 ⟨a219_6, a219_7, trivial⟩
theorem a219_9 : Closes C0 J w219_9 b219_9 h219_9 := unit_shut u219_9 ⟨a219_8, trivial⟩
theorem c219 : (⟨R219, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a219_9
theorem a220_0 : Closes C0 J w220_0 b220_0 h220_0 := unit_shut u220_0 trivial
theorem a220_1 : Closes C0 J w220_1 b220_1 h220_1 := unit_shut u220_1 ⟨a220_0, trivial⟩
theorem a220_2 : Closes C0 J w220_2 b220_2 h220_2 := unit_shut u220_2 trivial
theorem a220_3 : Closes C0 J w220_3 b220_3 h220_3 := unit_shut u220_3 trivial
theorem a220_4 : Closes C0 J w220_4 b220_4 h220_4 := unit_shut u220_4 trivial
theorem a220_5 : Closes C0 J w220_5 b220_5 h220_5 := unit_shut u220_5 ⟨a220_2, a220_3, a220_4, trivial⟩
theorem a220_6 : Closes C0 J w220_6 b220_6 h220_6 := unit_shut u220_6 ⟨a220_5, trivial⟩
theorem a220_7 : Closes C0 J w220_7 b220_7 h220_7 := unit_shut u220_7 trivial
theorem a220_8 : Closes C0 J w220_8 b220_8 h220_8 := unit_shut u220_8 ⟨a220_1, a220_6, a220_7, trivial⟩
theorem a220_9 : Closes C0 J w220_9 b220_9 h220_9 := unit_shut u220_9 ⟨a220_8, trivial⟩
theorem c220 : (⟨R220, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a220_9
theorem a221_0 : Closes C0 J w221_0 b221_0 h221_0 := unit_shut u221_0 trivial
theorem a221_1 : Closes C0 J w221_1 b221_1 h221_1 := unit_shut u221_1 ⟨a221_0, trivial⟩
theorem c221 : (⟨R221, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a221_1
theorem a222_0 : Closes C0 J w222_0 b222_0 h222_0 := unit_shut u222_0 trivial
theorem a222_1 : Closes C0 J w222_1 b222_1 h222_1 := unit_shut u222_1 ⟨a222_0, trivial⟩
theorem a222_2 : Closes C0 J w222_2 b222_2 h222_2 := unit_shut u222_2 ⟨a222_1, trivial⟩
theorem a222_3 : Closes C0 J w222_3 b222_3 h222_3 := unit_shut u222_3 ⟨a222_2, trivial⟩
theorem a222_4 : Closes C0 J w222_4 b222_4 h222_4 := unit_shut u222_4 trivial
theorem a222_5 : Closes C0 J w222_5 b222_5 h222_5 := unit_shut u222_5 trivial
theorem a222_6 : Closes C0 J w222_6 b222_6 h222_6 := unit_shut u222_6 trivial
theorem a222_7 : Closes C0 J w222_7 b222_7 h222_7 := unit_shut u222_7 ⟨a222_4, a222_5, a222_6, trivial⟩
theorem a222_8 : Closes C0 J w222_8 b222_8 h222_8 := unit_shut u222_8 ⟨a222_7, trivial⟩
theorem a222_9 : Closes C0 J w222_9 b222_9 h222_9 := unit_shut u222_9 trivial
theorem a222_10 : Closes C0 J w222_10 b222_10 h222_10 := unit_shut u222_10 ⟨a222_3, a222_8, a222_9, trivial⟩
theorem a222_11 : Closes C0 J w222_11 b222_11 h222_11 := unit_shut u222_11 ⟨a222_10, trivial⟩
theorem c222 : (⟨R222, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a222_11
theorem a223_0 : Closes C0 J w223_0 b223_0 h223_0 := unit_shut u223_0 trivial
theorem a223_1 : Closes C0 J w223_1 b223_1 h223_1 := unit_shut u223_1 ⟨a223_0, trivial⟩
theorem a223_2 : Closes C0 J w223_2 b223_2 h223_2 := unit_shut u223_2 trivial
theorem a223_3 : Closes C0 J w223_3 b223_3 h223_3 := unit_shut u223_3 trivial
theorem a223_4 : Closes C0 J w223_4 b223_4 h223_4 := unit_shut u223_4 ⟨a223_2, a223_3, trivial⟩
theorem a223_5 : Closes C0 J w223_5 b223_5 h223_5 := unit_shut u223_5 trivial
theorem a223_6 : Closes C0 J w223_6 b223_6 h223_6 := unit_shut u223_6 ⟨a223_1, a223_4, a223_5, trivial⟩
theorem a223_7 : Closes C0 J w223_7 b223_7 h223_7 := unit_shut u223_7 ⟨a223_6, trivial⟩
theorem c223 : (⟨R223, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a223_7
theorem a224_0 : Closes C0 J w224_0 b224_0 h224_0 := unit_shut u224_0 trivial
theorem c224 : (⟨R224, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a224_0
theorem a225_0 : Closes C0 J w225_0 b225_0 h225_0 := unit_shut u225_0 trivial
theorem a225_1 : Closes C0 J w225_1 b225_1 h225_1 := unit_shut u225_1 ⟨a225_0, trivial⟩
theorem a225_2 : Closes C0 J w225_2 b225_2 h225_2 := unit_shut u225_2 ⟨a225_1, trivial⟩
theorem c225 : (⟨R225, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a225_2
theorem a226_0 : Closes C0 J w226_0 b226_0 h226_0 := unit_shut u226_0 trivial
theorem a226_1 : Closes C0 J w226_1 b226_1 h226_1 := unit_shut u226_1 ⟨a226_0, trivial⟩
theorem c226 : (⟨R226, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a226_1
theorem a227_0 : Closes C0 J w227_0 b227_0 h227_0 := unit_shut u227_0 trivial
theorem a227_1 : Closes C0 J w227_1 b227_1 h227_1 := unit_shut u227_1 ⟨a227_0, trivial⟩
theorem c227 : (⟨R227, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a227_1
theorem a228_0 : Closes C0 J w228_0 b228_0 h228_0 := unit_shut u228_0 trivial
theorem a228_1 : Closes C0 J w228_1 b228_1 h228_1 := unit_shut u228_1 ⟨a228_0, trivial⟩
theorem c228 : (⟨R228, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a228_1
theorem a229_0 : Closes C0 J w229_0 b229_0 h229_0 := unit_shut u229_0 trivial
theorem a229_1 : Closes C0 J w229_1 b229_1 h229_1 := unit_shut u229_1 trivial
theorem a229_2 : Closes C0 J w229_2 b229_2 h229_2 := unit_shut u229_2 ⟨a229_1, trivial⟩
theorem a229_3 : Closes C0 J w229_3 b229_3 h229_3 := unit_shut u229_3 ⟨a229_0, a229_2, trivial⟩
theorem a229_4 : Closes C0 J w229_4 b229_4 h229_4 := unit_shut u229_4 trivial
theorem a229_5 : Closes C0 J w229_5 b229_5 h229_5 := unit_shut u229_5 ⟨a229_4, trivial⟩
theorem a229_6 : Closes C0 J w229_6 b229_6 h229_6 := unit_shut u229_6 ⟨a229_5, trivial⟩
theorem a229_7 : Closes C0 J w229_7 b229_7 h229_7 := unit_shut u229_7 trivial
theorem a229_8 : Closes C0 J w229_8 b229_8 h229_8 := unit_shut u229_8 ⟨a229_7, trivial⟩
theorem a229_9 : Closes C0 J w229_9 b229_9 h229_9 := unit_shut u229_9 ⟨a229_3, a229_6, a229_8, trivial⟩
theorem a229_10 : Closes C0 J w229_10 b229_10 h229_10 := unit_shut u229_10 trivial
theorem a229_11 : Closes C0 J w229_11 b229_11 h229_11 := unit_shut u229_11 ⟨a229_9, a229_10, trivial⟩
theorem a229_12 : Closes C0 J w229_12 b229_12 h229_12 := unit_shut u229_12 ⟨a229_11, trivial⟩
theorem c229 : (⟨R229, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a229_12
theorem a230_0 : Closes C0 J w230_0 b230_0 h230_0 := unit_shut u230_0 trivial
theorem a230_1 : Closes C0 J w230_1 b230_1 h230_1 := unit_shut u230_1 ⟨a230_0, trivial⟩
theorem a230_2 : Closes C0 J w230_2 b230_2 h230_2 := unit_shut u230_2 ⟨a230_1, trivial⟩
theorem a230_3 : Closes C0 J w230_3 b230_3 h230_3 := unit_shut u230_3 ⟨a230_2, trivial⟩
theorem a230_4 : Closes C0 J w230_4 b230_4 h230_4 := unit_shut u230_4 trivial
theorem a230_5 : Closes C0 J w230_5 b230_5 h230_5 := unit_shut u230_5 ⟨a230_4, trivial⟩
theorem a230_6 : Closes C0 J w230_6 b230_6 h230_6 := unit_shut u230_6 trivial
theorem a230_7 : Closes C0 J w230_7 b230_7 h230_7 := unit_shut u230_7 ⟨a230_3, a230_5, a230_6, trivial⟩
theorem a230_8 : Closes C0 J w230_8 b230_8 h230_8 := unit_shut u230_8 ⟨a230_7, trivial⟩
theorem a230_9 : Closes C0 J w230_9 b230_9 h230_9 := unit_shut u230_9 ⟨a230_8, trivial⟩
theorem c230 : (⟨R230, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a230_9
theorem a231_0 : Closes C0 J w231_0 b231_0 h231_0 := unit_shut u231_0 trivial
theorem a231_1 : Closes C0 J w231_1 b231_1 h231_1 := unit_shut u231_1 ⟨a231_0, trivial⟩
theorem c231 : (⟨R231, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a231_1
theorem a232_0 : Closes C0 J w232_0 b232_0 h232_0 := unit_shut u232_0 trivial
theorem a232_1 : Closes C0 J w232_1 b232_1 h232_1 := unit_shut u232_1 ⟨a232_0, trivial⟩
theorem a232_2 : Closes C0 J w232_2 b232_2 h232_2 := unit_shut u232_2 ⟨a232_1, trivial⟩
theorem a232_3 : Closes C0 J w232_3 b232_3 h232_3 := unit_shut u232_3 trivial
theorem a232_4 : Closes C0 J w232_4 b232_4 h232_4 := unit_shut u232_4 ⟨a232_2, a232_3, trivial⟩
theorem a232_5 : Closes C0 J w232_5 b232_5 h232_5 := unit_shut u232_5 trivial
theorem a232_6 : Closes C0 J w232_6 b232_6 h232_6 := unit_shut u232_6 trivial
theorem a232_7 : Closes C0 J w232_7 b232_7 h232_7 := unit_shut u232_7 ⟨a232_5, a232_6, trivial⟩
theorem a232_8 : Closes C0 J w232_8 b232_8 h232_8 := unit_shut u232_8 trivial
theorem a232_9 : Closes C0 J w232_9 b232_9 h232_9 := unit_shut u232_9 ⟨a232_4, a232_7, a232_8, trivial⟩
theorem a232_10 : Closes C0 J w232_10 b232_10 h232_10 := unit_shut u232_10 ⟨a232_9, trivial⟩
theorem a232_11 : Closes C0 J w232_11 b232_11 h232_11 := unit_shut u232_11 ⟨a232_10, trivial⟩
theorem c232 : (⟨R232, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a232_11
theorem a233_0 : Closes C0 J w233_0 b233_0 h233_0 := unit_shut u233_0 trivial
theorem c233 : (⟨R233, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a233_0
theorem a234_0 : Closes C0 J w234_0 b234_0 h234_0 := unit_shut u234_0 trivial
theorem a234_1 : Closes C0 J w234_1 b234_1 h234_1 := unit_shut u234_1 ⟨a234_0, trivial⟩
theorem c234 : (⟨R234, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a234_1
theorem a235_0 : Closes C0 J w235_0 b235_0 h235_0 := unit_shut u235_0 trivial
theorem c235 : (⟨R235, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a235_0
theorem a236_0 : Closes C0 J w236_0 b236_0 h236_0 := unit_shut u236_0 trivial
theorem c236 : (⟨R236, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a236_0
theorem a237_0 : Closes C0 J w237_0 b237_0 h237_0 := unit_shut u237_0 trivial
theorem c237 : (⟨R237, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a237_0
theorem a238_0 : Closes C0 J w238_0 b238_0 h238_0 := unit_shut u238_0 trivial
theorem a238_1 : Closes C0 J w238_1 b238_1 h238_1 := unit_shut u238_1 trivial
theorem a238_2 : Closes C0 J w238_2 b238_2 h238_2 := unit_shut u238_2 ⟨a238_0, a238_1, trivial⟩
theorem a238_3 : Closes C0 J w238_3 b238_3 h238_3 := unit_shut u238_3 ⟨a238_2, trivial⟩
theorem c238 : (⟨R238, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a238_3
theorem a239_0 : Closes C0 J w239_0 b239_0 h239_0 := unit_shut u239_0 trivial
theorem a239_1 : Closes C0 J w239_1 b239_1 h239_1 := unit_shut u239_1 ⟨a239_0, trivial⟩
theorem c239 : (⟨R239, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a239_1
theorem a240_0 : Closes C0 J w240_0 b240_0 h240_0 := unit_shut u240_0 trivial
theorem c240 : (⟨R240, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a240_0
theorem a241_0 : Closes C0 J w241_0 b241_0 h241_0 := unit_shut u241_0 trivial
theorem a241_1 : Closes C0 J w241_1 b241_1 h241_1 := unit_shut u241_1 ⟨a241_0, trivial⟩
theorem c241 : (⟨R241, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a241_1
theorem a242_0 : Closes C0 J w242_0 b242_0 h242_0 := unit_shut u242_0 trivial
theorem a242_1 : Closes C0 J w242_1 b242_1 h242_1 := unit_shut u242_1 ⟨a242_0, trivial⟩
theorem c242 : (⟨R242, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a242_1
theorem a243_0 : Closes C0 J w243_0 b243_0 h243_0 := unit_shut u243_0 trivial
theorem a243_1 : Closes C0 J w243_1 b243_1 h243_1 := unit_shut u243_1 ⟨a243_0, trivial⟩
theorem c243 : (⟨R243, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a243_1
theorem a244_0 : Closes C0 J w244_0 b244_0 h244_0 := unit_shut u244_0 trivial
theorem a244_1 : Closes C0 J w244_1 b244_1 h244_1 := unit_shut u244_1 ⟨a244_0, trivial⟩
theorem c244 : (⟨R244, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a244_1
theorem a245_0 : Closes C0 J w245_0 b245_0 h245_0 := unit_shut u245_0 trivial
theorem c245 : (⟨R245, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a245_0
theorem a246_0 : Closes C0 J w246_0 b246_0 h246_0 := unit_shut u246_0 trivial
theorem c246 : (⟨R246, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a246_0
theorem a247_0 : Closes C0 J w247_0 b247_0 h247_0 := unit_shut u247_0 trivial
theorem a247_1 : Closes C0 J w247_1 b247_1 h247_1 := unit_shut u247_1 ⟨a247_0, trivial⟩
theorem c247 : (⟨R247, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a247_1
theorem a248_0 : Closes C0 J w248_0 b248_0 h248_0 := unit_shut u248_0 trivial
theorem a248_1 : Closes C0 J w248_1 b248_1 h248_1 := unit_shut u248_1 ⟨a248_0, trivial⟩
theorem c248 : (⟨R248, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a248_1
theorem a249_0 : Closes C0 J w249_0 b249_0 h249_0 := unit_shut u249_0 trivial
theorem a249_1 : Closes C0 J w249_1 b249_1 h249_1 := unit_shut u249_1 ⟨a249_0, trivial⟩
theorem c249 : (⟨R249, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a249_1
theorem a250_0 : Closes C0 J w250_0 b250_0 h250_0 := unit_shut u250_0 trivial
theorem a250_1 : Closes C0 J w250_1 b250_1 h250_1 := unit_shut u250_1 ⟨a250_0, trivial⟩
theorem a250_2 : Closes C0 J w250_2 b250_2 h250_2 := unit_shut u250_2 ⟨a250_1, trivial⟩
theorem a250_3 : Closes C0 J w250_3 b250_3 h250_3 := unit_shut u250_3 trivial
theorem a250_4 : Closes C0 J w250_4 b250_4 h250_4 := unit_shut u250_4 trivial
theorem a250_5 : Closes C0 J w250_5 b250_5 h250_5 := unit_shut u250_5 trivial
theorem a250_6 : Closes C0 J w250_6 b250_6 h250_6 := unit_shut u250_6 ⟨a250_3, a250_4, a250_5, trivial⟩
theorem a250_7 : Closes C0 J w250_7 b250_7 h250_7 := unit_shut u250_7 trivial
theorem a250_8 : Closes C0 J w250_8 b250_8 h250_8 := unit_shut u250_8 ⟨a250_2, a250_6, a250_7, trivial⟩
theorem a250_9 : Closes C0 J w250_9 b250_9 h250_9 := unit_shut u250_9 trivial
theorem a250_10 : Closes C0 J w250_10 b250_10 h250_10 := unit_shut u250_10 ⟨a250_8, a250_9, trivial⟩
theorem a250_11 : Closes C0 J w250_11 b250_11 h250_11 := unit_shut u250_11 ⟨a250_10, trivial⟩
theorem c250 : (⟨R250, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a250_11
theorem a251_0 : Closes C0 J w251_0 b251_0 h251_0 := unit_shut u251_0 trivial
theorem a251_1 : Closes C0 J w251_1 b251_1 h251_1 := unit_shut u251_1 ⟨a251_0, trivial⟩
theorem a251_2 : Closes C0 J w251_2 b251_2 h251_2 := unit_shut u251_2 trivial
theorem a251_3 : Closes C0 J w251_3 b251_3 h251_3 := unit_shut u251_3 ⟨a251_2, trivial⟩
theorem a251_4 : Closes C0 J w251_4 b251_4 h251_4 := unit_shut u251_4 trivial
theorem a251_5 : Closes C0 J w251_5 b251_5 h251_5 := unit_shut u251_5 ⟨a251_3, a251_4, trivial⟩
theorem a251_6 : Closes C0 J w251_6 b251_6 h251_6 := unit_shut u251_6 ⟨a251_1, a251_5, trivial⟩
theorem a251_7 : Closes C0 J w251_7 b251_7 h251_7 := unit_shut u251_7 ⟨a251_6, trivial⟩
theorem c251 : (⟨R251, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a251_7
theorem a252_0 : Closes C0 J w252_0 b252_0 h252_0 := unit_shut u252_0 trivial
theorem a252_1 : Closes C0 J w252_1 b252_1 h252_1 := unit_shut u252_1 ⟨a252_0, trivial⟩
theorem c252 : (⟨R252, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a252_1
theorem a253_0 : Closes C0 J w253_0 b253_0 h253_0 := unit_shut u253_0 trivial
theorem a253_1 : Closes C0 J w253_1 b253_1 h253_1 := unit_shut u253_1 ⟨a253_0, trivial⟩
theorem a253_2 : Closes C0 J w253_2 b253_2 h253_2 := unit_shut u253_2 ⟨a253_1, trivial⟩
theorem a253_3 : Closes C0 J w253_3 b253_3 h253_3 := unit_shut u253_3 trivial
theorem a253_4 : Closes C0 J w253_4 b253_4 h253_4 := unit_shut u253_4 ⟨a253_2, a253_3, trivial⟩
theorem a253_5 : Closes C0 J w253_5 b253_5 h253_5 := unit_shut u253_5 trivial
theorem a253_6 : Closes C0 J w253_6 b253_6 h253_6 := unit_shut u253_6 ⟨a253_5, trivial⟩
theorem a253_7 : Closes C0 J w253_7 b253_7 h253_7 := unit_shut u253_7 trivial
theorem a253_8 : Closes C0 J w253_8 b253_8 h253_8 := unit_shut u253_8 ⟨a253_6, a253_7, trivial⟩
theorem a253_9 : Closes C0 J w253_9 b253_9 h253_9 := unit_shut u253_9 ⟨a253_4, a253_8, trivial⟩
theorem a253_10 : Closes C0 J w253_10 b253_10 h253_10 := unit_shut u253_10 ⟨a253_9, trivial⟩
theorem c253 : (⟨R253, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a253_10
theorem a254_0 : Closes C0 J w254_0 b254_0 h254_0 := unit_shut u254_0 trivial
theorem a254_1 : Closes C0 J w254_1 b254_1 h254_1 := unit_shut u254_1 ⟨a254_0, trivial⟩
theorem a254_2 : Closes C0 J w254_2 b254_2 h254_2 := unit_shut u254_2 trivial
theorem a254_3 : Closes C0 J w254_3 b254_3 h254_3 := unit_shut u254_3 ⟨a254_1, a254_2, trivial⟩
theorem a254_4 : Closes C0 J w254_4 b254_4 h254_4 := unit_shut u254_4 ⟨a254_3, trivial⟩
theorem c254 : (⟨R254, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a254_4
theorem a255_0 : Closes C0 J w255_0 b255_0 h255_0 := unit_shut u255_0 trivial
theorem c255 : (⟨R255, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a255_0
theorem a256_0 : Closes C0 J w256_0 b256_0 h256_0 := unit_shut u256_0 trivial
theorem a256_1 : Closes C0 J w256_1 b256_1 h256_1 := unit_shut u256_1 ⟨a256_0, trivial⟩
theorem c256 : (⟨R256, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a256_1
theorem a257_0 : Closes C0 J w257_0 b257_0 h257_0 := unit_shut u257_0 trivial
theorem a257_1 : Closes C0 J w257_1 b257_1 h257_1 := unit_shut u257_1 ⟨a257_0, trivial⟩
theorem c257 : (⟨R257, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a257_1
theorem a258_0 : Closes C0 J w258_0 b258_0 h258_0 := unit_shut u258_0 trivial
theorem c258 : (⟨R258, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a258_0
theorem a259_0 : Closes C0 J w259_0 b259_0 h259_0 := unit_shut u259_0 trivial
theorem a259_1 : Closes C0 J w259_1 b259_1 h259_1 := unit_shut u259_1 ⟨a259_0, trivial⟩
theorem c259 : (⟨R259, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a259_1
theorem a260_0 : Closes C0 J w260_0 b260_0 h260_0 := unit_shut u260_0 trivial
theorem a260_1 : Closes C0 J w260_1 b260_1 h260_1 := unit_shut u260_1 ⟨a260_0, trivial⟩
theorem a260_2 : Closes C0 J w260_2 b260_2 h260_2 := unit_shut u260_2 ⟨a260_1, trivial⟩
theorem a260_3 : Closes C0 J w260_3 b260_3 h260_3 := unit_shut u260_3 trivial
theorem a260_4 : Closes C0 J w260_4 b260_4 h260_4 := unit_shut u260_4 ⟨a260_3, trivial⟩
theorem a260_5 : Closes C0 J w260_5 b260_5 h260_5 := unit_shut u260_5 ⟨a260_4, trivial⟩
theorem a260_6 : Closes C0 J w260_6 b260_6 h260_6 := unit_shut u260_6 ⟨a260_2, a260_5, trivial⟩
theorem a260_7 : Closes C0 J w260_7 b260_7 h260_7 := unit_shut u260_7 ⟨a260_6, trivial⟩
theorem a260_8 : Closes C0 J w260_8 b260_8 h260_8 := unit_shut u260_8 ⟨a260_7, trivial⟩
theorem c260 : (⟨R260, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a260_8
theorem a261_0 : Closes C0 J w261_0 b261_0 h261_0 := unit_shut u261_0 trivial
theorem a261_1 : Closes C0 J w261_1 b261_1 h261_1 := unit_shut u261_1 ⟨a261_0, trivial⟩
theorem a261_2 : Closes C0 J w261_2 b261_2 h261_2 := unit_shut u261_2 ⟨a261_1, trivial⟩
theorem a261_3 : Closes C0 J w261_3 b261_3 h261_3 := unit_shut u261_3 ⟨a261_2, trivial⟩
theorem a261_4 : Closes C0 J w261_4 b261_4 h261_4 := unit_shut u261_4 ⟨a261_3, trivial⟩
theorem c261 : (⟨R261, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a261_4
theorem a262_0 : Closes C0 J w262_0 b262_0 h262_0 := unit_shut u262_0 trivial
theorem c262 : (⟨R262, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a262_0
theorem a263_0 : Closes C0 J w263_0 b263_0 h263_0 := unit_shut u263_0 trivial
theorem a263_1 : Closes C0 J w263_1 b263_1 h263_1 := unit_shut u263_1 trivial
theorem a263_2 : Closes C0 J w263_2 b263_2 h263_2 := unit_shut u263_2 ⟨a263_0, a263_1, trivial⟩
theorem a263_3 : Closes C0 J w263_3 b263_3 h263_3 := unit_shut u263_3 ⟨a263_2, trivial⟩
theorem a263_4 : Closes C0 J w263_4 b263_4 h263_4 := unit_shut u263_4 ⟨a263_3, trivial⟩
theorem a263_5 : Closes C0 J w263_5 b263_5 h263_5 := unit_shut u263_5 ⟨a263_4, trivial⟩
theorem c263 : (⟨R263, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a263_5
theorem a264_0 : Closes C0 J w264_0 b264_0 h264_0 := unit_shut u264_0 trivial
theorem a264_1 : Closes C0 J w264_1 b264_1 h264_1 := unit_shut u264_1 ⟨a264_0, trivial⟩
theorem c264 : (⟨R264, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a264_1
theorem a265_0 : Closes C0 J w265_0 b265_0 h265_0 := unit_shut u265_0 trivial
theorem c265 : (⟨R265, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a265_0
theorem a266_0 : Closes C0 J w266_0 b266_0 h266_0 := unit_shut u266_0 trivial
theorem c266 : (⟨R266, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a266_0
theorem a267_0 : Closes C0 J w267_0 b267_0 h267_0 := unit_shut u267_0 trivial
theorem c267 : (⟨R267, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a267_0
theorem a268_0 : Closes C0 J w268_0 b268_0 h268_0 := unit_shut u268_0 trivial
theorem a268_1 : Closes C0 J w268_1 b268_1 h268_1 := unit_shut u268_1 ⟨a268_0, trivial⟩
theorem c268 : (⟨R268, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a268_1
theorem a269_0 : Closes C0 J w269_0 b269_0 h269_0 := unit_shut u269_0 trivial
theorem c269 : (⟨R269, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a269_0
theorem a270_0 : Closes C0 J w270_0 b270_0 h270_0 := unit_shut u270_0 trivial
theorem c270 : (⟨R270, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a270_0
theorem a271_0 : Closes C0 J w271_0 b271_0 h271_0 := unit_shut u271_0 trivial
theorem c271 : (⟨R271, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a271_0
theorem a272_0 : Closes C0 J w272_0 b272_0 h272_0 := unit_shut u272_0 trivial
theorem c272 : (⟨R272, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a272_0
theorem a273_0 : Closes C0 J w273_0 b273_0 h273_0 := unit_shut u273_0 trivial
theorem a273_1 : Closes C0 J w273_1 b273_1 h273_1 := unit_shut u273_1 ⟨a273_0, trivial⟩
theorem a273_2 : Closes C0 J w273_2 b273_2 h273_2 := unit_shut u273_2 ⟨a273_1, trivial⟩
theorem c273 : (⟨R273, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a273_2
theorem a274_0 : Closes C0 J w274_0 b274_0 h274_0 := unit_shut u274_0 trivial
theorem c274 : (⟨R274, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a274_0
theorem a275_0 : Closes C0 J w275_0 b275_0 h275_0 := unit_shut u275_0 trivial
theorem a275_1 : Closes C0 J w275_1 b275_1 h275_1 := unit_shut u275_1 ⟨a275_0, trivial⟩
theorem c275 : (⟨R275, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a275_1
theorem a276_0 : Closes C0 J w276_0 b276_0 h276_0 := unit_shut u276_0 trivial
theorem c276 : (⟨R276, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a276_0
theorem a277_0 : Closes C0 J w277_0 b277_0 h277_0 := unit_shut u277_0 trivial
theorem c277 : (⟨R277, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a277_0
theorem a278_0 : Closes C0 J w278_0 b278_0 h278_0 := unit_shut u278_0 trivial
theorem c278 : (⟨R278, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a278_0
theorem a279_0 : Closes C0 J w279_0 b279_0 h279_0 := unit_shut u279_0 trivial
theorem a279_1 : Closes C0 J w279_1 b279_1 h279_1 := unit_shut u279_1 ⟨a279_0, trivial⟩
theorem c279 : (⟨R279, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a279_1
theorem a280_0 : Closes C0 J w280_0 b280_0 h280_0 := unit_shut u280_0 trivial
theorem c280 : (⟨R280, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a280_0
theorem a281_0 : Closes C0 J w281_0 b281_0 h281_0 := unit_shut u281_0 trivial
theorem c281 : (⟨R281, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a281_0
theorem a282_0 : Closes C0 J w282_0 b282_0 h282_0 := unit_shut u282_0 trivial
theorem c282 : (⟨R282, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a282_0
theorem a283_0 : Closes C0 J w283_0 b283_0 h283_0 := unit_shut u283_0 trivial
theorem c283 : (⟨R283, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a283_0
theorem a284_0 : Closes C0 J w284_0 b284_0 h284_0 := unit_shut u284_0 trivial
theorem c284 : (⟨R284, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a284_0
theorem a285_0 : Closes C0 J w285_0 b285_0 h285_0 := unit_shut u285_0 trivial
theorem c285 : (⟨R285, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a285_0
theorem a286_0 : Closes C0 J w286_0 b286_0 h286_0 := unit_shut u286_0 trivial
theorem a286_1 : Closes C0 J w286_1 b286_1 h286_1 := unit_shut u286_1 ⟨a286_0, trivial⟩
theorem a286_2 : Closes C0 J w286_2 b286_2 h286_2 := unit_shut u286_2 ⟨a286_1, trivial⟩
theorem c286 : (⟨R286, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a286_2
theorem a287_0 : Closes C0 J w287_0 b287_0 h287_0 := unit_shut u287_0 trivial
theorem c287 : (⟨R287, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a287_0
theorem a288_0 : Closes C0 J w288_0 b288_0 h288_0 := unit_shut u288_0 trivial
theorem c288 : (⟨R288, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a288_0
theorem a289_0 : Closes C0 J w289_0 b289_0 h289_0 := unit_shut u289_0 trivial
theorem c289 : (⟨R289, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a289_0
theorem a290_0 : Closes C0 J w290_0 b290_0 h290_0 := unit_shut u290_0 trivial
theorem a290_1 : Closes C0 J w290_1 b290_1 h290_1 := unit_shut u290_1 ⟨a290_0, trivial⟩
theorem a290_2 : Closes C0 J w290_2 b290_2 h290_2 := unit_shut u290_2 trivial
theorem a290_3 : Closes C0 J w290_3 b290_3 h290_3 := unit_shut u290_3 ⟨a290_1, a290_2, trivial⟩
theorem c290 : (⟨R290, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a290_3
theorem a291_0 : Closes C0 J w291_0 b291_0 h291_0 := unit_shut u291_0 trivial
theorem c291 : (⟨R291, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a291_0
theorem a292_0 : Closes C0 J w292_0 b292_0 h292_0 := unit_shut u292_0 trivial
theorem a292_1 : Closes C0 J w292_1 b292_1 h292_1 := unit_shut u292_1 ⟨a292_0, trivial⟩
theorem a292_2 : Closes C0 J w292_2 b292_2 h292_2 := unit_shut u292_2 ⟨a292_1, trivial⟩
theorem c292 : (⟨R292, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a292_2
theorem a293_0 : Closes C0 J w293_0 b293_0 h293_0 := unit_shut u293_0 trivial
theorem c293 : (⟨R293, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a293_0
theorem a294_0 : Closes C0 J w294_0 b294_0 h294_0 := unit_shut u294_0 trivial
theorem c294 : (⟨R294, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a294_0
theorem a295_0 : Closes C0 J w295_0 b295_0 h295_0 := unit_shut u295_0 trivial
theorem c295 : (⟨R295, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a295_0
theorem a296_0 : Closes C0 J w296_0 b296_0 h296_0 := unit_shut u296_0 trivial
theorem c296 : (⟨R296, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a296_0
theorem a297_0 : Closes C0 J w297_0 b297_0 h297_0 := unit_shut u297_0 trivial
theorem c297 : (⟨R297, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a297_0
theorem a298_0 : Closes C0 J w298_0 b298_0 h298_0 := unit_shut u298_0 trivial
theorem a298_1 : Closes C0 J w298_1 b298_1 h298_1 := unit_shut u298_1 ⟨a298_0, trivial⟩
theorem c298 : (⟨R298, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a298_1
theorem a299_0 : Closes C0 J w299_0 b299_0 h299_0 := unit_shut u299_0 trivial
theorem a299_1 : Closes C0 J w299_1 b299_1 h299_1 := unit_shut u299_1 ⟨a299_0, trivial⟩
theorem c299 : (⟨R299, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a299_1
theorem a300_0 : Closes C0 J w300_0 b300_0 h300_0 := unit_shut u300_0 trivial
theorem c300 : (⟨R300, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a300_0
theorem a301_0 : Closes C0 J w301_0 b301_0 h301_0 := unit_shut u301_0 trivial
theorem a301_1 : Closes C0 J w301_1 b301_1 h301_1 := unit_shut u301_1 ⟨a301_0, trivial⟩
theorem a301_2 : Closes C0 J w301_2 b301_2 h301_2 := unit_shut u301_2 ⟨a301_1, trivial⟩
theorem c301 : (⟨R301, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a301_2
theorem a302_0 : Closes C0 J w302_0 b302_0 h302_0 := unit_shut u302_0 trivial
theorem c302 : (⟨R302, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a302_0
theorem a303_0 : Closes C0 J w303_0 b303_0 h303_0 := unit_shut u303_0 trivial
theorem c303 : (⟨R303, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a303_0
theorem a304_0 : Closes C0 J w304_0 b304_0 h304_0 := unit_shut u304_0 trivial
theorem c304 : (⟨R304, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a304_0
theorem a305_0 : Closes C0 J w305_0 b305_0 h305_0 := unit_shut u305_0 trivial
theorem a305_1 : Closes C0 J w305_1 b305_1 h305_1 := unit_shut u305_1 ⟨a305_0, trivial⟩
theorem c305 : (⟨R305, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a305_1
theorem a306_0 : Closes C0 J w306_0 b306_0 h306_0 := unit_shut u306_0 trivial
theorem a306_1 : Closes C0 J w306_1 b306_1 h306_1 := unit_shut u306_1 ⟨a306_0, trivial⟩
theorem c306 : (⟨R306, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a306_1
theorem a307_0 : Closes C0 J w307_0 b307_0 h307_0 := unit_shut u307_0 trivial
theorem c307 : (⟨R307, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a307_0
theorem a308_0 : Closes C0 J w308_0 b308_0 h308_0 := unit_shut u308_0 trivial
theorem a308_1 : Closes C0 J w308_1 b308_1 h308_1 := unit_shut u308_1 ⟨a308_0, trivial⟩
theorem c308 : (⟨R308, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a308_1
theorem a309_0 : Closes C0 J w309_0 b309_0 h309_0 := unit_shut u309_0 trivial
theorem c309 : (⟨R309, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a309_0
theorem a310_0 : Closes C0 J w310_0 b310_0 h310_0 := unit_shut u310_0 trivial
theorem c310 : (⟨R310, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a310_0
theorem a311_0 : Closes C0 J w311_0 b311_0 h311_0 := unit_shut u311_0 trivial
theorem c311 : (⟨R311, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a311_0
theorem a312_0 : Closes C0 J w312_0 b312_0 h312_0 := unit_shut u312_0 trivial
theorem c312 : (⟨R312, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a312_0
theorem a313_0 : Closes C0 J w313_0 b313_0 h313_0 := unit_shut u313_0 trivial
theorem a313_1 : Closes C0 J w313_1 b313_1 h313_1 := unit_shut u313_1 trivial
theorem a313_2 : Closes C0 J w313_2 b313_2 h313_2 := unit_shut u313_2 ⟨a313_0, a313_1, trivial⟩
theorem a313_3 : Closes C0 J w313_3 b313_3 h313_3 := unit_shut u313_3 ⟨a313_2, trivial⟩
theorem c313 : (⟨R313, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a313_3
theorem a314_0 : Closes C0 J w314_0 b314_0 h314_0 := unit_shut u314_0 trivial
theorem c314 : (⟨R314, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a314_0
theorem a315_0 : Closes C0 J w315_0 b315_0 h315_0 := unit_shut u315_0 trivial
theorem c315 : (⟨R315, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a315_0
theorem a316_0 : Closes C0 J w316_0 b316_0 h316_0 := unit_shut u316_0 trivial
theorem c316 : (⟨R316, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a316_0
theorem a317_0 : Closes C0 J w317_0 b317_0 h317_0 := unit_shut u317_0 trivial
theorem a317_1 : Closes C0 J w317_1 b317_1 h317_1 := unit_shut u317_1 trivial
theorem a317_2 : Closes C0 J w317_2 b317_2 h317_2 := unit_shut u317_2 trivial
theorem a317_3 : Closes C0 J w317_3 b317_3 h317_3 := unit_shut u317_3 trivial
theorem a317_4 : Closes C0 J w317_4 b317_4 h317_4 := unit_shut u317_4 ⟨a317_0, a317_1, a317_2, a317_3, trivial⟩
theorem a317_5 : Closes C0 J w317_5 b317_5 h317_5 := unit_shut u317_5 ⟨a317_4, trivial⟩
theorem c317 : (⟨R317, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a317_5
theorem a318_0 : Closes C0 J w318_0 b318_0 h318_0 := unit_shut u318_0 trivial
theorem c318 : (⟨R318, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a318_0
theorem a319_0 : Closes C0 J w319_0 b319_0 h319_0 := unit_shut u319_0 trivial
theorem c319 : (⟨R319, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a319_0
theorem a320_0 : Closes C0 J w320_0 b320_0 h320_0 := unit_shut u320_0 trivial
theorem c320 : (⟨R320, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a320_0
theorem a321_0 : Closes C0 J w321_0 b321_0 h321_0 := unit_shut u321_0 trivial
theorem c321 : (⟨R321, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a321_0
theorem a322_0 : Closes C0 J w322_0 b322_0 h322_0 := unit_shut u322_0 trivial
theorem c322 : (⟨R322, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a322_0
theorem a323_0 : Closes C0 J w323_0 b323_0 h323_0 := unit_shut u323_0 trivial
theorem a323_1 : Closes C0 J w323_1 b323_1 h323_1 := unit_shut u323_1 ⟨a323_0, trivial⟩
theorem a323_2 : Closes C0 J w323_2 b323_2 h323_2 := unit_shut u323_2 trivial
theorem a323_3 : Closes C0 J w323_3 b323_3 h323_3 := unit_shut u323_3 ⟨a323_1, a323_2, trivial⟩
theorem c323 : (⟨R323, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a323_3
theorem a324_0 : Closes C0 J w324_0 b324_0 h324_0 := unit_shut u324_0 trivial
theorem c324 : (⟨R324, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a324_0
theorem a325_0 : Closes C0 J w325_0 b325_0 h325_0 := unit_shut u325_0 trivial
theorem a325_1 : Closes C0 J w325_1 b325_1 h325_1 := unit_shut u325_1 trivial
theorem a325_2 : Closes C0 J w325_2 b325_2 h325_2 := unit_shut u325_2 ⟨a325_0, a325_1, trivial⟩
theorem a325_3 : Closes C0 J w325_3 b325_3 h325_3 := unit_shut u325_3 ⟨a325_2, trivial⟩
theorem c325 : (⟨R325, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a325_3
theorem a326_0 : Closes C0 J w326_0 b326_0 h326_0 := unit_shut u326_0 trivial
theorem c326 : (⟨R326, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a326_0
theorem a327_0 : Closes C0 J w327_0 b327_0 h327_0 := unit_shut u327_0 trivial
theorem c327 : (⟨R327, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a327_0
theorem a328_0 : Closes C0 J w328_0 b328_0 h328_0 := unit_shut u328_0 trivial
theorem a328_1 : Closes C0 J w328_1 b328_1 h328_1 := unit_shut u328_1 trivial
theorem a328_2 : Closes C0 J w328_2 b328_2 h328_2 := unit_shut u328_2 ⟨a328_0, a328_1, trivial⟩
theorem a328_3 : Closes C0 J w328_3 b328_3 h328_3 := unit_shut u328_3 trivial
theorem a328_4 : Closes C0 J w328_4 b328_4 h328_4 := unit_shut u328_4 ⟨a328_2, a328_3, trivial⟩
theorem c328 : (⟨R328, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a328_4
theorem a329_0 : Closes C0 J w329_0 b329_0 h329_0 := unit_shut u329_0 trivial
theorem c329 : (⟨R329, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a329_0
theorem a330_0 : Closes C0 J w330_0 b330_0 h330_0 := unit_shut u330_0 trivial
theorem a330_1 : Closes C0 J w330_1 b330_1 h330_1 := unit_shut u330_1 ⟨a330_0, trivial⟩
theorem a330_2 : Closes C0 J w330_2 b330_2 h330_2 := unit_shut u330_2 ⟨a330_1, trivial⟩
theorem c330 : (⟨R330, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a330_2
theorem a331_0 : Closes C0 J w331_0 b331_0 h331_0 := unit_shut u331_0 trivial
theorem c331 : (⟨R331, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a331_0
theorem a332_0 : Closes C0 J w332_0 b332_0 h332_0 := unit_shut u332_0 trivial
theorem c332 : (⟨R332, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a332_0
theorem a333_0 : Closes C0 J w333_0 b333_0 h333_0 := unit_shut u333_0 trivial
theorem c333 : (⟨R333, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a333_0
theorem a334_0 : Closes C0 J w334_0 b334_0 h334_0 := unit_shut u334_0 trivial
theorem c334 : (⟨R334, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a334_0
theorem a335_0 : Closes C0 J w335_0 b335_0 h335_0 := unit_shut u335_0 trivial
theorem c335 : (⟨R335, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a335_0
theorem a336_0 : Closes C0 J w336_0 b336_0 h336_0 := unit_shut u336_0 trivial
theorem c336 : (⟨R336, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a336_0
theorem a337_0 : Closes C0 J w337_0 b337_0 h337_0 := unit_shut u337_0 trivial
theorem c337 : (⟨R337, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a337_0
theorem a338_0 : Closes C0 J w338_0 b338_0 h338_0 := unit_shut u338_0 trivial
theorem c338 : (⟨R338, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a338_0
theorem a339_0 : Closes C0 J w339_0 b339_0 h339_0 := unit_shut u339_0 trivial
theorem c339 : (⟨R339, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a339_0
theorem a340_0 : Closes C0 J w340_0 b340_0 h340_0 := unit_shut u340_0 trivial
theorem c340 : (⟨R340, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a340_0
theorem a341_0 : Closes C0 J w341_0 b341_0 h341_0 := unit_shut u341_0 trivial
theorem a341_1 : Closes C0 J w341_1 b341_1 h341_1 := unit_shut u341_1 trivial
theorem a341_2 : Closes C0 J w341_2 b341_2 h341_2 := unit_shut u341_2 ⟨a341_0, a341_1, trivial⟩
theorem a341_3 : Closes C0 J w341_3 b341_3 h341_3 := unit_shut u341_3 ⟨a341_2, trivial⟩
theorem c341 : (⟨R341, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a341_3
theorem a342_0 : Closes C0 J w342_0 b342_0 h342_0 := unit_shut u342_0 trivial
theorem a342_1 : Closes C0 J w342_1 b342_1 h342_1 := unit_shut u342_1 ⟨a342_0, trivial⟩
theorem a342_2 : Closes C0 J w342_2 b342_2 h342_2 := unit_shut u342_2 ⟨a342_1, trivial⟩
theorem c342 : (⟨R342, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a342_2
theorem a343_0 : Closes C0 J w343_0 b343_0 h343_0 := unit_shut u343_0 trivial
theorem c343 : (⟨R343, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a343_0
theorem a344_0 : Closes C0 J w344_0 b344_0 h344_0 := unit_shut u344_0 trivial
theorem a344_1 : Closes C0 J w344_1 b344_1 h344_1 := unit_shut u344_1 trivial
theorem a344_2 : Closes C0 J w344_2 b344_2 h344_2 := unit_shut u344_2 ⟨a344_0, a344_1, trivial⟩
theorem c344 : (⟨R344, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a344_2
theorem a345_0 : Closes C0 J w345_0 b345_0 h345_0 := unit_shut u345_0 trivial
theorem c345 : (⟨R345, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a345_0
theorem a346_0 : Closes C0 J w346_0 b346_0 h346_0 := unit_shut u346_0 trivial
theorem c346 : (⟨R346, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a346_0
theorem a347_0 : Closes C0 J w347_0 b347_0 h347_0 := unit_shut u347_0 trivial
theorem c347 : (⟨R347, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a347_0
theorem a348_0 : Closes C0 J w348_0 b348_0 h348_0 := unit_shut u348_0 trivial
theorem a348_1 : Closes C0 J w348_1 b348_1 h348_1 := unit_shut u348_1 ⟨a348_0, trivial⟩
theorem a348_2 : Closes C0 J w348_2 b348_2 h348_2 := unit_shut u348_2 trivial
theorem a348_3 : Closes C0 J w348_3 b348_3 h348_3 := unit_shut u348_3 ⟨a348_1, a348_2, trivial⟩
theorem c348 : (⟨R348, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a348_3
theorem a349_0 : Closes C0 J w349_0 b349_0 h349_0 := unit_shut u349_0 trivial
theorem a349_1 : Closes C0 J w349_1 b349_1 h349_1 := unit_shut u349_1 trivial
theorem a349_2 : Closes C0 J w349_2 b349_2 h349_2 := unit_shut u349_2 ⟨a349_0, a349_1, trivial⟩
theorem c349 : (⟨R349, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a349_2
theorem a350_0 : Closes C0 J w350_0 b350_0 h350_0 := unit_shut u350_0 trivial
theorem c350 : (⟨R350, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a350_0
theorem a351_0 : Closes C0 J w351_0 b351_0 h351_0 := unit_shut u351_0 trivial
theorem a351_1 : Closes C0 J w351_1 b351_1 h351_1 := unit_shut u351_1 ⟨a351_0, trivial⟩
theorem a351_2 : Closes C0 J w351_2 b351_2 h351_2 := unit_shut u351_2 ⟨a351_1, trivial⟩
theorem c351 : (⟨R351, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a351_2
theorem a352_0 : Closes C0 J w352_0 b352_0 h352_0 := unit_shut u352_0 trivial
theorem c352 : (⟨R352, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a352_0
theorem a353_0 : Closes C0 J w353_0 b353_0 h353_0 := unit_shut u353_0 trivial
theorem c353 : (⟨R353, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a353_0
theorem a354_0 : Closes C0 J w354_0 b354_0 h354_0 := unit_shut u354_0 trivial
theorem c354 : (⟨R354, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a354_0
theorem a355_0 : Closes C0 J w355_0 b355_0 h355_0 := unit_shut u355_0 trivial
theorem c355 : (⟨R355, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a355_0
theorem a356_0 : Closes C0 J w356_0 b356_0 h356_0 := unit_shut u356_0 trivial
theorem c356 : (⟨R356, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a356_0
theorem a357_0 : Closes C0 J w357_0 b357_0 h357_0 := unit_shut u357_0 trivial
theorem c357 : (⟨R357, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a357_0
theorem a358_0 : Closes C0 J w358_0 b358_0 h358_0 := unit_shut u358_0 trivial
theorem c358 : (⟨R358, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a358_0
theorem a359_0 : Closes C0 J w359_0 b359_0 h359_0 := unit_shut u359_0 trivial
theorem a359_1 : Closes C0 J w359_1 b359_1 h359_1 := unit_shut u359_1 trivial
theorem a359_2 : Closes C0 J w359_2 b359_2 h359_2 := unit_shut u359_2 ⟨a359_0, a359_1, trivial⟩
theorem c359 : (⟨R359, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a359_2
theorem a360_0 : Closes C0 J w360_0 b360_0 h360_0 := unit_shut u360_0 trivial
theorem a360_1 : Closes C0 J w360_1 b360_1 h360_1 := unit_shut u360_1 ⟨a360_0, trivial⟩
theorem c360 : (⟨R360, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a360_1
theorem a361_0 : Closes C0 J w361_0 b361_0 h361_0 := unit_shut u361_0 trivial
theorem c361 : (⟨R361, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a361_0
theorem a362_0 : Closes C0 J w362_0 b362_0 h362_0 := unit_shut u362_0 trivial
theorem a362_1 : Closes C0 J w362_1 b362_1 h362_1 := unit_shut u362_1 ⟨a362_0, trivial⟩
theorem c362 : (⟨R362, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a362_1
theorem a363_0 : Closes C0 J w363_0 b363_0 h363_0 := unit_shut u363_0 trivial
theorem a363_1 : Closes C0 J w363_1 b363_1 h363_1 := unit_shut u363_1 ⟨a363_0, trivial⟩
theorem c363 : (⟨R363, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a363_1
theorem a364_0 : Closes C0 J w364_0 b364_0 h364_0 := unit_shut u364_0 trivial
theorem c364 : (⟨R364, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a364_0
theorem a365_0 : Closes C0 J w365_0 b365_0 h365_0 := unit_shut u365_0 trivial
theorem c365 : (⟨R365, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a365_0
theorem a366_0 : Closes C0 J w366_0 b366_0 h366_0 := unit_shut u366_0 trivial
theorem c366 : (⟨R366, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a366_0
theorem a367_0 : Closes C0 J w367_0 b367_0 h367_0 := unit_shut u367_0 trivial
theorem a367_1 : Closes C0 J w367_1 b367_1 h367_1 := unit_shut u367_1 ⟨a367_0, trivial⟩
theorem c367 : (⟨R367, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a367_1
theorem a368_0 : Closes C0 J w368_0 b368_0 h368_0 := unit_shut u368_0 trivial
theorem c368 : (⟨R368, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a368_0
theorem a369_0 : Closes C0 J w369_0 b369_0 h369_0 := unit_shut u369_0 trivial
theorem c369 : (⟨R369, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a369_0
theorem a370_0 : Closes C0 J w370_0 b370_0 h370_0 := unit_shut u370_0 trivial
theorem c370 : (⟨R370, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a370_0
theorem a371_0 : Closes C0 J w371_0 b371_0 h371_0 := unit_shut u371_0 trivial
theorem c371 : (⟨R371, C0⟩ : Stage).Closed J N := closed_shut (encR_ok e0 rfl (by decide +kernel)) h28 a371_0
noncomputable def Q0 : List (List ℕ) := [R0, R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R31, R32, R33, R34, R35, R36, R37, R38, R39, R40, R41, R42, R43, R44, R45, R46, R47, R48, R49]
theorem q0 : Shuts J N C0 Q0 := .cons c0 (.cons c1 (.cons c2 (.cons c3 (.cons c4 (.cons c5 (.cons c6 (.cons c7 (.cons c8 (.cons c9 (.cons c10 (.cons c11 (.cons c12 (.cons c13 (.cons c14 (.cons c15 (.cons c16 (.cons c17 (.cons c18 (.cons c19 (.cons c20 (.cons c21 (.cons c22 (.cons c23 (.cons c24 (.cons c25 (.cons c26 (.cons c27 (.cons c28 (.cons c29 (.cons c30 (.cons c31 (.cons c32 (.cons c33 (.cons c34 (.cons c35 (.cons c36 (.cons c37 (.cons c38 (.cons c39 (.cons c40 (.cons c41 (.cons c42 (.cons c43 (.cons c44 (.cons c45 (.cons c46 (.cons c47 (.cons c48 (.cons c49 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q1 : List (List ℕ) := [R50, R51, R52, R53, R54, R55, R56, R57, R58, R59, R60, R61, R62, R63, R64, R65, R66, R67, R68, R69, R70, R71, R72, R73, R74, R75, R76, R77, R78, R79, R80, R81, R82, R83, R84, R85, R86, R87, R88, R89, R90, R91, R92, R93, R94, R95, R96, R97, R98, R99]
theorem q1 : Shuts J N C0 Q1 := .cons c50 (.cons c51 (.cons c52 (.cons c53 (.cons c54 (.cons c55 (.cons c56 (.cons c57 (.cons c58 (.cons c59 (.cons c60 (.cons c61 (.cons c62 (.cons c63 (.cons c64 (.cons c65 (.cons c66 (.cons c67 (.cons c68 (.cons c69 (.cons c70 (.cons c71 (.cons c72 (.cons c73 (.cons c74 (.cons c75 (.cons c76 (.cons c77 (.cons c78 (.cons c79 (.cons c80 (.cons c81 (.cons c82 (.cons c83 (.cons c84 (.cons c85 (.cons c86 (.cons c87 (.cons c88 (.cons c89 (.cons c90 (.cons c91 (.cons c92 (.cons c93 (.cons c94 (.cons c95 (.cons c96 (.cons c97 (.cons c98 (.cons c99 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q2 : List (List ℕ) := [R100, R101, R102, R103, R104, R105, R106, R107, R108, R109, R110, R111, R112, R113, R114, R115, R116, R117, R118, R119, R120, R121, R122, R123, R124, R125, R126, R127, R128, R129, R130, R131, R132, R133, R134, R135, R136, R137, R138, R139, R140, R141, R142, R143, R144, R145, R146, R147, R148, R149]
theorem q2 : Shuts J N C0 Q2 := .cons c100 (.cons c101 (.cons c102 (.cons c103 (.cons c104 (.cons c105 (.cons c106 (.cons c107 (.cons c108 (.cons c109 (.cons c110 (.cons c111 (.cons c112 (.cons c113 (.cons c114 (.cons c115 (.cons c116 (.cons c117 (.cons c118 (.cons c119 (.cons c120 (.cons c121 (.cons c122 (.cons c123 (.cons c124 (.cons c125 (.cons c126 (.cons c127 (.cons c128 (.cons c129 (.cons c130 (.cons c131 (.cons c132 (.cons c133 (.cons c134 (.cons c135 (.cons c136 (.cons c137 (.cons c138 (.cons c139 (.cons c140 (.cons c141 (.cons c142 (.cons c143 (.cons c144 (.cons c145 (.cons c146 (.cons c147 (.cons c148 (.cons c149 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q3 : List (List ℕ) := [R150, R151, R152, R153, R154, R155, R156, R157, R158, R159, R160, R161, R162, R163, R164, R165, R166, R167, R168, R169, R170, R171, R172, R173, R174, R175, R176, R177, R178, R179, R180, R181, R182, R183, R184, R185, R186, R187, R188, R189, R190, R191, R192, R193, R194, R195, R196, R197, R198, R199]
theorem q3 : Shuts J N C0 Q3 := .cons c150 (.cons c151 (.cons c152 (.cons c153 (.cons c154 (.cons c155 (.cons c156 (.cons c157 (.cons c158 (.cons c159 (.cons c160 (.cons c161 (.cons c162 (.cons c163 (.cons c164 (.cons c165 (.cons c166 (.cons c167 (.cons c168 (.cons c169 (.cons c170 (.cons c171 (.cons c172 (.cons c173 (.cons c174 (.cons c175 (.cons c176 (.cons c177 (.cons c178 (.cons c179 (.cons c180 (.cons c181 (.cons c182 (.cons c183 (.cons c184 (.cons c185 (.cons c186 (.cons c187 (.cons c188 (.cons c189 (.cons c190 (.cons c191 (.cons c192 (.cons c193 (.cons c194 (.cons c195 (.cons c196 (.cons c197 (.cons c198 (.cons c199 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q4 : List (List ℕ) := [R200, R201, R202, R203, R204, R205, R206, R207, R208, R209, R210, R211, R212, R213, R214, R215, R216, R217, R218, R219, R220, R221, R222, R223, R224, R225, R226, R227, R228, R229, R230, R231, R232, R233, R234, R235, R236, R237, R238, R239, R240, R241, R242, R243, R244, R245, R246, R247, R248, R249]
theorem q4 : Shuts J N C0 Q4 := .cons c200 (.cons c201 (.cons c202 (.cons c203 (.cons c204 (.cons c205 (.cons c206 (.cons c207 (.cons c208 (.cons c209 (.cons c210 (.cons c211 (.cons c212 (.cons c213 (.cons c214 (.cons c215 (.cons c216 (.cons c217 (.cons c218 (.cons c219 (.cons c220 (.cons c221 (.cons c222 (.cons c223 (.cons c224 (.cons c225 (.cons c226 (.cons c227 (.cons c228 (.cons c229 (.cons c230 (.cons c231 (.cons c232 (.cons c233 (.cons c234 (.cons c235 (.cons c236 (.cons c237 (.cons c238 (.cons c239 (.cons c240 (.cons c241 (.cons c242 (.cons c243 (.cons c244 (.cons c245 (.cons c246 (.cons c247 (.cons c248 (.cons c249 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q5 : List (List ℕ) := [R250, R251, R252, R253, R254, R255, R256, R257, R258, R259, R260, R261, R262, R263, R264, R265, R266, R267, R268, R269, R270, R271, R272, R273, R274, R275, R276, R277, R278, R279, R280, R281, R282, R283, R284, R285, R286, R287, R288, R289, R290, R291, R292, R293, R294, R295, R296, R297, R298, R299]
theorem q5 : Shuts J N C0 Q5 := .cons c250 (.cons c251 (.cons c252 (.cons c253 (.cons c254 (.cons c255 (.cons c256 (.cons c257 (.cons c258 (.cons c259 (.cons c260 (.cons c261 (.cons c262 (.cons c263 (.cons c264 (.cons c265 (.cons c266 (.cons c267 (.cons c268 (.cons c269 (.cons c270 (.cons c271 (.cons c272 (.cons c273 (.cons c274 (.cons c275 (.cons c276 (.cons c277 (.cons c278 (.cons c279 (.cons c280 (.cons c281 (.cons c282 (.cons c283 (.cons c284 (.cons c285 (.cons c286 (.cons c287 (.cons c288 (.cons c289 (.cons c290 (.cons c291 (.cons c292 (.cons c293 (.cons c294 (.cons c295 (.cons c296 (.cons c297 (.cons c298 (.cons c299 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q6 : List (List ℕ) := [R300, R301, R302, R303, R304, R305, R306, R307, R308, R309, R310, R311, R312, R313, R314, R315, R316, R317, R318, R319, R320, R321, R322, R323, R324, R325, R326, R327, R328, R329, R330, R331, R332, R333, R334, R335, R336, R337, R338, R339, R340, R341, R342, R343, R344, R345, R346, R347, R348, R349]
theorem q6 : Shuts J N C0 Q6 := .cons c300 (.cons c301 (.cons c302 (.cons c303 (.cons c304 (.cons c305 (.cons c306 (.cons c307 (.cons c308 (.cons c309 (.cons c310 (.cons c311 (.cons c312 (.cons c313 (.cons c314 (.cons c315 (.cons c316 (.cons c317 (.cons c318 (.cons c319 (.cons c320 (.cons c321 (.cons c322 (.cons c323 (.cons c324 (.cons c325 (.cons c326 (.cons c327 (.cons c328 (.cons c329 (.cons c330 (.cons c331 (.cons c332 (.cons c333 (.cons c334 (.cons c335 (.cons c336 (.cons c337 (.cons c338 (.cons c339 (.cons c340 (.cons c341 (.cons c342 (.cons c343 (.cons c344 (.cons c345 (.cons c346 (.cons c347 (.cons c348 (.cons c349 (.nil))))))))))))))))))))))))))))))))))))))))))))))))))
noncomputable def Q7 : List (List ℕ) := [R350, R351, R352, R353, R354, R355, R356, R357, R358, R359, R360, R361, R362, R363, R364, R365, R366, R367, R368, R369, R370, R371]
theorem q7 : Shuts J N C0 Q7 := .cons c350 (.cons c351 (.cons c352 (.cons c353 (.cons c354 (.cons c355 (.cons c356 (.cons c357 (.cons c358 (.cons c359 (.cons c360 (.cons c361 (.cons c362 (.cons c363 (.cons c364 (.cons c365 (.cons c366 (.cons c367 (.cons c368 (.cons c369 (.cons c370 (.cons c371 (.nil))))))))))))))))))))))
theorem search0 : Search J C00 N :=
  roots_ok (rh := 7) (R := Q0 ++ (Q1 ++ (Q2 ++ (Q3 ++ (Q4 ++ (Q5 ++ (Q6 ++ (Q7)))))))) tabOk_C00 (q0.append (q1.append (q2.append (q3.append (q4.append (q5.append (q6.append q7)))))))
    (by decide +kernel) (by norm_num) (by norm_num) (by decide)
theorem search : Search (orJ (sumJ D) (orJ (nineJ noH) (hullJ HH nH))) C00 N := search0.blk
/-- **The hull of a minimizer of this class is one of the hulls of the list.** -/
theorem among (h07 : Known) : Among HH nH 2 2 := search_zero h07 search good rfl rfl none9_noH

end T23.Gen.C22
#print axioms T23.Gen.C22.among
