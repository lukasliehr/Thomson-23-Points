import T23.ClassGlue
import T23.GenC03
import T23.HullCert9K03
import T23.HullCertPA03X
import T23.HullCertPD5aX

/-! # The searched class 03: every hull of the list is excluded. Number of hulls treated: 329 by tables with nine labels, 23 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD03
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C03.HH 352 (Nat.lor (Nat.lor (Nine.K03.G) (bits HC1.PA03.L03)) (bits HC1.PD5a.L03)) := NoSet.or (NoSet.or (Nine.K03.nine h07) (NoSet.list (HC1.PA03.all03 h07))) (NoSet.list (HC1.PD5a.all03 h07))
theorem d0 (h07 : Known) : ∀ i < 352, RowOr FL (hullAt Gen.C03.HH i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
/-- **The class 03** -/
theorem done (h07 : Known) : Done FL fun x y => x = 0 ∧ y = 3 := (Gen.C03.among h07).done h07 (d0 h07)
end T23.ClassD03
#print axioms T23.ClassD03.done
