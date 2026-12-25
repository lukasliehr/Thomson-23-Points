import T23.ClassGlue
import T23.GenC12
import T23.HullCert9K12
import T23.HullCertPC1X
import T23.HullCertPC2X
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HcO89
import T23.HcO95
import T23.HcO106
import T23.HcO111

/-! # The searched class 12: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 7305 by tables with nine labels, 663 by priced certificates, 4 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD12
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H89.R.adj, Hc.H95.R.adj, Hc.H106.R.adj, Hc.H111.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C12.HH 7972 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K12.G) (bits HC1.PC1.L12)) (bits HC1.PC2.L12)) (bits HC1.PD5a.L12)) (bits HC1.PS1.L12)) (bits HC1.PS2.L12)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K12.nine h07) (NoSet.list (HC1.PC1.all12 h07))) (NoSet.list (HC1.PC2.all12 h07))) (NoSet.list (HC1.PD5a.all12 h07))) (NoSet.list (HC1.PS1.all12 h07))) (NoSet.list (HC1.PS2.all12 h07))
theorem d0 (h07 : Known) : ∀ i < 7972, RowOr FL (hullAt Gen.C12.HH i) :=
  blkDone (no0 h07) (L := [(7660, Hc.H106.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (7878, Hc.H111.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (7945, Hc.H95.R.adj, [1, 2, 5, 4, 3, 8, 7, 6, 15, 14, 13, 12, 11, 10, 9, 17, 16, 21, 20, 19, 18, 22, 23]), (7949, Hc.H89.R.adj, [1, 2, 5, 4, 3, 8, 7, 6, 15, 14, 13, 12, 11, 10, 9, 17, 16, 22, 21, 20, 19, 18, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 12** -/
theorem done (h07 : Known) : Done FL fun x y => x = 1 ∧ y = 2 := (Gen.C12.among h07).done h07 (d0 h07)
end T23.ClassD12
#print axioms T23.ClassD12.done
