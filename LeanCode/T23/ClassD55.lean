import T23.ClassGlue
import T23.GenK55
import T23.HullCert9K55

/-! # The searched class 55: every hull of the list is excluded. Number of hulls treated: 234 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD55
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C55.HB0 234 (Nine.K55.G0) := Nine.K55.b0 h07
theorem d0 (h07 : Known) : ∀ i < 234, RowOr FL (hullAt Gen.C55.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C55.HT Gen.C55.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 55** -/
theorem done (h07 : Known) : Done FL fun x y => x = 5 ∧ y = 5 := Among.finishB h07 (GenK55.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassD55
#print axioms T23.ClassD55.done
