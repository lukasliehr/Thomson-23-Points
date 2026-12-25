import T23.ClassGlue
import T23.GenC01
import T23.HullCert9K01
import T23.HullCertPC1X
import T23.HullCertPC2X
import T23.HullCertPD5aX
import T23.HullCertPD5bX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPT1X
import T23.HcO23
import T23.HcO24
import T23.HcO32
import T23.HcO34
import T23.HcO39
import T23.HcO40
import T23.HcO43
import T23.HcO44
import T23.HcO48
import T23.HcO57
import T23.HcO63
import T23.HcO67
import T23.HcO69
import T23.HcO73
import T23.HcO159
import T23.HcO163
import T23.HcO173
import T23.HcO175
import T23.HcO181
import T23.HcO265

/-! # The searched class 01: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 63 by tables with nine labels, 122 by priced certificates, 20 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD01
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H23.R.adj, Hc.H24.R.adj, Hc.H32.R.adj, Hc.H34.R.adj, Hc.H39.R.adj, Hc.H40.R.adj, Hc.H43.R.adj, Hc.H44.R.adj, Hc.H48.R.adj, Hc.H57.R.adj, Hc.H63.R.adj, Hc.H67.R.adj, Hc.H69.R.adj, Hc.H73.R.adj, Hc.H159.R.adj, Hc.H163.R.adj, Hc.H173.R.adj, Hc.H175.R.adj, Hc.H181.R.adj, Hc.H265.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C01.HH 205 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K01.G) (bits HC1.PC1.L01)) (bits HC1.PC2.L01)) (bits HC1.PD5a.L01)) (bits HC1.PD5b.L01)) (bits HC1.PS1.L01)) (bits HC1.PS2.L01)) (bits HC1.PT1.L01)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K01.nine h07) (NoSet.list (HC1.PC1.all01 h07))) (NoSet.list (HC1.PC2.all01 h07))) (NoSet.list (HC1.PD5a.all01 h07))) (NoSet.list (HC1.PD5b.all01 h07))) (NoSet.list (HC1.PS1.all01 h07))) (NoSet.list (HC1.PS2.all01 h07))) (NoSet.list (HC1.PT1.all01 h07))
theorem d0 (h07 : Known) : ∀ i < 205, RowOr FL (hullAt Gen.C01.HH i) :=
  blkDone (no0 h07) (L := [(111, Hc.H181.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (131, Hc.H159.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (142, Hc.H57.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (143, Hc.H48.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (144, Hc.H40.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (161, Hc.H69.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (163, Hc.H32.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (164, Hc.H34.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (173, Hc.H265.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (176, Hc.H73.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (177, Hc.H163.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (178, Hc.H173.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (192, Hc.H44.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (193, Hc.H67.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (198, Hc.H43.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (199, Hc.H23.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (200, Hc.H24.R.adj, [13, 14, 21, 20, 12, 6, 7, 15, 22, 19, 11, 5, 1, 2, 8, 16, 23, 18, 10, 4, 3, 9, 17]), (202, Hc.H175.R.adj, [21, 15, 16, 22, 20, 14, 7, 8, 17, 23, 19, 12, 13, 6, 2, 3, 9, 18, 11, 5, 1, 4, 10]), (203, Hc.H63.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (204, Hc.H39.R.adj, [10, 9, 3, 4, 11, 18, 17, 8, 2, 1, 5, 12, 19, 23, 16, 15, 7, 6, 13, 21, 20, 22, 14])]) (by decide +kernel) (by decide +kernel)
/-- **The class 01** -/
theorem done (h07 : Known) : Done FL fun x y => x = 0 ∧ y = 1 := (Gen.C01.among h07).done h07 (d0 h07)
end T23.ClassD01
#print axioms T23.ClassD01.done
