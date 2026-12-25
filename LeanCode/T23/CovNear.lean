import T23.CovSound
import T23.RefCompareA
import T23.RefCompareB
import T23.FaceTile

/-! # From the Gram bound of a piece to the hypotheses of the stationary comparison

The labels of the row `R` are those of `conf`. Two comparisons are used: `T23.Ref.compareA : Compare 0.98 2.4` for a piece without long edges,
`T23.Ref.compareB : Compare 1.2516 1.5` for every other piece (every edge of a minimizer is shorter than `edge%`). A piece gives the Gram distance
`gR st / 100` for the rounded products, that is `2.39` or `1.49`. -/
noncomputable section
namespace T23.Cov
open T23.One T23.One.K CaseGeometry T23.Cov.K T23.Ref T23.Ref.Cert
open scoped RealInnerProductSpace

/-! ### The products `t` are those of the reference configuration up to `2^-14` -/
def tN (t : List ℕ) (i j : Label) : ℕ := One.K.fld (t.getD (max i j).val 0) (min i j).val
def refOk (t : List ℕ) (i j : Label) : Bool :=
  Nat.ble 4398046511104 (sN (cls i j) ^ 2 + tN t i j * 134217728 + 134217728) &&
    Nat.ble ((sN (cls i j) + 2) ^ 2 + tN t i j * 134217728) (4398046511104 + 134217728)
/-- the test of the products -/
def RefOk (t : List ℕ) : Prop := ∀ i j : Label, i < j → refOk t i j = true
instance (t) : Decidable (RefOk t) := by unfold RefOk; infer_instance

theorem ref_conf {t : List ℕ} (T : RefOk t) {p : Fin 6 → ℝ} (h : Critical p) {i j : Label} (hij : i < j) :
    |⟪conf p i, conf p j⟫ - tau t i j| ≤ 1 / 16384 := by
  obtain ⟨c1, c2⟩ := chord_in h (chord_all i j hij)
  obtain ⟨r1, r2⟩ := Bool.and_eq_true_iff.mp (T i j hij)
  have r1 := Nat.le_of_ble_eq_true r1
  have r2 := Nat.le_of_ble_eq_true r2
  have s := Ref.chord_sq p i j
  have e : tau t i j = (tN t i j : ℝ) / 16384 - 1 := rfl
  change (sN (cls i j) : ℝ) < 2 ^ 20 * chord (conf p) i j at c1
  change 2 ^ 20 * chord (conf p) i j < sN (cls i j) + 2 at c2
  have n : 0 ≤ chord (conf p) i j := norm_nonneg _
  rw [e]
  generalize tN t i j = T at r1 r2
  generalize sN (cls i j) = S at c1 c2 r1 r2
  generalize ⟪conf p i, conf p j⟫ = q at s
  generalize chord (conf p) i j = u at c1 c2 s n
  have r1 : (4398046511104 : ℝ) ≤ (S : ℝ) ^ 2 + T * 134217728 + 134217728 := by exact_mod_cast r1
  have r2 : ((S : ℝ) + 2) ^ 2 + T * 134217728 ≤ 4398046511104 + 134217728 := by exact_mod_cast r2
  have S0 : (0 : ℝ) ≤ S := Nat.cast_nonneg S
  have q1 : (S : ℝ) ^ 2 ≤ (2 ^ 20 * u) ^ 2 := pow_le_pow_left₀ S0 c1.le 2
  have q2 : (2 ^ 20 * u) ^ 2 ≤ ((S : ℝ) + 2) ^ 2 := pow_le_pow_left₀ (by positivity) c2.le 2
  rw [mul_pow, s] at q1 q2
  rw [abs_le]
  constructor <;> norm_num at q1 q2 ⊢ <;> linarith

