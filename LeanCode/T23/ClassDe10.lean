import T23.ClassGlue
import T23.GenE10
import T23.HullCert9E10
import T23.HullCertPJ3X
import T23.HullCertPU20X
import T23.HullCertPZ11X

/-! # The searched class e10: every hull of the list is excluded. Number of hulls treated: 959 by tables with nine labels, 233 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe10
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E10.HB0 256 (Nine.E10.G0) := Nine.E10.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E10.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.E10.HB1 256 (Nat.lor (Nine.E10.G1) (bits HC1.PZ11.LE10_1)) := NoSet.or (Nine.E10.b1 h07) (NoSet.list (HC1.PZ11.allE10_1 h07))
theorem d1 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E10.HB1 i) := blkNone (no1 h07) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.E10.HB2 256 (Nat.lor (Nine.E10.G2) (bits HC1.PZ11.LE10_2)) := NoSet.or (Nine.E10.b2 h07) (NoSet.list (HC1.PZ11.allE10_2 h07))
theorem d2 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E10.HB2 i) := blkNone (no2 h07) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.E10.HB3 256 (Nat.lor (Nat.lor (Nat.lor (Nine.E10.G3) (bits HC1.PJ3.LE10_3)) (bits HC1.PU20.LE10_3)) (bits HC1.PZ11.LE10_3)) := NoSet.or (NoSet.or (NoSet.or (Nine.E10.b3 h07) (NoSet.list (HC1.PJ3.allE10_3 h07))) (NoSet.list (HC1.PU20.allE10_3 h07))) (NoSet.list (HC1.PZ11.allE10_3 h07))
theorem d3 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E10.HB3 i) := blkNone (no3 h07) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.E10.HB4 168 (Nat.lor (Nat.lor (Nine.E10.G4) (bits HC1.PU20.LE10_4)) (bits HC1.PZ11.LE10_4)) := NoSet.or (NoSet.or (Nine.E10.b4 h07) (NoSet.list (HC1.PU20.allE10_4 h07))) (NoSet.list (HC1.PZ11.allE10_4 h07))
theorem d4 (h07 : Known) : ∀ i < 168, NoHull (hullAt Gen.E10.HB4 i) := blkNone (no4 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E10.HT Gen.E10.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks NoHull Gen.E10.HT Gen.E10.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks NoHull Gen.E10.HT Gen.E10.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks NoHull Gen.E10.HT Gen.E10.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks NoHull Gen.E10.HT Gen.E10.nH 5 := (bl4 h07).snoc (inBlk_of (d4 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e10** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (1, 0) := Among8.finishB (Gen.E10.among h07) (bl5 h07) (by decide +kernel)
end T23.ClassDe10
#print axioms T23.ClassDe10.done
