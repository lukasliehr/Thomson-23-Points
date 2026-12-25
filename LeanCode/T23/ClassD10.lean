import T23.ClassGlue
import T23.GenC10
import T23.HullCert9K10
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPS3X
import T23.HullCertPS4X
import T23.HullCertPS5X
import T23.HullCertPT1X
import T23.HcO7
import T23.HcO10
import T23.HcO12
import T23.HcO13
import T23.HcO14
import T23.HcO17
import T23.HcO20
import T23.HcO26
import T23.HcO27
import T23.HcO53
import T23.HcO55
import T23.HcO56
import T23.HcO58
import T23.HcO60
import T23.HcO71
import T23.HcO76
import T23.HcO78
import T23.HcO85
import T23.HcO90
import T23.HcO97
import T23.HcO103
import T23.HcO110
import T23.HcO113
import T23.HcO116

/-! # The searched class 10: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 129 by tables with nine labels, 125 by priced certificates, 24 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD10
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H7.R.adj, Hc.H10.R.adj, Hc.H12.R.adj, Hc.H13.R.adj, Hc.H14.R.adj, Hc.H17.R.adj, Hc.H20.R.adj, Hc.H26.R.adj, Hc.H27.R.adj, Hc.H53.R.adj, Hc.H55.R.adj, Hc.H56.R.adj, Hc.H58.R.adj, Hc.H60.R.adj, Hc.H71.R.adj, Hc.H76.R.adj, Hc.H78.R.adj, Hc.H85.R.adj, Hc.H90.R.adj, Hc.H97.R.adj, Hc.H103.R.adj, Hc.H110.R.adj, Hc.H113.R.adj, Hc.H116.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C10.HH 278 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K10.G) (bits HC1.PD5a.L10)) (bits HC1.PS1.L10)) (bits HC1.PS2.L10)) (bits HC1.PS3.L10)) (bits HC1.PS4.L10)) (bits HC1.PS5.L10)) (bits HC1.PT1.L10)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K10.nine h07) (NoSet.list (HC1.PD5a.all10 h07))) (NoSet.list (HC1.PS1.all10 h07))) (NoSet.list (HC1.PS2.all10 h07))) (NoSet.list (HC1.PS3.all10 h07))) (NoSet.list (HC1.PS4.all10 h07))) (NoSet.list (HC1.PS5.all10 h07))) (NoSet.list (HC1.PT1.all10 h07))
theorem d0 (h07 : Known) : ∀ i < 278, RowOr FL (hullAt Gen.C10.HH i) :=
  blkDone (no0 h07) (L := [(215, Hc.H116.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (217, Hc.H76.R.adj, [1, 2, 5, 4, 3, 8, 7, 6, 13, 12, 11, 10, 9, 15, 14, 20, 19, 18, 17, 16, 21, 23, 22]), (225, Hc.H26.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (226, Hc.H56.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (228, Hc.H10.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (232, Hc.H12.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (234, Hc.H7.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 13, 19, 18, 17, 16, 15, 14, 20, 23, 22, 21]), (235, Hc.H60.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (236, Hc.H17.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (239, Hc.H53.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (247, Hc.H55.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (248, Hc.H20.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (249, Hc.H14.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (254, Hc.H27.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (256, Hc.H97.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (258, Hc.H85.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (260, Hc.H90.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (262, Hc.H13.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (263, Hc.H113.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (264, Hc.H78.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (266, Hc.H103.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (271, Hc.H110.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 13, 20, 19, 18, 17, 16, 15, 14, 21, 23, 22]), (274, Hc.H71.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (275, Hc.H58.R.adj, [1, 3, 2, 5, 4, 10, 9, 8, 7, 6, 13, 12, 11, 18, 17, 16, 15, 14, 22, 21, 20, 19, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 10** -/
theorem done (h07 : Known) : Done FL fun x y => x = 1 ∧ y = 0 := (Gen.C10.among h07).done h07 (d0 h07)
end T23.ClassD10
#print axioms T23.ClassD10.done
