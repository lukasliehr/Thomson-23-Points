import T23.ClassGlue
import T23.GenK52
import T23.HullCert9K52
import T23.HullCertPW1X

/-! # The searched class 52: every hull of the list is excluded. Number of hulls treated: 1372 by tables with nine labels, 1 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD52
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C52.HB0 256 (Nine.K52.G0) := Nine.K52.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C52.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.C52.HB1 256 (Nine.K52.G1) := Nine.K52.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C52.HB1 i) :=
  blkDone (no1 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.C52.HB2 256 (Nine.K52.G2) := Nine.K52.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C52.HB2 i) :=
  blkDone (no2 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.C52.HB3 256 (Nine.K52.G3) := Nine.K52.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C52.HB3 i) :=
  blkDone (no3 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.C52.HB4 256 (Nine.K52.G4) := Nine.K52.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C52.HB4 i) :=
  blkDone (no4 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.C52.HB5 93 (Nat.lor (Nine.K52.G5) (bits HC1.PW1.L52_5)) := NoSet.or (Nine.K52.b5 h07) (NoSet.list (HC1.PW1.all52_5 h07))
theorem d5 (h07 : Known) : ∀ i < 93, RowOr FL (hullAt Gen.C52.HB5 i) :=
  blkDone (no5 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks (RowOr FL) Gen.C52.HT Gen.C52.nH 6 := (bl5 h07).snoc (inBlk_of (d5 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 52** -/
theorem done (h07 : Known) : Done FL fun x y => x = 5 ∧ y = 2 := Among.finishB h07 (GenK52.among h07) (bl6 h07) (by decide +kernel)
end T23.ClassD52
#print axioms T23.ClassD52.done
