import T23.ClassGlue
import T23.GenC00
import T23.HullCert9K00
import T23.HullCertPD5aX
import T23.HullCertPD5bX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPS3X
import T23.HcO1
import T23.HcO2
import T23.HcO3
import T23.HcO4
import T23.HcO5
import T23.HcO6
import T23.HcO9
import T23.HcO15
import T23.HcO16
import T23.HcO21
import T23.HcO22
import T23.HcO38
import T23.HcO41
import T23.HcO49
import T23.HcO52
import T23.HcO83
import T23.HcO91
import T23.HcO100
import T23.HcO188
import T23.HcO206
import T23.RefStatement

/-! # The searched class 00: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 2 by tables with nine labels, 22 by priced certificates, 21 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD00
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Ref.refRow, Hc.H1.R.adj, Hc.H2.R.adj, Hc.H3.R.adj, Hc.H4.R.adj, Hc.H5.R.adj, Hc.H6.R.adj, Hc.H9.R.adj, Hc.H15.R.adj, Hc.H16.R.adj, Hc.H21.R.adj, Hc.H22.R.adj, Hc.H38.R.adj, Hc.H41.R.adj, Hc.H49.R.adj, Hc.H52.R.adj, Hc.H83.R.adj, Hc.H91.R.adj, Hc.H100.R.adj, Hc.H188.R.adj, Hc.H206.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C00.HH 45 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K00.G) (bits HC1.PD5a.L00)) (bits HC1.PD5b.L00)) (bits HC1.PS1.L00)) (bits HC1.PS2.L00)) (bits HC1.PS3.L00)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K00.nine h07) (NoSet.list (HC1.PD5a.all00 h07))) (NoSet.list (HC1.PD5b.all00 h07))) (NoSet.list (HC1.PS1.all00 h07))) (NoSet.list (HC1.PS2.all00 h07))) (NoSet.list (HC1.PS3.all00 h07))
theorem d0 (h07 : Known) : ∀ i < 45, RowOr FL (hullAt Gen.C00.HH i) :=
  blkDone (no0 h07) (L := [(13, Hc.H41.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (15, Hc.H206.R.adj, [3, 2, 1, 4, 9, 8, 7, 6, 5, 10, 17, 16, 15, 14, 13, 12, 11, 18, 22, 21, 20, 19, 23]), (16, Hc.H188.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (18, Hc.H38.R.adj, [3, 2, 1, 4, 9, 8, 7, 6, 5, 10, 17, 16, 15, 14, 13, 12, 11, 18, 22, 21, 20, 19, 23]), (19, Hc.H52.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (20, Hc.H5.R.adj, [1, 4, 3, 2, 6, 5, 10, 9, 8, 7, 13, 12, 11, 18, 17, 16, 15, 14, 20, 19, 21, 23, 22]), (23, Hc.H100.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (24, Hc.H83.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (28, Hc.H91.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (30, Hc.H49.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (31, Hc.H4.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (32, Hc.H1.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (33, Hc.H16.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (34, Hc.H6.R.adj, [1, 3, 2, 6, 5, 4, 9, 8, 7, 13, 12, 11, 10, 17, 16, 15, 14, 20, 19, 18, 23, 22, 21]), (35, Hc.H15.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (38, Hc.H3.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (39, Hc.H2.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (40, Hc.H21.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (42, Hc.H22.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (43, Hc.H9.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (44, Ref.refRow, [4, 7, 9, 21, 18, 13, 3, 6, 17, 15, 11, 20, 1, 2, 16, 22, 19, 12, 8, 5, 23, 14, 10])]) (by decide +kernel) (by decide +kernel)
/-- **The class 00** -/
theorem done (h07 : Known) : Done FL fun x y => x = 0 ∧ y = 0 := (Gen.C00.among h07).done h07 (d0 h07)
end T23.ClassD00
#print axioms T23.ClassD00.done
