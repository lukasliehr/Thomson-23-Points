import T23.ClassGlue
import T23.GenC02
import T23.HullCert9K02
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HullCertPS3X
import T23.HullCertPT1X
import T23.HcH112

/-! # The searched class 02: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 288 by tables with nine labels, 141 by priced certificates, 1 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD02
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H112.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C02.HH 430 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K02.G) (bits HC1.PD5a.L02)) (bits HC1.PS1.L02)) (bits HC1.PS2.L02)) (bits HC1.PS3.L02)) (bits HC1.PT1.L02)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K02.nine h07) (NoSet.list (HC1.PD5a.all02 h07))) (NoSet.list (HC1.PS1.all02 h07))) (NoSet.list (HC1.PS2.all02 h07))) (NoSet.list (HC1.PS3.all02 h07))) (NoSet.list (HC1.PT1.all02 h07))
theorem d0 (h07 : Known) : ∀ i < 430, RowOr FL (hullAt Gen.C02.HH i) :=
  blkDone (no0 h07) (L := [(425, Hc.H112.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
/-- **The class 02** -/
theorem done (h07 : Known) : Done FL fun x y => x = 0 ∧ y = 2 := (Gen.C02.among h07).done h07 (d0 h07)
end T23.ClassD02
#print axioms T23.ClassD02.done
