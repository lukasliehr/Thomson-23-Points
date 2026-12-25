import T23.ClassGlue
import T23.GenC20
import T23.HullCert9K20
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPS3X
import T23.HcO36
import T23.HcO77
import T23.HcO92
import T23.HcO94
import T23.HcO105

/-! # The searched class 20: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 624 by tables with nine labels, 130 by priced certificates, 5 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD20
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H36.R.adj, Hc.H77.R.adj, Hc.H92.R.adj, Hc.H94.R.adj, Hc.H105.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C20.HH 759 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K20.G) (bits HC1.PD5a.L20)) (bits HC1.PS1.L20)) (bits HC1.PS2.L20)) (bits HC1.PS3.L20)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K20.nine h07) (NoSet.list (HC1.PD5a.all20 h07))) (NoSet.list (HC1.PS1.all20 h07))) (NoSet.list (HC1.PS2.all20 h07))) (NoSet.list (HC1.PS3.all20 h07))
theorem d0 (h07 : Known) : ∀ i < 759, RowOr FL (hullAt Gen.C20.HH i) :=
  blkDone (no0 h07) (L := [(736, Hc.H105.R.adj, [1, 4, 3, 2, 5, 12, 11, 10, 9, 8, 7, 6, 13, 19, 18, 17, 16, 15, 14, 20, 23, 22, 21]), (740, Hc.H77.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (743, Hc.H94.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (747, Hc.H92.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (755, Hc.H36.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 20** -/
theorem done (h07 : Known) : Done FL fun x y => x = 2 ∧ y = 0 := (Gen.C20.among h07).done h07 (d0 h07)
end T23.ClassD20
#print axioms T23.ClassD20.done
