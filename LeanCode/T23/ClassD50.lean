import T23.ClassGlue
import T23.GenC50
import T23.HullCert9K50

/-! # The searched class 50: every hull of the list is excluded. Number of hulls treated: 59 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD50
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C50.HB0 59 (Nine.K50.G0) := Nine.K50.b0 h07
theorem d0 (h07 : Known) : ∀ i < 59, RowOr FL (hullAt Gen.C50.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C50.HT Gen.C50.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 50** -/
theorem done (h07 : Known) : Done FL fun x y => x = 5 ∧ y = 0 := Among.finishB h07 (Gen.C50.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassD50
#print axioms T23.ClassD50.done
