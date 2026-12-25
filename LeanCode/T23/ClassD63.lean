import T23.ClassGlue
import T23.GenK63
import T23.HullCert9K63

/-! # The searched class 63: every hull of the list is excluded. Number of hulls treated: 47 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD63
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C63.HB0 47 (Nine.K63.G0) := Nine.K63.b0 h07
theorem d0 (h07 : Known) : ∀ i < 47, RowOr FL (hullAt Gen.C63.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C63.HT Gen.C63.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 63** -/
theorem done (h07 : Known) : Done FL fun x y => x = 6 ∧ y = 3 := Among.finishB h07 (GenK63.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassD63
#print axioms T23.ClassD63.done
