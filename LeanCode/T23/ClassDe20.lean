import T23.ClassGlue
import T23.GenE20
import T23.HullCert9E20
import T23.HullCertPJ3X
import T23.HullCertPU20X
import T23.HullCertPZ01X
import T23.HullCertPZ11X

/-! # The searched class e20: every hull of the list is excluded. Number of hulls treated: 7775 by tables with nine labels, 566 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe20
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E20.HB0 256 (Nine.E20.G0) := Nine.E20.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.E20.HB1 256 (Nine.E20.G1) := Nine.E20.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB1 i) := blkNone (no1 h07) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.E20.HB2 256 (Nat.lor (Nine.E20.G2) (bits HC1.PZ11.LE20_2)) := NoSet.or (Nine.E20.b2 h07) (NoSet.list (HC1.PZ11.allE20_2 h07))
theorem d2 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB2 i) := blkNone (no2 h07) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.E20.HB3 256 (Nine.E20.G3) := Nine.E20.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB3 i) := blkNone (no3 h07) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.E20.HB4 256 (Nine.E20.G4) := Nine.E20.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB4 i) := blkNone (no4 h07) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.E20.HB5 256 (Nine.E20.G5) := Nine.E20.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB5 i) := blkNone (no5 h07) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.E20.HB6 256 (Nine.E20.G6) := Nine.E20.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB6 i) := blkNone (no6 h07) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.E20.HB7 256 (Nat.lor (Nine.E20.G7) (bits HC1.PZ11.LE20_7)) := NoSet.or (Nine.E20.b7 h07) (NoSet.list (HC1.PZ11.allE20_7 h07))
theorem d7 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB7 i) := blkNone (no7 h07) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.E20.HB8 256 (Nine.E20.G8) := Nine.E20.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB8 i) := blkNone (no8 h07) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.E20.HB9 256 (Nine.E20.G9) := Nine.E20.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB9 i) := blkNone (no9 h07) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.E20.HB10 256 (Nat.lor (Nine.E20.G10) (bits HC1.PZ11.LE20_10)) := NoSet.or (Nine.E20.b10 h07) (NoSet.list (HC1.PZ11.allE20_10 h07))
theorem d10 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB10 i) := blkNone (no10 h07) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.E20.HB11 256 (Nine.E20.G11) := Nine.E20.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB11 i) := blkNone (no11 h07) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.E20.HB12 256 (Nine.E20.G12) := Nine.E20.b12 h07
theorem d12 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB12 i) := blkNone (no12 h07) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.E20.HB13 256 (Nine.E20.G13) := Nine.E20.b13 h07
theorem d13 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB13 i) := blkNone (no13 h07) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.E20.HB14 256 (Nat.lor (Nine.E20.G14) (bits HC1.PZ11.LE20_14)) := NoSet.or (Nine.E20.b14 h07) (NoSet.list (HC1.PZ11.allE20_14 h07))
theorem d14 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB14 i) := blkNone (no14 h07) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.E20.HB15 256 (Nat.lor (Nine.E20.G15) (bits HC1.PZ11.LE20_15)) := NoSet.or (Nine.E20.b15 h07) (NoSet.list (HC1.PZ11.allE20_15 h07))
theorem d15 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB15 i) := blkNone (no15 h07) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.E20.HB16 256 (Nat.lor (Nine.E20.G16) (bits HC1.PZ11.LE20_16)) := NoSet.or (Nine.E20.b16 h07) (NoSet.list (HC1.PZ11.allE20_16 h07))
theorem d16 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB16 i) := blkNone (no16 h07) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.E20.HB17 256 (Nat.lor (Nine.E20.G17) (bits HC1.PZ11.LE20_17)) := NoSet.or (Nine.E20.b17 h07) (NoSet.list (HC1.PZ11.allE20_17 h07))
theorem d17 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB17 i) := blkNone (no17 h07) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.E20.HB18 256 (Nat.lor (Nine.E20.G18) (bits HC1.PZ11.LE20_18)) := NoSet.or (Nine.E20.b18 h07) (NoSet.list (HC1.PZ11.allE20_18 h07))
theorem d18 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB18 i) := blkNone (no18 h07) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.E20.HB19 256 (Nat.lor (Nine.E20.G19) (bits HC1.PZ11.LE20_19)) := NoSet.or (Nine.E20.b19 h07) (NoSet.list (HC1.PZ11.allE20_19 h07))
theorem d19 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB19 i) := blkNone (no19 h07) (by decide +kernel)
theorem no20 (h07 : Known) : NoSet Gen.E20.HB20 256 (Nat.lor (Nine.E20.G20) (bits HC1.PZ11.LE20_20)) := NoSet.or (Nine.E20.b20 h07) (NoSet.list (HC1.PZ11.allE20_20 h07))
theorem d20 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB20 i) := blkNone (no20 h07) (by decide +kernel)
theorem no21 (h07 : Known) : NoSet Gen.E20.HB21 256 (Nat.lor (Nine.E20.G21) (bits HC1.PZ11.LE20_21)) := NoSet.or (Nine.E20.b21 h07) (NoSet.list (HC1.PZ11.allE20_21 h07))
theorem d21 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB21 i) := blkNone (no21 h07) (by decide +kernel)
theorem no22 (h07 : Known) : NoSet Gen.E20.HB22 256 (Nat.lor (Nine.E20.G22) (bits HC1.PZ11.LE20_22)) := NoSet.or (Nine.E20.b22 h07) (NoSet.list (HC1.PZ11.allE20_22 h07))
theorem d22 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB22 i) := blkNone (no22 h07) (by decide +kernel)
theorem no23 (h07 : Known) : NoSet Gen.E20.HB23 256 (Nat.lor (Nine.E20.G23) (bits HC1.PZ11.LE20_23)) := NoSet.or (Nine.E20.b23 h07) (NoSet.list (HC1.PZ11.allE20_23 h07))
theorem d23 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB23 i) := blkNone (no23 h07) (by decide +kernel)
theorem no24 (h07 : Known) : NoSet Gen.E20.HB24 256 (Nat.lor (Nine.E20.G24) (bits HC1.PZ11.LE20_24)) := NoSet.or (Nine.E20.b24 h07) (NoSet.list (HC1.PZ11.allE20_24 h07))
theorem d24 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB24 i) := blkNone (no24 h07) (by decide +kernel)
theorem no25 (h07 : Known) : NoSet Gen.E20.HB25 256 (Nat.lor (Nine.E20.G25) (bits HC1.PZ11.LE20_25)) := NoSet.or (Nine.E20.b25 h07) (NoSet.list (HC1.PZ11.allE20_25 h07))
theorem d25 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB25 i) := blkNone (no25 h07) (by decide +kernel)
theorem no26 (h07 : Known) : NoSet Gen.E20.HB26 256 (Nat.lor (Nine.E20.G26) (bits HC1.PZ11.LE20_26)) := NoSet.or (Nine.E20.b26 h07) (NoSet.list (HC1.PZ11.allE20_26 h07))
theorem d26 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB26 i) := blkNone (no26 h07) (by decide +kernel)
theorem no27 (h07 : Known) : NoSet Gen.E20.HB27 256 (Nat.lor (Nine.E20.G27) (bits HC1.PZ11.LE20_27)) := NoSet.or (Nine.E20.b27 h07) (NoSet.list (HC1.PZ11.allE20_27 h07))
theorem d27 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB27 i) := blkNone (no27 h07) (by decide +kernel)
theorem no28 (h07 : Known) : NoSet Gen.E20.HB28 256 (Nat.lor (Nine.E20.G28) (bits HC1.PZ11.LE20_28)) := NoSet.or (Nine.E20.b28 h07) (NoSet.list (HC1.PZ11.allE20_28 h07))
theorem d28 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB28 i) := blkNone (no28 h07) (by decide +kernel)
theorem no29 (h07 : Known) : NoSet Gen.E20.HB29 256 (Nat.lor (Nine.E20.G29) (bits HC1.PZ11.LE20_29)) := NoSet.or (Nine.E20.b29 h07) (NoSet.list (HC1.PZ11.allE20_29 h07))
theorem d29 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB29 i) := blkNone (no29 h07) (by decide +kernel)
theorem no30 (h07 : Known) : NoSet Gen.E20.HB30 256 (Nat.lor (Nat.lor (Nat.lor (Nine.E20.G30) (bits HC1.PJ3.LE20_30)) (bits HC1.PU20.LE20_30)) (bits HC1.PZ11.LE20_30)) := NoSet.or (NoSet.or (NoSet.or (Nine.E20.b30 h07) (NoSet.list (HC1.PJ3.allE20_30 h07))) (NoSet.list (HC1.PU20.allE20_30 h07))) (NoSet.list (HC1.PZ11.allE20_30 h07))
theorem d30 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB30 i) := blkNone (no30 h07) (by decide +kernel)
theorem no31 (h07 : Known) : NoSet Gen.E20.HB31 256 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.E20.G31) (bits HC1.PJ3.LE20_31)) (bits HC1.PU20.LE20_31)) (bits HC1.PZ01.LE20_31)) (bits HC1.PZ11.LE20_31)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.E20.b31 h07) (NoSet.list (HC1.PJ3.allE20_31 h07))) (NoSet.list (HC1.PU20.allE20_31 h07))) (NoSet.list (HC1.PZ01.allE20_31 h07))) (NoSet.list (HC1.PZ11.allE20_31 h07))
theorem d31 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E20.HB31 i) := blkNone (no31 h07) (by decide +kernel)
theorem no32 (h07 : Known) : NoSet Gen.E20.HB32 149 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.E20.G32) (bits HC1.PJ3.LE20_32)) (bits HC1.PU20.LE20_32)) (bits HC1.PZ01.LE20_32)) (bits HC1.PZ11.LE20_32)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.E20.b32 h07) (NoSet.list (HC1.PJ3.allE20_32 h07))) (NoSet.list (HC1.PU20.allE20_32 h07))) (NoSet.list (HC1.PZ01.allE20_32 h07))) (NoSet.list (HC1.PZ11.allE20_32 h07))
theorem d32 (h07 : Known) : ∀ i < 149, NoHull (hullAt Gen.E20.HB32 i) := blkNone (no32 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 20 := (bl19 h07).snoc (inBlk_full (d19 h07)) (by decide +kernel)
theorem bl21 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 21 := (bl20 h07).snoc (inBlk_full (d20 h07)) (by decide +kernel)
theorem bl22 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 22 := (bl21 h07).snoc (inBlk_full (d21 h07)) (by decide +kernel)
theorem bl23 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 23 := (bl22 h07).snoc (inBlk_full (d22 h07)) (by decide +kernel)
theorem bl24 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 24 := (bl23 h07).snoc (inBlk_full (d23 h07)) (by decide +kernel)
theorem bl25 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 25 := (bl24 h07).snoc (inBlk_full (d24 h07)) (by decide +kernel)
theorem bl26 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 26 := (bl25 h07).snoc (inBlk_full (d25 h07)) (by decide +kernel)
theorem bl27 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 27 := (bl26 h07).snoc (inBlk_full (d26 h07)) (by decide +kernel)
theorem bl28 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 28 := (bl27 h07).snoc (inBlk_full (d27 h07)) (by decide +kernel)
theorem bl29 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 29 := (bl28 h07).snoc (inBlk_full (d28 h07)) (by decide +kernel)
theorem bl30 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 30 := (bl29 h07).snoc (inBlk_full (d29 h07)) (by decide +kernel)
theorem bl31 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 31 := (bl30 h07).snoc (inBlk_full (d30 h07)) (by decide +kernel)
theorem bl32 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 32 := (bl31 h07).snoc (inBlk_full (d31 h07)) (by decide +kernel)
theorem bl33 (h07 : Known) : Blks NoHull Gen.E20.HT Gen.E20.nH 33 := (bl32 h07).snoc (inBlk_of (d32 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e20** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (2, 0) := Among8.finishB (Gen.E20.among h07) (bl33 h07) (by decide +kernel)
end T23.ClassDe20
#print axioms T23.ClassDe20.done
