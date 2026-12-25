import T23.ClassGlue
import T23.GenC21
import T23.HullCert9K21
import T23.HullCertPC1X
import T23.HullCertPC2X
import T23.HullCertPC3X
import T23.HullCertPD5aX
import T23.HullCertPS1X
import T23.HullCertPS2X
import T23.HcO25
import T23.HcO37
import T23.HcO50
import T23.HcO51
import T23.HcO66
import T23.HcO70
import T23.HcO75
import T23.HcO79
import T23.HcO84
import T23.HcO86
import T23.HcO107
import T23.HcO109
import T23.HcO118
import T23.HcO120
import T23.HcO122
import T23.HcO145

/-! # The searched class 21: every hull of the list is excluded or a row of `FL`. Number of hulls treated: 9850 by tables with nine labels, 617 by priced certificates, 16 one at a time. -/
set_option Elab.async false
set_option linter.all false
set_option maxRecDepth 100000
noncomputable section
namespace T23.ClassD21
open T23.Gen
/-- the hulls that are left -/
def FL : List ℕ := [Hc.H25.R.adj, Hc.H37.R.adj, Hc.H50.R.adj, Hc.H51.R.adj, Hc.H66.R.adj, Hc.H70.R.adj, Hc.H75.R.adj, Hc.H79.R.adj, Hc.H84.R.adj, Hc.H86.R.adj, Hc.H107.R.adj, Hc.H109.R.adj, Hc.H118.R.adj, Hc.H120.R.adj, Hc.H122.R.adj, Hc.H145.R.adj]
theorem no0 (h07 : Known) : NoSet Gen.C21.HB0 256 (Nine.K21.G0) := Nine.K21.b0 h07
theorem d0 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB0 i) :=
  blkDone (no0 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no1 (h07 : Known) : NoSet Gen.C21.HB1 256 (Nine.K21.G1) := Nine.K21.b1 h07
theorem d1 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB1 i) :=
  blkDone (no1 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no2 (h07 : Known) : NoSet Gen.C21.HB2 256 (Nine.K21.G2) := Nine.K21.b2 h07
theorem d2 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB2 i) :=
  blkDone (no2 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no3 (h07 : Known) : NoSet Gen.C21.HB3 256 (Nine.K21.G3) := Nine.K21.b3 h07
theorem d3 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB3 i) :=
  blkDone (no3 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no4 (h07 : Known) : NoSet Gen.C21.HB4 256 (Nine.K21.G4) := Nine.K21.b4 h07
theorem d4 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB4 i) :=
  blkDone (no4 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no5 (h07 : Known) : NoSet Gen.C21.HB5 256 (Nine.K21.G5) := Nine.K21.b5 h07
theorem d5 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB5 i) :=
  blkDone (no5 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no6 (h07 : Known) : NoSet Gen.C21.HB6 256 (Nine.K21.G6) := Nine.K21.b6 h07
theorem d6 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB6 i) :=
  blkDone (no6 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no7 (h07 : Known) : NoSet Gen.C21.HB7 256 (Nine.K21.G7) := Nine.K21.b7 h07
theorem d7 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB7 i) :=
  blkDone (no7 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no8 (h07 : Known) : NoSet Gen.C21.HB8 256 (Nine.K21.G8) := Nine.K21.b8 h07
theorem d8 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB8 i) :=
  blkDone (no8 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no9 (h07 : Known) : NoSet Gen.C21.HB9 256 (Nine.K21.G9) := Nine.K21.b9 h07
theorem d9 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB9 i) :=
  blkDone (no9 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no10 (h07 : Known) : NoSet Gen.C21.HB10 256 (Nine.K21.G10) := Nine.K21.b10 h07
theorem d10 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB10 i) :=
  blkDone (no10 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no11 (h07 : Known) : NoSet Gen.C21.HB11 256 (Nine.K21.G11) := Nine.K21.b11 h07
theorem d11 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB11 i) :=
  blkDone (no11 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no12 (h07 : Known) : NoSet Gen.C21.HB12 256 (Nine.K21.G12) := Nine.K21.b12 h07
theorem d12 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB12 i) :=
  blkDone (no12 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no13 (h07 : Known) : NoSet Gen.C21.HB13 256 (Nat.lor (Nine.K21.G13) (bits HC1.PD5a.L21_13)) := NoSet.or (Nine.K21.b13 h07) (NoSet.list (HC1.PD5a.all21_13 h07))
theorem d13 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB13 i) :=
  blkDone (no13 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no14 (h07 : Known) : NoSet Gen.C21.HB14 256 (Nine.K21.G14) := Nine.K21.b14 h07
theorem d14 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB14 i) :=
  blkDone (no14 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no15 (h07 : Known) : NoSet Gen.C21.HB15 256 (Nine.K21.G15) := Nine.K21.b15 h07
theorem d15 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB15 i) :=
  blkDone (no15 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no16 (h07 : Known) : NoSet Gen.C21.HB16 256 (Nine.K21.G16) := Nine.K21.b16 h07
theorem d16 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB16 i) :=
  blkDone (no16 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no17 (h07 : Known) : NoSet Gen.C21.HB17 256 (Nat.lor (Nine.K21.G17) (bits HC1.PD5a.L21_17)) := NoSet.or (Nine.K21.b17 h07) (NoSet.list (HC1.PD5a.all21_17 h07))
theorem d17 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB17 i) :=
  blkDone (no17 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no18 (h07 : Known) : NoSet Gen.C21.HB18 256 (Nine.K21.G18) := Nine.K21.b18 h07
theorem d18 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB18 i) :=
  blkDone (no18 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no19 (h07 : Known) : NoSet Gen.C21.HB19 256 (Nine.K21.G19) := Nine.K21.b19 h07
theorem d19 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB19 i) :=
  blkDone (no19 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no20 (h07 : Known) : NoSet Gen.C21.HB20 256 (Nat.lor (Nine.K21.G20) (bits HC1.PD5a.L21_20)) := NoSet.or (Nine.K21.b20 h07) (NoSet.list (HC1.PD5a.all21_20 h07))
theorem d20 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB20 i) :=
  blkDone (no20 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no21 (h07 : Known) : NoSet Gen.C21.HB21 256 (Nat.lor (Nine.K21.G21) (bits HC1.PD5a.L21_21)) := NoSet.or (Nine.K21.b21 h07) (NoSet.list (HC1.PD5a.all21_21 h07))
theorem d21 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB21 i) :=
  blkDone (no21 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no22 (h07 : Known) : NoSet Gen.C21.HB22 256 (Nat.lor (Nine.K21.G22) (bits HC1.PD5a.L21_22)) := NoSet.or (Nine.K21.b22 h07) (NoSet.list (HC1.PD5a.all21_22 h07))
theorem d22 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB22 i) :=
  blkDone (no22 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no23 (h07 : Known) : NoSet Gen.C21.HB23 256 (Nat.lor (Nine.K21.G23) (bits HC1.PD5a.L21_23)) := NoSet.or (Nine.K21.b23 h07) (NoSet.list (HC1.PD5a.all21_23 h07))
theorem d23 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB23 i) :=
  blkDone (no23 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no24 (h07 : Known) : NoSet Gen.C21.HB24 256 (Nat.lor (Nine.K21.G24) (bits HC1.PD5a.L21_24)) := NoSet.or (Nine.K21.b24 h07) (NoSet.list (HC1.PD5a.all21_24 h07))
theorem d24 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB24 i) :=
  blkDone (no24 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no25 (h07 : Known) : NoSet Gen.C21.HB25 256 (Nine.K21.G25) := Nine.K21.b25 h07
theorem d25 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB25 i) :=
  blkDone (no25 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no26 (h07 : Known) : NoSet Gen.C21.HB26 256 (Nine.K21.G26) := Nine.K21.b26 h07
theorem d26 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB26 i) :=
  blkDone (no26 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no27 (h07 : Known) : NoSet Gen.C21.HB27 256 (Nine.K21.G27) := Nine.K21.b27 h07
theorem d27 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB27 i) :=
  blkDone (no27 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no28 (h07 : Known) : NoSet Gen.C21.HB28 256 (Nat.lor (Nine.K21.G28) (bits HC1.PD5a.L21_28)) := NoSet.or (Nine.K21.b28 h07) (NoSet.list (HC1.PD5a.all21_28 h07))
theorem d28 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB28 i) :=
  blkDone (no28 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no29 (h07 : Known) : NoSet Gen.C21.HB29 256 (Nat.lor (Nine.K21.G29) (bits HC1.PD5a.L21_29)) := NoSet.or (Nine.K21.b29 h07) (NoSet.list (HC1.PD5a.all21_29 h07))
theorem d29 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB29 i) :=
  blkDone (no29 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no30 (h07 : Known) : NoSet Gen.C21.HB30 256 (Nat.lor (Nine.K21.G30) (bits HC1.PD5a.L21_30)) := NoSet.or (Nine.K21.b30 h07) (NoSet.list (HC1.PD5a.all21_30 h07))
theorem d30 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB30 i) :=
  blkDone (no30 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no31 (h07 : Known) : NoSet Gen.C21.HB31 256 (Nat.lor (Nine.K21.G31) (bits HC1.PD5a.L21_31)) := NoSet.or (Nine.K21.b31 h07) (NoSet.list (HC1.PD5a.all21_31 h07))
theorem d31 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB31 i) :=
  blkDone (no31 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no32 (h07 : Known) : NoSet Gen.C21.HB32 256 (Nat.lor (Nine.K21.G32) (bits HC1.PD5a.L21_32)) := NoSet.or (Nine.K21.b32 h07) (NoSet.list (HC1.PD5a.all21_32 h07))
theorem d32 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB32 i) :=
  blkDone (no32 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no33 (h07 : Known) : NoSet Gen.C21.HB33 256 (Nat.lor (Nine.K21.G33) (bits HC1.PD5a.L21_33)) := NoSet.or (Nine.K21.b33 h07) (NoSet.list (HC1.PD5a.all21_33 h07))
theorem d33 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB33 i) :=
  blkDone (no33 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no34 (h07 : Known) : NoSet Gen.C21.HB34 256 (Nat.lor (Nat.lor (Nine.K21.G34) (bits HC1.PD5a.L21_34)) (bits HC1.PS1.L21_34)) := NoSet.or (NoSet.or (Nine.K21.b34 h07) (NoSet.list (HC1.PD5a.all21_34 h07))) (NoSet.list (HC1.PS1.all21_34 h07))
theorem d34 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB34 i) :=
  blkDone (no34 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no35 (h07 : Known) : NoSet Gen.C21.HB35 256 (Nat.lor (Nat.lor (Nine.K21.G35) (bits HC1.PD5a.L21_35)) (bits HC1.PS1.L21_35)) := NoSet.or (NoSet.or (Nine.K21.b35 h07) (NoSet.list (HC1.PD5a.all21_35 h07))) (NoSet.list (HC1.PS1.all21_35 h07))
theorem d35 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB35 i) :=
  blkDone (no35 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no36 (h07 : Known) : NoSet Gen.C21.HB36 256 (Nat.lor (Nat.lor (Nat.lor (Nine.K21.G36) (bits HC1.PD5a.L21_36)) (bits HC1.PS1.L21_36)) (bits HC1.PS2.L21_36)) := NoSet.or (NoSet.or (NoSet.or (Nine.K21.b36 h07) (NoSet.list (HC1.PD5a.all21_36 h07))) (NoSet.list (HC1.PS1.all21_36 h07))) (NoSet.list (HC1.PS2.all21_36 h07))
theorem d36 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB36 i) :=
  blkDone (no36 h07) (L := []) (by decide +kernel) (by decide +kernel)
