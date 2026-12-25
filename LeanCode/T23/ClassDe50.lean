import T23.ClassGlue
import T23.GenE50
import T23.HullCert9E50
import T23.HullCertPZ11X

/-! # The searched class e50: every hull of the list is excluded. Number of hulls treated: 12107 by tables with nine labels, 1 by priced certificates. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassDe50
open T23.Gen
theorem no0 (h07 : Known) : NoSet Gen.E50.HB0 256 (Nine.E50.G0) := Nine.E50.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB0 i) := blkNone (no0 h07) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.E50.HB1 256 (Nine.E50.G1) := Nine.E50.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB1 i) := blkNone (no1 h07) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.E50.HB2 256 (Nine.E50.G2) := Nine.E50.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB2 i) := blkNone (no2 h07) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.E50.HB3 256 (Nine.E50.G3) := Nine.E50.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB3 i) := blkNone (no3 h07) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.E50.HB4 256 (Nine.E50.G4) := Nine.E50.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB4 i) := blkNone (no4 h07) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.E50.HB5 256 (Nine.E50.G5) := Nine.E50.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB5 i) := blkNone (no5 h07) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.E50.HB6 256 (Nine.E50.G6) := Nine.E50.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB6 i) := blkNone (no6 h07) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.E50.HB7 256 (Nine.E50.G7) := Nine.E50.b7 h07
theorem d7 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB7 i) := blkNone (no7 h07) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.E50.HB8 256 (Nine.E50.G8) := Nine.E50.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB8 i) := blkNone (no8 h07) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.E50.HB9 256 (Nine.E50.G9) := Nine.E50.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB9 i) := blkNone (no9 h07) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.E50.HB10 256 (Nine.E50.G10) := Nine.E50.b10 h07
theorem d10 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB10 i) := blkNone (no10 h07) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.E50.HB11 256 (Nine.E50.G11) := Nine.E50.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB11 i) := blkNone (no11 h07) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.E50.HB12 256 (Nine.E50.G12) := Nine.E50.b12 h07
theorem d12 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB12 i) := blkNone (no12 h07) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.E50.HB13 256 (Nine.E50.G13) := Nine.E50.b13 h07
theorem d13 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB13 i) := blkNone (no13 h07) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.E50.HB14 256 (Nine.E50.G14) := Nine.E50.b14 h07
theorem d14 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB14 i) := blkNone (no14 h07) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.E50.HB15 256 (Nine.E50.G15) := Nine.E50.b15 h07
theorem d15 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB15 i) := blkNone (no15 h07) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.E50.HB16 256 (Nine.E50.G16) := Nine.E50.b16 h07
theorem d16 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB16 i) := blkNone (no16 h07) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.E50.HB17 256 (Nine.E50.G17) := Nine.E50.b17 h07
theorem d17 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB17 i) := blkNone (no17 h07) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.E50.HB18 256 (Nine.E50.G18) := Nine.E50.b18 h07
theorem d18 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB18 i) := blkNone (no18 h07) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.E50.HB19 256 (Nine.E50.G19) := Nine.E50.b19 h07
theorem d19 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB19 i) := blkNone (no19 h07) (by decide +kernel)
theorem no20 (h07 : Known) : NoSet Gen.E50.HB20 256 (Nine.E50.G20) := Nine.E50.b20 h07
theorem d20 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB20 i) := blkNone (no20 h07) (by decide +kernel)
theorem no21 (h07 : Known) : NoSet Gen.E50.HB21 256 (Nine.E50.G21) := Nine.E50.b21 h07
theorem d21 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB21 i) := blkNone (no21 h07) (by decide +kernel)
theorem no22 (h07 : Known) : NoSet Gen.E50.HB22 256 (Nine.E50.G22) := Nine.E50.b22 h07
theorem d22 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB22 i) := blkNone (no22 h07) (by decide +kernel)
theorem no23 (h07 : Known) : NoSet Gen.E50.HB23 256 (Nine.E50.G23) := Nine.E50.b23 h07
theorem d23 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB23 i) := blkNone (no23 h07) (by decide +kernel)
theorem no24 (h07 : Known) : NoSet Gen.E50.HB24 256 (Nine.E50.G24) := Nine.E50.b24 h07
theorem d24 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB24 i) := blkNone (no24 h07) (by decide +kernel)
theorem no25 (h07 : Known) : NoSet Gen.E50.HB25 256 (Nine.E50.G25) := Nine.E50.b25 h07
theorem d25 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB25 i) := blkNone (no25 h07) (by decide +kernel)
theorem no26 (h07 : Known) : NoSet Gen.E50.HB26 256 (Nine.E50.G26) := Nine.E50.b26 h07
theorem d26 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB26 i) := blkNone (no26 h07) (by decide +kernel)
theorem no27 (h07 : Known) : NoSet Gen.E50.HB27 256 (Nine.E50.G27) := Nine.E50.b27 h07
theorem d27 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB27 i) := blkNone (no27 h07) (by decide +kernel)
theorem no28 (h07 : Known) : NoSet Gen.E50.HB28 256 (Nine.E50.G28) := Nine.E50.b28 h07
theorem d28 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB28 i) := blkNone (no28 h07) (by decide +kernel)
theorem no29 (h07 : Known) : NoSet Gen.E50.HB29 256 (Nine.E50.G29) := Nine.E50.b29 h07
theorem d29 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB29 i) := blkNone (no29 h07) (by decide +kernel)
theorem no30 (h07 : Known) : NoSet Gen.E50.HB30 256 (Nine.E50.G30) := Nine.E50.b30 h07
theorem d30 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB30 i) := blkNone (no30 h07) (by decide +kernel)
theorem no31 (h07 : Known) : NoSet Gen.E50.HB31 256 (Nine.E50.G31) := Nine.E50.b31 h07
theorem d31 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB31 i) := blkNone (no31 h07) (by decide +kernel)
theorem no32 (h07 : Known) : NoSet Gen.E50.HB32 256 (Nine.E50.G32) := Nine.E50.b32 h07
theorem d32 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB32 i) := blkNone (no32 h07) (by decide +kernel)
theorem no33 (h07 : Known) : NoSet Gen.E50.HB33 256 (Nine.E50.G33) := Nine.E50.b33 h07
theorem d33 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB33 i) := blkNone (no33 h07) (by decide +kernel)
theorem no34 (h07 : Known) : NoSet Gen.E50.HB34 256 (Nine.E50.G34) := Nine.E50.b34 h07
theorem d34 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB34 i) := blkNone (no34 h07) (by decide +kernel)
theorem no35 (h07 : Known) : NoSet Gen.E50.HB35 256 (Nine.E50.G35) := Nine.E50.b35 h07
theorem d35 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB35 i) := blkNone (no35 h07) (by decide +kernel)
theorem no36 (h07 : Known) : NoSet Gen.E50.HB36 256 (Nine.E50.G36) := Nine.E50.b36 h07
theorem d36 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB36 i) := blkNone (no36 h07) (by decide +kernel)
theorem no37 (h07 : Known) : NoSet Gen.E50.HB37 256 (Nine.E50.G37) := Nine.E50.b37 h07
theorem d37 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB37 i) := blkNone (no37 h07) (by decide +kernel)
theorem no38 (h07 : Known) : NoSet Gen.E50.HB38 256 (Nine.E50.G38) := Nine.E50.b38 h07
theorem d38 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB38 i) := blkNone (no38 h07) (by decide +kernel)
theorem no39 (h07 : Known) : NoSet Gen.E50.HB39 256 (Nine.E50.G39) := Nine.E50.b39 h07
theorem d39 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB39 i) := blkNone (no39 h07) (by decide +kernel)
theorem no40 (h07 : Known) : NoSet Gen.E50.HB40 256 (Nine.E50.G40) := Nine.E50.b40 h07
theorem d40 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB40 i) := blkNone (no40 h07) (by decide +kernel)
theorem no41 (h07 : Known) : NoSet Gen.E50.HB41 256 (Nine.E50.G41) := Nine.E50.b41 h07
theorem d41 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB41 i) := blkNone (no41 h07) (by decide +kernel)
theorem no42 (h07 : Known) : NoSet Gen.E50.HB42 256 (Nine.E50.G42) := Nine.E50.b42 h07
theorem d42 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB42 i) := blkNone (no42 h07) (by decide +kernel)
theorem no43 (h07 : Known) : NoSet Gen.E50.HB43 256 (Nine.E50.G43) := Nine.E50.b43 h07
theorem d43 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB43 i) := blkNone (no43 h07) (by decide +kernel)
theorem no44 (h07 : Known) : NoSet Gen.E50.HB44 256 (Nine.E50.G44) := Nine.E50.b44 h07
theorem d44 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB44 i) := blkNone (no44 h07) (by decide +kernel)
theorem no45 (h07 : Known) : NoSet Gen.E50.HB45 256 (Nat.lor (Nine.E50.G45) (bits HC1.PZ11.LE50_45)) := NoSet.or (Nine.E50.b45 h07) (NoSet.list (HC1.PZ11.allE50_45 h07))
theorem d45 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB45 i) := blkNone (no45 h07) (by decide +kernel)
theorem no46 (h07 : Known) : NoSet Gen.E50.HB46 256 (Nine.E50.G46) := Nine.E50.b46 h07
theorem d46 (h07 : Known) : ∀ i < 256, NoHull (hullAt Gen.E50.HB46 i) := blkNone (no46 h07) (by decide +kernel)
theorem no47 (h07 : Known) : NoSet Gen.E50.HB47 76 (Nine.E50.G47) := Nine.E50.b47 h07
theorem d47 (h07 : Known) : ∀ i < 76, NoHull (hullAt Gen.E50.HB47 i) := blkNone (no47 h07) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 20 := (bl19 h07).snoc (inBlk_full (d19 h07)) (by decide +kernel)
theorem bl21 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 21 := (bl20 h07).snoc (inBlk_full (d20 h07)) (by decide +kernel)
theorem bl22 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 22 := (bl21 h07).snoc (inBlk_full (d21 h07)) (by decide +kernel)
theorem bl23 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 23 := (bl22 h07).snoc (inBlk_full (d22 h07)) (by decide +kernel)
theorem bl24 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 24 := (bl23 h07).snoc (inBlk_full (d23 h07)) (by decide +kernel)
theorem bl25 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 25 := (bl24 h07).snoc (inBlk_full (d24 h07)) (by decide +kernel)
theorem bl26 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 26 := (bl25 h07).snoc (inBlk_full (d25 h07)) (by decide +kernel)
theorem bl27 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 27 := (bl26 h07).snoc (inBlk_full (d26 h07)) (by decide +kernel)
theorem bl28 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 28 := (bl27 h07).snoc (inBlk_full (d27 h07)) (by decide +kernel)
theorem bl29 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 29 := (bl28 h07).snoc (inBlk_full (d28 h07)) (by decide +kernel)
theorem bl30 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 30 := (bl29 h07).snoc (inBlk_full (d29 h07)) (by decide +kernel)
theorem bl31 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 31 := (bl30 h07).snoc (inBlk_full (d30 h07)) (by decide +kernel)
theorem bl32 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 32 := (bl31 h07).snoc (inBlk_full (d31 h07)) (by decide +kernel)
theorem bl33 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 33 := (bl32 h07).snoc (inBlk_full (d32 h07)) (by decide +kernel)
theorem bl34 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 34 := (bl33 h07).snoc (inBlk_full (d33 h07)) (by decide +kernel)
theorem bl35 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 35 := (bl34 h07).snoc (inBlk_full (d34 h07)) (by decide +kernel)
theorem bl36 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 36 := (bl35 h07).snoc (inBlk_full (d35 h07)) (by decide +kernel)
theorem bl37 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 37 := (bl36 h07).snoc (inBlk_full (d36 h07)) (by decide +kernel)
theorem bl38 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 38 := (bl37 h07).snoc (inBlk_full (d37 h07)) (by decide +kernel)
theorem bl39 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 39 := (bl38 h07).snoc (inBlk_full (d38 h07)) (by decide +kernel)
theorem bl40 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 40 := (bl39 h07).snoc (inBlk_full (d39 h07)) (by decide +kernel)
theorem bl41 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 41 := (bl40 h07).snoc (inBlk_full (d40 h07)) (by decide +kernel)
theorem bl42 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 42 := (bl41 h07).snoc (inBlk_full (d41 h07)) (by decide +kernel)
theorem bl43 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 43 := (bl42 h07).snoc (inBlk_full (d42 h07)) (by decide +kernel)
theorem bl44 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 44 := (bl43 h07).snoc (inBlk_full (d43 h07)) (by decide +kernel)
theorem bl45 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 45 := (bl44 h07).snoc (inBlk_full (d44 h07)) (by decide +kernel)
theorem bl46 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 46 := (bl45 h07).snoc (inBlk_full (d45 h07)) (by decide +kernel)
theorem bl47 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 47 := (bl46 h07).snoc (inBlk_full (d46 h07)) (by decide +kernel)
theorem bl48 (h07 : Known) : Blks NoHull Gen.E50.HT Gen.E50.nH 48 := (bl47 h07).snoc (inBlk_of (d47 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class e50** -/
theorem done (h07 : Known) : C8.Shut8 fun x y z => z = 1 ∧ (x, y) = (5, 0) := Among8.finishB (Gen.E50.among h07) (bl48 h07) (by decide +kernel)
end T23.ClassDe50
#print axioms T23.ClassDe50.done
