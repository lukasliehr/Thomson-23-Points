import T23.ClassGlue
import T23.GenC11
import T23.HullCert9K11
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPT1X
import T23.HullCertPW3X
import T23.HullCertPW4X
import T23.HcO8
import T23.HcO11
import T23.HcO18
import T23.HcO28
import T23.HcO29
import T23.HcO30
import T23.HcO31
import T23.HcO33
import T23.HcO35
import T23.HcO42
import T23.HcO47
import T23.HcO54
import T23.HcO61
import T23.HcO62
import T23.HcO64
import T23.HcO65
import T23.HcO68
import T23.HcO72
import T23.HcO74
import T23.HcO81
import T23.HcO82
import T23.HcO88
import T23.HcO93
import T23.HcO98
import T23.HcO99
import T23.HcO101
import T23.HcO102
import T23.HcO104
import T23.HcO114
import T23.HcO115
import T23.HcO119
import T23.HcO121
import T23.HcO124
import T23.HcO162
import T23.HcO164
import T23.HcO166
import T23.HcO171
import T23.HcO229
import T23.HcO234
import T23.HcO264
import T23.HcO267
import T23.HcO269
import T23.HcO354
import T23.HcO409
import T23.HcO425

/-! # The searched class 11: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 1723 by tables with nine labels, 674 by priced certificates, 45 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD11
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H8.R.adj, Hc.H11.R.adj, Hc.H18.R.adj, Hc.H28.R.adj, Hc.H29.R.adj, Hc.H30.R.adj, Hc.H31.R.adj, Hc.H33.R.adj, Hc.H35.R.adj, Hc.H42.R.adj, Hc.H47.R.adj, Hc.H54.R.adj, Hc.H61.R.adj, Hc.H62.R.adj, Hc.H64.R.adj, Hc.H65.R.adj, Hc.H68.R.adj, Hc.H72.R.adj, Hc.H74.R.adj, Hc.H81.R.adj, Hc.H82.R.adj, Hc.H88.R.adj, Hc.H93.R.adj, Hc.H98.R.adj, Hc.H99.R.adj, Hc.H101.R.adj, Hc.H102.R.adj, Hc.H104.R.adj, Hc.H114.R.adj, Hc.H115.R.adj, Hc.H119.R.adj, Hc.H121.R.adj, Hc.H124.R.adj, Hc.H162.R.adj, Hc.H164.R.adj, Hc.H166.R.adj, Hc.H171.R.adj, Hc.H229.R.adj, Hc.H234.R.adj, Hc.H264.R.adj, Hc.H267.R.adj, Hc.H269.R.adj, Hc.H354.R.adj, Hc.H409.R.adj, Hc.H425.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C11.HH 2442 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K11.G) (bits HC1.PD5a.L11)) (bits HC1.PS1.L11)) (bits HC1.PS2.L11)) (bits HC1.PT1.L11)) (bits HC1.PW3.L11)) (bits HC1.PW4.L11)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K11.nine h07) (NoSet.list (HC1.PD5a.all11 h07))) (NoSet.list (HC1.PS1.all11 h07))) (NoSet.list (HC1.PS2.all11 h07))) (NoSet.list (HC1.PT1.all11 h07))) (NoSet.list (HC1.PW3.all11 h07))) (NoSet.list (HC1.PW4.all11 h07))
theorem d0 (h07 : Known) : ∀ i < 2442, RowOr FL (hullAt Gen.C11.HH i) :=
  blkDone (no0 h07) (L := [(1725, Hc.H114.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1726, Hc.H115.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1902, Hc.H409.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1905, Hc.H264.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1908, Hc.H33.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1911, Hc.H35.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1918, Hc.H119.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1931, Hc.H65.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1941, Hc.H82.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1967, Hc.H425.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1972, Hc.H354.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1974, Hc.H28.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1979, Hc.H29.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (1980, Hc.H72.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2110, Hc.H124.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2112, Hc.H121.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2139, Hc.H229.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2301, Hc.H81.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 13, 20, 19, 18, 17, 16, 15, 14, 21, 23, 22]), (2303, Hc.H166.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2304, Hc.H101.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 13, 20, 19, 18, 17, 16, 15, 14, 22, 21, 23]), (2328, Hc.H88.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2329, Hc.H102.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2331, Hc.H171.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2337, Hc.H18.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2342, Hc.H99.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2343, Hc.H68.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2344, Hc.H62.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2367, Hc.H104.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2368, Hc.H31.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2369, Hc.H98.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2370, Hc.H47.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2371, Hc.H54.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2395, Hc.H61.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2398, Hc.H269.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2400, Hc.H267.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2402, Hc.H30.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2403, Hc.H42.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 14, 13, 20, 19, 18, 17, 16, 15, 21, 22, 23]), (2405, Hc.H74.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2421, Hc.H164.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2422, Hc.H162.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2423, Hc.H234.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2425, Hc.H93.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2426, Hc.H8.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (2427, Hc.H11.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 14, 13, 21, 20, 19, 18, 17, 16, 15, 22, 23]), (2429, Hc.H64.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 11** -/
theorem done (h07 : Known) : Done FL fun x y => x = 1 ∧ y = 1 := (Gen.C11.among h07).done h07 (d0 h07)
end T23.ClassD11
#print axioms T23.ClassD11.done
