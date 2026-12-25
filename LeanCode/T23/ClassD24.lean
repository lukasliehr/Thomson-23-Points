import T23.ClassGlue
import T23.GenK24
import T23.HullCert9K24
import T23.HullCertPW1X

/-! # The searched class 24: every hull of the list is excluded. Number of hulls treated: 8124 by tables with nine labels, 5 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD24
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C24.HB0 256 (Nine.K24.G0) := Nine.K24.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.C24.HB1 256 (Nine.K24.G1) := Nine.K24.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB1 i) :=
  blkDone (no1 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.C24.HB2 256 (Nine.K24.G2) := Nine.K24.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB2 i) :=
  blkDone (no2 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.C24.HB3 256 (Nine.K24.G3) := Nine.K24.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB3 i) :=
  blkDone (no3 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.C24.HB4 256 (Nine.K24.G4) := Nine.K24.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB4 i) :=
  blkDone (no4 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.C24.HB5 256 (Nine.K24.G5) := Nine.K24.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB5 i) :=
  blkDone (no5 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.C24.HB6 256 (Nine.K24.G6) := Nine.K24.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB6 i) :=
  blkDone (no6 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.C24.HB7 256 (Nine.K24.G7) := Nine.K24.b7 h07
theorem d7 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB7 i) :=
  blkDone (no7 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.C24.HB8 256 (Nine.K24.G8) := Nine.K24.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB8 i) :=
  blkDone (no8 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.C24.HB9 256 (Nine.K24.G9) := Nine.K24.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB9 i) :=
  blkDone (no9 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.C24.HB10 256 (Nine.K24.G10) := Nine.K24.b10 h07
theorem d10 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB10 i) :=
  blkDone (no10 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.C24.HB11 256 (Nine.K24.G11) := Nine.K24.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB11 i) :=
  blkDone (no11 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.C24.HB12 256 (Nine.K24.G12) := Nine.K24.b12 h07
theorem d12 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB12 i) :=
  blkDone (no12 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.C24.HB13 256 (Nine.K24.G13) := Nine.K24.b13 h07
theorem d13 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB13 i) :=
  blkDone (no13 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.C24.HB14 256 (Nine.K24.G14) := Nine.K24.b14 h07
theorem d14 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB14 i) :=
  blkDone (no14 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.C24.HB15 256 (Nine.K24.G15) := Nine.K24.b15 h07
theorem d15 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB15 i) :=
  blkDone (no15 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.C24.HB16 256 (Nine.K24.G16) := Nine.K24.b16 h07
theorem d16 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB16 i) :=
  blkDone (no16 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.C24.HB17 256 (Nine.K24.G17) := Nine.K24.b17 h07
theorem d17 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB17 i) :=
  blkDone (no17 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.C24.HB18 256 (Nine.K24.G18) := Nine.K24.b18 h07
theorem d18 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB18 i) :=
  blkDone (no18 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.C24.HB19 256 (Nine.K24.G19) := Nine.K24.b19 h07
theorem d19 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB19 i) :=
  blkDone (no19 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no20 (h07 : Known) : NoSet Gen.C24.HB20 256 (Nine.K24.G20) := Nine.K24.b20 h07
theorem d20 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB20 i) :=
  blkDone (no20 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no21 (h07 : Known) : NoSet Gen.C24.HB21 256 (Nine.K24.G21) := Nine.K24.b21 h07
theorem d21 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB21 i) :=
  blkDone (no21 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no22 (h07 : Known) : NoSet Gen.C24.HB22 256 (Nine.K24.G22) := Nine.K24.b22 h07
theorem d22 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB22 i) :=
  blkDone (no22 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no23 (h07 : Known) : NoSet Gen.C24.HB23 256 (Nat.lor (Nine.K24.G23) (bits HC1.PW1.L24_23)) := NoSet.or (Nine.K24.b23 h07) (NoSet.list (HC1.PW1.all24_23 h07))
theorem d23 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB23 i) :=
  blkDone (no23 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no24 (h07 : Known) : NoSet Gen.C24.HB24 256 (Nine.K24.G24) := Nine.K24.b24 h07
theorem d24 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB24 i) :=
  blkDone (no24 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no25 (h07 : Known) : NoSet Gen.C24.HB25 256 (Nine.K24.G25) := Nine.K24.b25 h07
theorem d25 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB25 i) :=
  blkDone (no25 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no26 (h07 : Known) : NoSet Gen.C24.HB26 256 (Nine.K24.G26) := Nine.K24.b26 h07
theorem d26 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB26 i) :=
  blkDone (no26 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no27 (h07 : Known) : NoSet Gen.C24.HB27 256 (Nine.K24.G27) := Nine.K24.b27 h07
theorem d27 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB27 i) :=
  blkDone (no27 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no28 (h07 : Known) : NoSet Gen.C24.HB28 256 (Nine.K24.G28) := Nine.K24.b28 h07
theorem d28 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB28 i) :=
  blkDone (no28 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no29 (h07 : Known) : NoSet Gen.C24.HB29 256 (Nine.K24.G29) := Nine.K24.b29 h07
theorem d29 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB29 i) :=
  blkDone (no29 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no30 (h07 : Known) : NoSet Gen.C24.HB30 256 (Nine.K24.G30) := Nine.K24.b30 h07
theorem d30 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C24.HB30 i) :=
  blkDone (no30 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no31 (h07 : Known) : NoSet Gen.C24.HB31 193 (Nat.lor (Nine.K24.G31) (bits HC1.PW1.L24_31)) := NoSet.or (Nine.K24.b31 h07) (NoSet.list (HC1.PW1.all24_31 h07))
theorem d31 (h07 : Known) : ∀ i < 193, RowOr FL (hullAt Gen.C24.HB31 i) :=
  blkDone (no31 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 20 := (bl19 h07).snoc (inBlk_full (d19 h07)) (by decide +kernel)
theorem bl21 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 21 := (bl20 h07).snoc (inBlk_full (d20 h07)) (by decide +kernel)
theorem bl22 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 22 := (bl21 h07).snoc (inBlk_full (d21 h07)) (by decide +kernel)
theorem bl23 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 23 := (bl22 h07).snoc (inBlk_full (d22 h07)) (by decide +kernel)
theorem bl24 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 24 := (bl23 h07).snoc (inBlk_full (d23 h07)) (by decide +kernel)
theorem bl25 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 25 := (bl24 h07).snoc (inBlk_full (d24 h07)) (by decide +kernel)
theorem bl26 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 26 := (bl25 h07).snoc (inBlk_full (d25 h07)) (by decide +kernel)
theorem bl27 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 27 := (bl26 h07).snoc (inBlk_full (d26 h07)) (by decide +kernel)
theorem bl28 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 28 := (bl27 h07).snoc (inBlk_full (d27 h07)) (by decide +kernel)
theorem bl29 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 29 := (bl28 h07).snoc (inBlk_full (d28 h07)) (by decide +kernel)
theorem bl30 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 30 := (bl29 h07).snoc (inBlk_full (d29 h07)) (by decide +kernel)
theorem bl31 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 31 := (bl30 h07).snoc (inBlk_full (d30 h07)) (by decide +kernel)
theorem bl32 (h07 : Known) : Blks (RowOr FL) Gen.C24.HT Gen.C24.nH 32 := (bl31 h07).snoc (inBlk_of (d31 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 24** -/
theorem done (h07 : Known) : Done FL fun x y => x = 2 ∧ y = 4 := Among.finishB h07 (GenK24.among h07) (bl32 h07) (by decide +kernel)
end T23.ClassD24
#print axioms T23.ClassD24.done
