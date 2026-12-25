import T23.ClassGlue
import T23.GenC04
import T23.HullCert9K04

/-! # The searched class 04: every hull of the list is excluded. Number of hulls treated: 100 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD04
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C04.HH 100 (Nine.K04.G) := Nine.K04.nine h07
theorem d0 (h07 : Known) : ∀ i < 100, RowOr FL (hullAt Gen.C04.HH i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
/-- **The class 04** -/
theorem done (h07 : Known) : Done FL fun x y => x = 0 ∧ y = 4 := (Gen.C04.among h07).done h07 (d0 h07)
end T23.ClassD04
#print axioms T23.ClassD04.done
