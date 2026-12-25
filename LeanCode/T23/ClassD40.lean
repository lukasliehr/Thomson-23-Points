import T23.ClassGlue
import T23.GenC40
import T23.HullCert9K40

/-! # The searched class 40: every hull of the list is excluded. Number of hulls treated: 421 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD40
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C40.HH 421 (Nine.K40.G) := Nine.K40.nine h07
theorem d0 (h07 : Known) : ∀ i < 421, RowOr FL (hullAt Gen.C40.HH i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
/-- **The class 40** -/
theorem done (h07 : Known) : Done FL fun x y => x = 4 ∧ y = 0 := (Gen.C40.among h07).done h07 (d0 h07)
end T23.ClassD40
#print axioms T23.ClassD40.done
