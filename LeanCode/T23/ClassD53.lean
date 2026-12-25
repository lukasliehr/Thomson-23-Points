import T23.ClassGlue
import T23.GenK53
import T23.HullCert9K53
import T23.HullCertPW1X

/-! # The searched class 53: every hull of the list is excluded. Number of hulls treated: 4900 by tables with nine labels, 2 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD53
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := []
theorem no0 (h07 : Known) : NoSet Gen.C53.HB0 256 (Nine.K53.G0) := Nine.K53.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.C53.HB1 256 (Nine.K53.G1) := Nine.K53.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB1 i) :=
  blkDone (no1 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.C53.HB2 256 (Nine.K53.G2) := Nine.K53.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB2 i) :=
  blkDone (no2 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.C53.HB3 256 (Nine.K53.G3) := Nine.K53.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB3 i) :=
  blkDone (no3 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.C53.HB4 256 (Nine.K53.G4) := Nine.K53.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB4 i) :=
  blkDone (no4 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.C53.HB5 256 (Nine.K53.G5) := Nine.K53.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB5 i) :=
  blkDone (no5 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.C53.HB6 256 (Nine.K53.G6) := Nine.K53.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB6 i) :=
  blkDone (no6 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.C53.HB7 256 (Nine.K53.G7) := Nine.K53.b7 h07
theorem d7 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB7 i) :=
  blkDone (no7 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.C53.HB8 256 (Nine.K53.G8) := Nine.K53.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB8 i) :=
  blkDone (no8 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.C53.HB9 256 (Nine.K53.G9) := Nine.K53.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB9 i) :=
  blkDone (no9 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.C53.HB10 256 (Nine.K53.G10) := Nine.K53.b10 h07
theorem d10 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB10 i) :=
  blkDone (no10 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.C53.HB11 256 (Nine.K53.G11) := Nine.K53.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB11 i) :=
  blkDone (no11 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.C53.HB12 256 (Nine.K53.G12) := Nine.K53.b12 h07
theorem d12 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB12 i) :=
  blkDone (no12 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.C53.HB13 256 (Nine.K53.G13) := Nine.K53.b13 h07
theorem d13 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB13 i) :=
  blkDone (no13 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.C53.HB14 256 (Nine.K53.G14) := Nine.K53.b14 h07
theorem d14 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB14 i) :=
  blkDone (no14 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.C53.HB15 256 (Nine.K53.G15) := Nine.K53.b15 h07
theorem d15 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB15 i) :=
  blkDone (no15 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.C53.HB16 256 (Nine.K53.G16) := Nine.K53.b16 h07
theorem d16 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB16 i) :=
  blkDone (no16 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.C53.HB17 256 (Nat.lor (Nine.K53.G17) (bits HC1.PW1.L53_17)) := NoSet.or (Nine.K53.b17 h07) (NoSet.list (HC1.PW1.all53_17 h07))
theorem d17 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB17 i) :=
  blkDone (no17 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.C53.HB18 256 (Nat.lor (Nine.K53.G18) (bits HC1.PW1.L53_18)) := NoSet.or (Nine.K53.b18 h07) (NoSet.list (HC1.PW1.all53_18 h07))
theorem d18 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C53.HB18 i) :=
  blkDone (no18 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.C53.HB19 38 (Nine.K53.G19) := Nine.K53.b19 h07
theorem d19 (h07 : Known) : ∀ i < 38, RowOr FL (hullAt Gen.C53.HB19 i) :=
  blkDone (no19 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks (RowOr FL) Gen.C53.HT Gen.C53.nH 20 := (bl19 h07).snoc (inBlk_of (d19 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 53** -/
theorem done (h07 : Known) : Done FL fun x y => x = 5 ∧ y = 3 := Among.finishB h07 (GenK53.among h07) (bl20 h07) (by decide +kernel)
end T23.ClassD53
#print axioms T23.ClassD53.done