/-- The loss by the rounding is small: `2.39` and `1.49` for the rounded products give `2.4` and `1.5` for the reference. -/
theorem gram_le {g G : ℝ} (gr : 501 / 500 * G + 253 * (501 / 16384 ^ 2) ≤ g) {t : List ℕ} (T : RefOk t) {p : Fin 6 → ℝ} (h : Critical p) {Y : Config}
    {σ : Equiv.Perm Label} (b : T23.pairs (fun i j => (product Y (σ i) (σ j) - tau t i j) ^ 2) < G) : gram (conf p) (Y ∘ σ) ≤ g := by
  have le : gram (conf p) (Y ∘ σ) ≤ T23.pairs fun i j => 501 / 500 * (product Y (σ i) (σ j) - tau t i j) ^ 2 + 501 / 16384 ^ 2 := by
    refine T23.pairs_mono fun i j hij => ?_
    have r := abs_le.mp (ref_conf T h hij)
    change (product Y (σ i) (σ j) - ⟪conf p i, conf p j⟫) ^ 2 ≤ _
    generalize product Y (σ i) (σ j) = p
    generalize ⟪conf _ i, conf _ j⟫ = q at r
    generalize tau t i j = t at r
    have e : (q - t) ^ 2 ≤ (1 / 16384) ^ 2 := sq_le_sq' r.1 r.2
    nlinarith [sq_nonneg ((p - t) + 500 * (q - t))]
  rw [pairs_add, pairs_mul, pairs_const] at le
  refine le.trans (le_trans ?_ gr)
  linarith

/-! ### The bounds of the chords -/
theorem edge_le (h07 : Known) {Y : Config} (hY : minimizes Y) (A : Faceted Y) {i j : Label} (e : A.Edge i j) : chord Y i j ≤ edge% := by
  have cap := h07.s19 Y hY
  have lo : 2 * cap% ^ 2 - 1 < ⟪Y i, Y j⟫ :=
    Face.edge_inner A hY.1 cap (h07.s15 Y hY A) (by norm_num) cap e
  have s := Face.chord_sq hY.1.2 i j
  refine (lt_of_pow_lt_pow_left₀ 2 (by norm_num) ?_).le
  rw [s]
  norm_num at lo ⊢
  linarith

def edN (R : RW) (i j : Label) : ℕ := idx i.val j.val R.es 0
/-- every edge of the row is in its list of edges -/
def EdOk (R : RW) : Prop := ∀ i j : Label, i < j → ad R i j = true →
    edN R i j < 63 ∧ lb27 (R.es.getD (edN R i j) e00).y = i ∧ lb27 (R.es.getD (edN R i j) e00).z = j
instance (R) : Decidable (EdOk R) := by unfold EdOk; infer_instance
theorem row_irr : ∀ i : Label, adjacent refRow i i = false := by decide +kernel

/-- A minimizer with the reference hull in a box without long edges. -/
theorem near_short (h07 : Known) {R : RW} (ok : Ok refRow R) (ed : EdOk R) {Y : Config} (hY : minimizes Y) (A : Faceted Y) {σ : Equiv.Perm Label}
    (f : Fits R A σ) (H : ∀ k < 63, chord Y (σ (lb27 (R.es.getD k e00).y)) (σ (lb27 (R.es.getD k e00).z)) ≤ con%) : Near 0.98 (Y ∘ σ) := by
  have key : ∀ i j, i < j → adjacent refRow i j = true → chord Y (σ i) (σ j) ≤ con% := by
    intro i j hij hr
    rw [ok.row] at hr
    obtain ⟨hk, e1, e2⟩ := ed i j hij hr
    have := H _ hk
    rwa [e1, e2] at this
  refine near_of_hull h07.s07 h07.s11 hY A (fun i j => (f i j).trans (ok.row i j).symm) fun i j hr => ?_
  rcases lt_trichotomy i j with q | q | q
  · exact key i j q hr
  · rw [q, row_irr] at hr
    exact absurd hr Bool.false_ne_true
  · rw [show chord Y (σ i) (σ j) = chord Y (σ j) (σ i) from norm_sub_rev _ _]
    exact key j i q ((ref_sym j i).trans hr)

/-- Every minimizer with the reference hull satisfies the hypotheses on the chords. -/
theorem near_ref (h07 : Known) {R : RW} (ok : Ok refRow R) {Y : Config} (hY : minimizes Y) (A : Faceted Y) {σ : Equiv.Perm Label}
    (f : Fits R A σ) : Near 1.2516 (Y ∘ σ) := by
  have e : ∀ i j, adjacent A.mask (σ i) (σ j) = adjacent refRow i j := fun i j => (f i j).trans (ok.row i j).symm
  refine near_of_hull h07.s07 h07.s11 hY A e fun i j hr => (edge_le h07 hY A ?_).trans (by norm_num)
  show adjacent A.mask (σ i) (σ j) = true
  rw [e, hr]

