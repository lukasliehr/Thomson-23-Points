import T23.ClassGlue
import T23.GenK62
import T23.HullCert9K62

/-! # The searched class 62: every hull of the list is excluded. Number of hulls treated: 474 by tables with nine labels. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD62
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C62.HB0 256 (Nine.K62.G0) := Nine.K62.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C62.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.C62.HB1 218 (Nine.K62.G1) := Nine.K62.b1 h07
theorem d1 (h07 : Known) : ∀ i < 218, RowOr FL (hullAt Gen.C62.HB1 i) :=
  blkDone (no1 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C62.HT Gen.C62.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks (RowOr FL) Gen.C62.HT Gen.C62.nH 2 := (bl1 h07).snoc (inBlk_of (d1 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 62** -/
theorem done (h07 : Known) : Done FL fun x y => x = 6 ∧ y = 2 := Among.finishB h07 (GenK62.among h07) (bl2 h07) (by decide +kernel)
end T23.ClassD62
#print axioms T23.ClassD62.done
