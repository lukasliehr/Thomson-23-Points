import T23.ClassGlue
import T23.GenK45
import T23.HullCert9K45

/-! # The searched class 45: every hull of the list is excluded. Number of hulls treated: 34 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD45
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C45.HB0 34 (Nine.K45.G0) := Nine.K45.b0 h07
theorem d0 (h07 : Known) : ∀ i < 34, RowOr FL (hullAt Gen.C45.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C45.HT Gen.C45.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 45** -/
theorem done (h07 : Known) : Done FL fun x y => x = 4 ∧ y = 5 := Among.finishB h07 (GenK45.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassD45
#print axioms T23.ClassD45.done
