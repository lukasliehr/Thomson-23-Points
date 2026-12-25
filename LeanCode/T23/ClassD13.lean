import T23.ClassGlue
import T23.GenC13
import T23.HullCert9K13
import T23.HullCertPD5aX
import T23.HullCertPS1X

/-! # The searched class 13: every hull of the list is excluded. Number of hulls treated: 10136 by tables with nine labels, 88 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD13
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C13.HH 10224 (Nat.lor (Nat.lor (Nine.K13.G) (bits HC1.PD5a.L13)) (bits HC1.PS1.L13)) := NoSet.or (NoSet.or (Nine.K13.nine h07) (NoSet.list (HC1.PD5a.all13 h07))) (NoSet.list (HC1.PS1.all13 h07))
theorem d0 (h07 : Known) : ∀ i < 10224, RowOr FL (hullAt Gen.C13.HH i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
/-- **The class 13** -/
theorem done (h07 : Known) : Done FL fun x y => x = 1 ∧ y = 3 := (Gen.C13.among h07).done h07 (d0 h07)
end T23.ClassD13
#print axioms T23.ClassD13.done
