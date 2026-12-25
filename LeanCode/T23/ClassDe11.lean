import T23.ClassGlue
import T23.GenE11
import T23.HullCert9E11
import T23.HullCertPZ11X

/-! # The searched class e11: every hull of the list is excluded. Number of hulls treated: 7114 by tables with nine labels, 119 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe11
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E11.HB0 256 (Nine.E11.G0) := Nine.E11.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.E11.HB1 256 (Nine.E11.G1) := Nine.E11.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB1 i) := blkNone (no1 h07) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.E11.HB2 256 (Nine.E11.G2) := Nine.E11.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB2 i) := blkNone (no2 h07) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.E11.HB3 256 (Nine.E11.G3) := Nine.E11.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB3 i) := blkNone (no3 h07) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.E11.HB4 256 (Nine.E11.G4) := Nine.E11.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB4 i) := blkNone (no4 h07) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.E11.HB5 256 (Nine.E11.G5) := Nine.E11.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB5 i) := blkNone (no5 h07) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.E11.HB6 256 (Nine.E11.G6) := Nine.E11.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB6 i) := blkNone (no6 h07) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.E11.HB7 256 (Nine.E11.G7) := Nine.E11.b7 h07
theorem d7 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB7 i) := blkNone (no7 h07) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.E11.HB8 256 (Nine.E11.G8) := Nine.E11.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB8 i) := blkNone (no8 h07) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.E11.HB9 256 (Nine.E11.G9) := Nine.E11.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB9 i) := blkNone (no9 h07) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.E11.HB10 256 (Nine.E11.G10) := Nine.E11.b10 h07
theorem d10 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB10 i) := blkNone (no10 h07) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.E11.HB11 256 (Nine.E11.G11) := Nine.E11.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB11 i) := blkNone (no11 h07) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.E11.HB12 256 (Nat.lor (Nine.E11.G12) (bits HC1.PZ11.LE11_12)) := NoSet.or (Nine.E11.b12 h07) (NoSet.list (HC1.PZ11.allE11_12 h07))
theorem d12 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB12 i) := blkNone (no12 h07) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.E11.HB13 256 (Nine.E11.G13) := Nine.E11.b13 h07
theorem d13 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB13 i) := blkNone (no13 h07) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.E11.HB14 256 (Nat.lor (Nine.E11.G14) (bits HC1.PZ11.LE11_14)) := NoSet.or (Nine.E11.b14 h07) (NoSet.list (HC1.PZ11.allE11_14 h07))
theorem d14 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB14 i) := blkNone (no14 h07) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.E11.HB15 256 (Nine.E11.G15) := Nine.E11.b15 h07
theorem d15 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB15 i) := blkNone (no15 h07) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.E11.HB16 256 (Nine.E11.G16) := Nine.E11.b16 h07
theorem d16 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB16 i) := blkNone (no16 h07) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.E11.HB17 256 (Nat.lor (Nine.E11.G17) (bits HC1.PZ11.LE11_17)) := NoSet.or (Nine.E11.b17 h07) (NoSet.list (HC1.PZ11.allE11_17 h07))
theorem d17 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB17 i) := blkNone (no17 h07) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.E11.HB18 256 (Nat.lor (Nine.E11.G18) (bits HC1.PZ11.LE11_18)) := NoSet.or (Nine.E11.b18 h07) (NoSet.list (HC1.PZ11.allE11_18 h07))
theorem d18 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB18 i) := blkNone (no18 h07) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.E11.HB19 256 (Nat.lor (Nine.E11.G19) (bits HC1.PZ11.LE11_19)) := NoSet.or (Nine.E11.b19 h07) (NoSet.list (HC1.PZ11.allE11_19 h07))
theorem d19 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB19 i) := blkNone (no19 h07) (by decide +kernel)
theorem no20 (h07 : Known) : NoSet Gen.E11.HB20 256 (Nat.lor (Nine.E11.G20) (bits HC1.PZ11.LE11_20)) := NoSet.or (Nine.E11.b20 h07) (NoSet.list (HC1.PZ11.allE11_20 h07))
theorem d20 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB20 i) := blkNone (no20 h07) (by decide +kernel)
theorem no21 (h07 : Known) : NoSet Gen.E11.HB21 256 (Nat.lor (Nine.E11.G21) (bits HC1.PZ11.LE11_21)) := NoSet.or (Nine.E11.b21 h07) (NoSet.list (HC1.PZ11.allE11_21 h07))
theorem d21 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB21 i) := blkNone (no21 h07) (by decide +kernel)
theorem no22 (h07 : Known) : NoSet Gen.E11.HB22 256 (Nat.lor (Nine.E11.G22) (bits HC1.PZ11.LE11_22)) := NoSet.or (Nine.E11.b22 h07) (NoSet.list (HC1.PZ11.allE11_22 h07))
theorem d22 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB22 i) := blkNone (no22 h07) (by decide +kernel)
theorem no23 (h07 : Known) : NoSet Gen.E11.HB23 256 (Nat.lor (Nine.E11.G23) (bits HC1.PZ11.LE11_23)) := NoSet.or (Nine.E11.b23 h07) (NoSet.list (HC1.PZ11.allE11_23 h07))
theorem d23 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB23 i) := blkNone (no23 h07) (by decide +kernel)
theorem no24 (h07 : Known) : NoSet Gen.E11.HB24 256 (Nat.lor (Nine.E11.G24) (bits HC1.PZ11.LE11_24)) := NoSet.or (Nine.E11.b24 h07) (NoSet.list (HC1.PZ11.allE11_24 h07))
theorem d24 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB24 i) := blkNone (no24 h07) (by decide +kernel)
theorem no25 (h07 : Known) : NoSet Gen.E11.HB25 256 (Nat.lor (Nine.E11.G25) (bits HC1.PZ11.LE11_25)) := NoSet.or (Nine.E11.b25 h07) (NoSet.list (HC1.PZ11.allE11_25 h07))
theorem d25 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB25 i) := blkNone (no25 h07) (by decide +kernel)
theorem no26 (h07 : Known) : NoSet Gen.E11.HB26 256 (Nat.lor (Nine.E11.G26) (bits HC1.PZ11.LE11_26)) := NoSet.or (Nine.E11.b26 h07) (NoSet.list (HC1.PZ11.allE11_26 h07))
theorem d26 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB26 i) := blkNone (no26 h07) (by decide +kernel)
theorem no27 (h07 : Known) : NoSet Gen.E11.HB27 256 (Nat.lor (Nine.E11.G27) (bits HC1.PZ11.LE11_27)) := NoSet.or (Nine.E11.b27 h07) (NoSet.list (HC1.PZ11.allE11_27 h07))
theorem d27 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E11.HB27 i) := blkNone (no27 h07) (by decide +kernel)
theorem no28 (h07 : Known) : NoSet Gen.E11.HB28 65 (Nat.lor (Nine.E11.G28) (bits HC1.PZ11.LE11_28)) := NoSet.or (Nine.E11.b28 h07) (NoSet.list (HC1.PZ11.allE11_28 h07))
theorem d28 (h07 : Known) : ∀ i < 65, NoHull (hullAt Gen.E11.HB28 i) := blkNone (no28 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 20 := (bl19 h07).snoc (inBlk_full (d19 h07)) (by decide +kernel)
theorem bl21 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 21 := (bl20 h07).snoc (inBlk_full (d20 h07)) (by decide +kernel)
theorem bl22 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 22 := (bl21 h07).snoc (inBlk_full (d21 h07)) (by decide +kernel)
theorem bl23 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 23 := (bl22 h07).snoc (inBlk_full (d22 h07)) (by decide +kernel)
theorem bl24 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 24 := (bl23 h07).snoc (inBlk_full (d23 h07)) (by decide +kernel)
theorem bl25 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 25 := (bl24 h07).snoc (inBlk_full (d24 h07)) (by decide +kernel)
theorem bl26 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 26 := (bl25 h07).snoc (inBlk_full (d25 h07)) (by decide +kernel)
theorem bl27 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 27 := (bl26 h07).snoc (inBlk_full (d26 h07)) (by decide +kernel)
theorem bl28 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 28 := (bl27 h07).snoc (inBlk_full (d27 h07)) (by decide +kernel)
theorem bl29 (h07 : Known) : Blks NoHull Gen.E11.HT Gen.E11.nH 29 := (bl28 h07).snoc (inBlk_of (d28 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e11** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (1, 1) := Among8.finishB (Gen.E11.among h07) (bl29 h07) (by decide +kernel)
end T23.ClassDe11
#print axioms T23.ClassDe11.done
