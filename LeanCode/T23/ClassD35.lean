import T23.ClassGlue
import T23.GenK35
import T23.HullCert9K35

/-! # The searched class 35: every hull of the list is excluded. Number of hulls treated: 8 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD35
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C35.HB0 8 (Nine.K35.G0) := Nine.K35.b0 h07
theorem d0 (h07 : Known) : ∀ i < 8, RowOr FL (hullAt Gen.C35.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C35.HT Gen.C35.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 35** -/
theorem done (h07 : Known) : Done FL fun x y => x = 3 ∧ y = 5 := Among.finishB h07 (GenK35.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassD35
#print axioms T23.ClassD35.done