theorem no37 (h07 : Known) : NoSet Gen.C21.HB37 256 (Nat.lor (Nat.lor (Nine.K21.G37) (bits HC1.PD5a.L21_37)) (bits HC1.PS1.L21_37)) := NoSet.or (NoSet.or (Nine.K21.b37 h07) (NoSet.list (HC1.PD5a.all21_37 h07))) (NoSet.list (HC1.PS1.all21_37 h07))
theorem d37 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB37 i) :=
  blkDone (no37 h07) (L := [(215, Hc.H118.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
theorem no38 (h07 : Known) : NoSet Gen.C21.HB38 256 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K21.G38) (bits HC1.PC1.L21_38)) (bits HC1.PD5a.L21_38)) (bits HC1.PS1.L21_38)) (bits HC1.PS2.L21_38)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K21.b38 h07) (NoSet.list (HC1.PC1.all21_38 h07))) (NoSet.list (HC1.PD5a.all21_38 h07))) (NoSet.list (HC1.PS1.all21_38 h07))) (NoSet.list (HC1.PS2.all21_38 h07))
theorem d38 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB38 i) :=
  blkDone (no38 h07) (L := [(2, Hc.H145.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (134, Hc.H79.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (149, Hc.H75.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
theorem no39 (h07 : Known) : NoSet Gen.C21.HB39 256 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K21.G39) (bits HC1.PC1.L21_39)) (bits HC1.PC2.L21_39)) (bits HC1.PD5a.L21_39)) (bits HC1.PS1.L21_39)) (bits HC1.PS2.L21_39)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K21.b39 h07) (NoSet.list (HC1.PC1.all21_39 h07))) (NoSet.list (HC1.PC2.all21_39 h07))) (NoSet.list (HC1.PD5a.all21_39 h07))) (NoSet.list (HC1.PS1.all21_39 h07))) (NoSet.list (HC1.PS2.all21_39 h07))
theorem d39 (h07 : Known) : ∀ i < 256, RowOr FL (hullAt Gen.C21.HB39 i) :=
  blkDone (no39 h07) (L := [(131, Hc.H109.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (158, Hc.H122.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
theorem no40 (h07 : Known) : NoSet Gen.C21.HB40 243 (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nat.lor (Nine.K21.G40) (bits HC1.PC2.L21_40)) (bits HC1.PC3.L21_40)) (bits HC1.PD5a.L21_40)) (bits HC1.PS1.L21_40)) (bits HC1.PS2.L21_40)) := NoSet.or (NoSet.or (NoSet.or (NoSet.or (NoSet.or (Nine.K21.b40 h07) (NoSet.list (HC1.PC2.all21_40 h07))) (NoSet.list (HC1.PC3.all21_40 h07))) (NoSet.list (HC1.PD5a.all21_40 h07))) (NoSet.list (HC1.PS1.all21_40 h07))) (NoSet.list (HC1.PS2.all21_40 h07))
theorem d40 (h07 : Known) : ∀ i < 243, RowOr FL (hullAt Gen.C21.HB40 i) :=
  blkDone (no40 h07) (L := [(69, Hc.H120.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (122, Hc.H50.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (155, Hc.H37.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (158, Hc.H84.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (167, Hc.H25.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (168, Hc.H51.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (173, Hc.H107.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (215, Hc.H66.R.adj, [6, 2, 7, 14, 5, 1, 3, 8, 16, 15, 21, 13, 12, 4, 10, 9, 17, 22, 23, 20, 11, 18, 19]), (225, Hc.H70.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]), (235, Hc.H86.R.adj, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23])]) (by decide +kernel) (by decide +kernel)
theorem bl1 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 1 := Blks.nil.snoc (inBlk_full (d0 h07)) (by decide +kernel)
theorem bl2 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 2 := (bl1 h07).snoc (inBlk_full (d1 h07)) (by decide +kernel)
theorem bl3 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 3 := (bl2 h07).snoc (inBlk_full (d2 h07)) (by decide +kernel)
theorem bl4 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 4 := (bl3 h07).snoc (inBlk_full (d3 h07)) (by decide +kernel)
theorem bl5 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 5 := (bl4 h07).snoc (inBlk_full (d4 h07)) (by decide +kernel)
theorem bl6 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 6 := (bl5 h07).snoc (inBlk_full (d5 h07)) (by decide +kernel)
theorem bl7 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 7 := (bl6 h07).snoc (inBlk_full (d6 h07)) (by decide +kernel)
theorem bl8 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 8 := (bl7 h07).snoc (inBlk_full (d7 h07)) (by decide +kernel)
theorem bl9 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 9 := (bl8 h07).snoc (inBlk_full (d8 h07)) (by decide +kernel)
theorem bl10 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 10 := (bl9 h07).snoc (inBlk_full (d9 h07)) (by decide +kernel)
theorem bl11 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 11 := (bl10 h07).snoc (inBlk_full (d10 h07)) (by decide +kernel)
theorem bl12 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 12 := (bl11 h07).snoc (inBlk_full (d11 h07)) (by decide +kernel)
theorem bl13 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 13 := (bl12 h07).snoc (inBlk_full (d12 h07)) (by decide +kernel)
theorem bl14 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 14 := (bl13 h07).snoc (inBlk_full (d13 h07)) (by decide +kernel)
theorem bl15 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 15 := (bl14 h07).snoc (inBlk_full (d14 h07)) (by decide +kernel)
theorem bl16 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 16 := (bl15 h07).snoc (inBlk_full (d15 h07)) (by decide +kernel)
theorem bl17 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 17 := (bl16 h07).snoc (inBlk_full (d16 h07)) (by decide +kernel)
theorem bl18 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 18 := (bl17 h07).snoc (inBlk_full (d17 h07)) (by decide +kernel)
theorem bl19 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 19 := (bl18 h07).snoc (inBlk_full (d18 h07)) (by decide +kernel)
theorem bl20 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 20 := (bl19 h07).snoc (inBlk_full (d19 h07)) (by decide +kernel)
theorem bl21 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 21 := (bl20 h07).snoc (inBlk_full (d20 h07)) (by decide +kernel)
theorem bl22 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 22 := (bl21 h07).snoc (inBlk_full (d21 h07)) (by decide +kernel)
theorem bl23 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 23 := (bl22 h07).snoc (inBlk_full (d22 h07)) (by decide +kernel)
theorem bl24 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 24 := (bl23 h07).snoc (inBlk_full (d23 h07)) (by decide +kernel)
theorem bl25 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 25 := (bl24 h07).snoc (inBlk_full (d24 h07)) (by decide +kernel)
theorem bl26 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 26 := (bl25 h07).snoc (inBlk_full (d25 h07)) (by decide +kernel)
theorem bl27 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 27 := (bl26 h07).snoc (inBlk_full (d26 h07)) (by decide +kernel)
theorem bl28 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 28 := (bl27 h07).snoc (inBlk_full (d27 h07)) (by decide +kernel)
theorem bl29 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 29 := (bl28 h07).snoc (inBlk_full (d28 h07)) (by decide +kernel)
theorem bl30 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 30 := (bl29 h07).snoc (inBlk_full (d29 h07)) (by decide +kernel)
theorem bl31 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 31 := (bl30 h07).snoc (inBlk_full (d30 h07)) (by decide +kernel)
theorem bl32 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 32 := (bl31 h07).snoc (inBlk_full (d31 h07)) (by decide +kernel)
theorem bl33 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 33 := (bl32 h07).snoc (inBlk_full (d32 h07)) (by decide +kernel)
theorem bl34 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 34 := (bl33 h07).snoc (inBlk_full (d33 h07)) (by decide +kernel)
theorem bl35 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 35 := (bl34 h07).snoc (inBlk_full (d34 h07)) (by decide +kernel)
theorem bl36 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 36 := (bl35 h07).snoc (inBlk_full (d35 h07)) (by decide +kernel)
theorem bl37 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 37 := (bl36 h07).snoc (inBlk_full (d36 h07)) (by decide +kernel)
theorem bl38 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 38 := (bl37 h07).snoc (inBlk_full (d37 h07)) (by decide +kernel)
theorem bl39 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 39 := (bl38 h07).snoc (inBlk_full (d38 h07)) (by decide +kernel)
theorem bl40 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 40 := (bl39 h07).snoc (inBlk_full (d39 h07)) (by decide +kernel)
theorem bl41 (h07 : Known) : Blks (RowOr FL) Gen.C21.HT Gen.C21.nH 41 := (bl40 h07).snoc (inBlk_of (d40 h07) (by decide +kernel)) (by decide +kernel)
/-- **The class 21** -/
theorem done (h07 : Known) : Done FL fun x y => x = 2 ∧ y = 1 := Among.finishB h07 (Gen.C21.among h07) (bl41 h07) (by decide +kernel)
end T23.ClassD21
#print axioms T23.ClassD21.done
