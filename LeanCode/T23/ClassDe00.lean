import T23.ClassGlue
import T23.GenE00
import T23.HullCert9E00
import T23.HullCertPJ3X
import T23.HullCertPU20X
import T23.HullCertPZ11X

/-! # The searched class e00: every hull of the list is excluded. Number of hulls treated: 33 by tables with nine labels, 29 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe00
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E00.HB0 62 (Nat.lor (Nat.lor (Nat.lor (Nine.E00.G0) (bits HC1.PJ3.LE00_0)) (bits HC1.PU20.LE00_0)) (bits HC1.PZ11.LE00_0)) := NoSet.or (NoSet.or (NoSet.or (Nine.E00.b0 h07) (NoSet.list (HC1.PJ3.allE00_0 h07))) (NoSet.list (HC1.PU20.allE00_0 h07))) (NoSet.list (HC1.PZ11.allE00_0 h07))
theorem d0 (h07 : Known) : ∀ i < 62, NoHull (hullAt Gen.E00.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E00.HT Gen.E00.nH 1 := Blks.nil.snoc (inBlk_of (d0 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e00** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (0, 0) := Among8.finishB (Gen.E00.among h07) (bl1 h07) (by decide +kernel)
end T23.ClassDe00
#print axioms T23.ClassDe00.done
