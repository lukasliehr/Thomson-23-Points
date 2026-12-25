import T23.ClassGlue
import T23.GenE01
import T23.HullCert9E01
import T23.HullCertPZ11X

/-! # The searched class e01: every hull of the list is excluded. Number of hulls treated: 214 by tables with nine labels, 25 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe01
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E01.HB0 239 (Nat.lor (Nine.E01.G0) (bits HC1.PZ11.LE01_0)) := NoSet.or (Nine.E01.b0 h07) (NoSet.list (HC1.PZ11.allE01_0 h07))
theorem d0 (h07 : Known) : ∀ i < 239, NoHull (hullAt Gen.E01.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E01.HT Gen.E01.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e01** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (0, 1) := Among8.finishB (Gen.E01.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassDe01
#print axioms T23.ClassDe01.done