/-- A piece of the cover of the reference hull: impossible, or with the Gram bound. -/
def Fine (R : RW) (t : List ℕ) (st : ℕ) : Prop := Excl R st ∨ Bound R t st
theorem Fine.bound {R : RW} {t : List ℕ} {st : ℕ} : Fine R t st → Bound R t st := fun h => h.elim Excl.bound id

/-- What is needed of the data of the reference hull: labels of `conf`, products of `conf`. -/
structure RefRow (R : RW) (t : List ℕ) : Prop where
  ok : Ok refRow R
  ed : EdOk R
  tau : RefOk t

/-- **The reference hull**: with a cover by pieces that are impossible or have the Gram bound, every minimizer is near the reference. -/
theorem snear_of_cover (h07 : Known) {R : RW} {t : List ℕ} (rr : RefRow R t)
    {P : List Pc} {M : List Au} {S : List Se} (hM : ∀ m ∈ M, auK R m = true) (hp : ∀ p ∈ P, pcK p = true)
    {W : Bool} (tw : W = true → NoTwo refRow) (hS : ∀ s ∈ S, seK W R P M s = true) (L : Starts refRow R (S.map Se.c)) (X : ∀ p ∈ P, Fine R t p.st) : SNear := by
  intro Y hY A hA p cr
  obtain ⟨q, hq, σ, f, ce⟩ := cover_sound rr.ok hM hp tw hS L hY A hA
  have b := (X q hq).bound Y hY A σ f ce
  rcases gR_cases q.st with ⟨g, s⟩ | g
  · rw [g] at b
    exact ⟨σ, 0.98, 2.4, compareA, near_short h07 rr.ok rr.ed hY A f (ce.short s), gram_le (by norm_num) rr.tau cr b⟩
  · rw [g] at b
    exact ⟨σ, 1.2516, 1.5, compareB, near_ref h07 rr.ok hY A f, gram_le (by norm_num) rr.tau cr b⟩

/-- **The pieces of the reference hull**: everything that the data modules have to deliver, for the data `R`, `t` (hull and products), `P` (pieces),
`M` (automorphisms) and `S` (one start box in which every edge is free, with its subdivision). -/
structure Pieces (R : RW) (t : List ℕ) (P : List Pc) (M : List Au) (S : List Se) : Prop where
  row : RefRow R t
  aut : ∀ m ∈ M, auK R m = true
  pcs : ∀ p ∈ P, pcK p = true
  cover : ∀ s ∈ S, seK false R P M s = true
  starts : ∃ c, S.map Se.c = [c] ∧ fullK c = true
  fine : Known → ∀ p ∈ P, Fine R t p.st

theorem Pieces.near {R : RW} {t : List ℕ} {P : List Pc} {M : List Au} {S : List Se} (D : Pieces R t P M S) (h07 : Known) : SNear := by
  obtain ⟨c, e, h⟩ := D.starts
  exact snear_of_cover h07 D.row D.aut D.pcs (W := false) nofun D.cover (e ▸ Starts.full D.row.ok h) (D.fine h07)

/-- The variant in which the subdivisions may use that the edges of the orbits 0 to 6 are not long (`ShortRef`) and that two sides of a face are not both
long (`NotBoth`). -/
structure PiecesT (R : RW) (t : List ℕ) (P : List Pc) (M : List Au) (S : List Se) : Prop where
  row : RefRow R t
  aut : ∀ m ∈ M, auK R m = true
  pcs : ∀ p ∈ P, pcK p = true
  cover : ∀ s ∈ S, seK true R P M s = true
  starts : ∃ c, S.map Se.c = [c] ∧ refBox R c = true
  fine : Known → ∀ p ∈ P, Fine R t p.st

theorem PiecesT.near {R : RW} {t : List ℕ} {P : List Pc} {M : List Au} {S : List Se} (D : PiecesT R t P M S) (h07 : Known)
    (hs : ShortRef) (hb : NotBoth) : SNear := by
  obtain ⟨c, e, h⟩ := D.starts
  exact snear_of_cover h07 D.row D.aut D.pcs (fun _ => noTwo hs hb) D.cover (e ▸ Starts.ref D.row.ok hs h) (D.fine h07)
end T23.Cov
#print axioms T23.Cov.snear_of_cover
