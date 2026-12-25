import T23.ClassGlue
import T23.GenC30
import T23.HullCert9K30
import T23.HullCertPD5aX
import T23.HullCertPD5bX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HcO80
import T23.HcO117

/-! # The searched class 30: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 823 by tables with nine labels, 26 by priced certificates, 2 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD30
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H80.R.adj, Hc.H117.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C30.HH 851 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K30.G) (bits HC1.PD5a.L30)) (bits HC1.PD5b.L30)) (bits HC1.PS1.L30)) (bits HC1.PS2.L30)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K30.nine h07) (NoSet.list (HC1.PD5a.all30 h07))) (NoSet.list (HC1.PD5b.all30 h07))) (NoSet.list (HC1.PS1.all30 h07))) (NoSet.list (HC1.PS2.all30 h07))
theorem d0 (h07 : Known) : ∀ i < 851, RowOr FL (hullAt Gen.C30.HH i) :=
  blkDone (no0 h07) (L := [(845, Hc.H80.R.adj, [19, 23, 18, 11, 20, 21, 22, 17, 9, 10, 4, 12, 13, 14, 15, 16, 8, 3, 1, 5, 6, 7, 2]), (848, Hc.H117.R.adj, [1, 2, 5, 4, 3, 8, 7, 6, 13, 12, 11, 10, 9, 16, 15, 14, 21, 20, 19, 18, 17, 22, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 30** -/
theorem done (h07 : Known) : Done FL fun x y => x = 3 ∧ y = 0 := (Gen.C30.among h07).done h07 (d0 h07)
end T23.ClassD30
#print axioms T23.ClassD30.done
