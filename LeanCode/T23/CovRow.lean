import T23.CovNear
import T23.Final
import T23.FanEdge

/-! # Hulls close to the reference hull

A hull `r` different from the reference hull need not be excluded: it is enough that a minimizer with this hull is near the reference configuration in some
labelling (`NearRow`), because the stationary comparison then gives congruence. The labels of the row `R` are those of `conf`. For this end a piece needs, besides
the Gram bound, the hypotheses `Ref.Near 1.2516` on the chords, which are those of the REFERENCE edges:
* a reference edge that is a hull edge: every hull edge is at most `edge%`; nothing to check;
* a pair that is neither a reference edge nor a hull edge: at least `.98` by S11; nothing to check;
* a hull edge that is no reference edge: its state must be long only (`hi ≤ 21`);
* a reference edge `i j` that is no hull edge: the chord is at most `1.2516` by the inequality `ab² + ij² ≤ ai² + bi² + aj² + bj²` for an edge `a b` of the
  hull (the other diagonal) and the bounds of the states of these five edges. -/
noncomputable section
namespace T23
open Finset CaseGeometry

/-- A minimizer with the hull `r` is so near the reference configuration that a stationary comparison applies. -/
def NearRow (r : ℕ) : Prop := ∀ Y, minimizes Y → ∀ A : Faceted Y, IsRow A r → ∀ p, Critical p →
  ∃ (σ : Equiv.Perm Label) (h g : ℝ), Ref.Compare h g ∧ Ref.Near h (Y ∘ σ) ∧ Ref.gram (conf p) (Y ∘ σ) ≤ g
theorem NearRow.of_out {r : ℕ} (h : Out r) : NearRow r := fun Y hY A hA => absurd hA (h Y hY A)
theorem NearRow.ref (h : SNear) : NearRow Ref.refRow := h

/-- **The main theorem for a list of hulls, each impossible or near the reference.** -/
theorem main_of_rows (kn : Known) {FL : List ℕ} (hs : SHull FL) (hn : ∀ r ∈ FL, NearRow r) : Thm23 := by
  obtain ⟨p, cr, un, dg, e1, e2, ad, sy⟩ := S06_proof
  have key : ∀ Y, minimizes Y → Congruent Y (conf p) := fun Y hy => by
    let A := chooseFacets hy.1 (by norm_num : (0 : ℝ) ≤ cap%) (kn.s19 Y hy)
    obtain ⟨r, hr, row⟩ := hs Y hy A
    obtain ⟨σ, h, g, H, near, le⟩ := hn r hr Y hy A row p cr
    exact congruent_perm σ (H.minimizer cr (minimizes_perm hy σ) near le)
  refine ⟨p, cr, un, dg, e1, e2, ad, fun Y hy => ?_, sy⟩
  obtain ⟨Z, hz⟩ := exists_minimizer Y hy
  have e : energy Z = F p := energy_congruent (key Z hz)
  exact ⟨e ▸ hz.2 Y hy, fun h => key Y ⟨hy, fun W hw => h ▸ e ▸ hz.2 W hw⟩, fun h => energy_congruent h⟩

namespace Cov
open T23.One T23.One.K T23.Cov.K T23.Ref T23.Ref.Cert
open scoped RealInnerProductSpace

/-! ### Bounds of the inner products in a cell, in units of `1/16384` -/
def loP (s : ℕ) : ℕ := if loS s = 0 then 3552 else if loS s = 20 ∨ loS s = 21 then 8516 else nx (loS s)
def upP (s : ℕ) : ℕ := if hiS s < 20 then nx (hiS s) else if hiS s < 22 then 8517 else if hiS s < 60 then nx (hiS s) else 13435
theorem nx_lo : ∀ i < 20, nx i ≤ 8516 := by decide +kernel
theorem nx_up : ∀ i < 60, 21 < i → 8517 ≤ nx i := by decide +kernel

theorem loP_le {Y : Config} (hy : ∀ i, ‖Y i‖ = 1) {s : ℕ} {y z : Label} (c : Cell s Y y z) (e : 2 * cap% ^ 2 - 1 < product Y y z) :
    (loP s : ℝ) ≤ 16384 * product Y y z := by
  have q := Face.chord_sq hy y z
  change chord Y y z ^ 2 = 2 - 2 * product Y y z at q
  have n : 0 ≤ chord Y y z := norm_nonneg _
  have nd (i : ℕ) : nod i = (nx i : ℝ) / 16384 := rfl
  unfold loP
  split_ifs with h0 h1
  · norm_num at e ⊢; linarith
  · rcases c with ⟨a, -⟩ | ⟨-, b, -⟩
    · have : chord Y y z ^ 2 ≤ con% ^ 2 := pow_le_pow_left₀ n a 2
      norm_num at this ⊢; linarith
    · omega
  · rcases c with ⟨a, -, l, -⟩ | ⟨-, b, l, -⟩
    · rcases lt_or_ge 21 (loS s) with g | g
      · have := l g; rw [nd] at this; linarith
      · have t : (nx (loS s) : ℝ) ≤ 8516 := by exact_mod_cast nx_lo _ (by omega)
        have : chord Y y z ^ 2 ≤ con% ^ 2 := pow_le_pow_left₀ n a 2
        norm_num at this ⊢; linarith
    · have := l (by omega); rw [nd] at this; linarith

theorem le_upP {Y : Config} (hy : ∀ i, ‖Y i‖ = 1) {s : ℕ} {y z : Label} (c : Cell s Y y z) (e : sep% < chord Y y z) :
    16384 * product Y y z ≤ upP s := by
  have q := Face.chord_sq hy y z
  change chord Y y z ^ 2 = 2 - 2 * product Y y z at q
  have nd (i : ℕ) : nod i = (nx i : ℝ) / 16384 := rfl
  have e2 : (sep% : ℝ) ^ 2 < chord Y y z ^ 2 := pow_lt_pow_left₀ e (by norm_num) (by norm_num)
  have long (a : con% < chord Y y z) : 16384 * product Y y z ≤ 8517 := by
    have : (con% : ℝ) ^ 2 < chord Y y z ^ 2 := pow_lt_pow_left₀ a (by norm_num) (by norm_num)
    norm_num at this ⊢; linarith
  unfold upP
  split_ifs with h0 h1 h2
  · rcases c with ⟨-, b, -⟩ | ⟨-, -, -, l⟩
    · omega
    · have := l h0; rw [nd] at this; linarith
  · rcases c with ⟨-, b, -⟩ | ⟨a, -⟩
    · omega
    · exact_mod_cast long a
  · rcases c with ⟨-, -, -, l⟩ | ⟨a, -⟩
    · have := l h2; rw [nd] at this; linarith
    · exact (long a).trans (by exact_mod_cast nx_up _ h2 (by omega))
  · norm_num at e2 ⊢; linarith

/-! ### The test of a box -/
/-- the state of the edge `i j` -/
def sE (R : RW) (st : ℕ) (i j : Label) : ℕ := if i < j then sta st (edN R i j) else sta st (edN R j i)

/-- the reference edge `i j` is at most `1.2516`, by the hull edge `a b` and the four edges from it to `i`, `j` -/
def diaK (R : RW) (st : ℕ) (i j : Label) (x : Label × Label) : Bool :=
  (ad R x.1 x.2 && (ad R x.1 i && (ad R x.2 i && (ad R x.1 j && ad R x.2 j)))) &&
    Nat.ble (upP (sE R st x.1 x.2) + 36320) (loP (sE R st x.1 i) + loP (sE R st x.2 i) + (loP (sE R st x.1 j) + loP (sE R st x.2 j)))
def pairK (R : RW) (st : ℕ) (X : List (Label × Label)) (i j : Label) : Bool :=
  if adjacent refRow i j then ad R i j || X.any (diaK R st i j) else !ad R i j || Nat.ble (hiS (sE R st i j)) 21
/-- **The test of a box**: the chords satisfy the hypotheses of `compareB`. `X`: the hull edges `a b` for the reference edges that are no hull edges
(the diagonals that were exchanged); no edge or some edge can be long, so that the Gram bound is `1.49`. -/
def NearOk (R : RW) (st : ℕ) (X : List (Label × Label)) : Prop := shortK st = false ∧ ∀ i j : Label, i < j → pairK R st X i j = true
instance (R st X) : Decidable (NearOk R st X) := by unfold NearOk; infer_instance

theorem cell_of {R : RW} (ed : EdOk R) {st : ℕ} {Y : Config} (A : Faceted Y) {σ : Equiv.Perm Label} (f : Fits R A σ) (c : Cells R st Y σ)
    {i j : Label} (h : ad R i j = true) : i ≠ j ∧ Cell (sE R st i j) Y (σ i) (σ j) := by
  have e : adjacent A.mask (σ i) (σ j) = true := (f i j).trans h
  have h' : ad R j i = true := (f j i).symm.trans ((A.mask_sym _ _).trans e)
  have ne : i ≠ j := fun q => ((A.edge _ _).mp e).1 (congrArg σ q)
  refine ⟨ne, ?_⟩
  unfold sE
  split_ifs with g
  · obtain ⟨hk, e1, e2⟩ := ed i j g h
    have := c _ hk
    rwa [e1, e2] at this
  · obtain ⟨hk, e1, e2⟩ := ed j i (lt_of_le_of_ne (not_lt.mp g) ne.symm) h'
    have := c _ hk
    rw [e1, e2] at this
    exact this.symm

theorem near_box (h07 : Known) {R : RW} (ed : EdOk R) {st : ℕ} {X : List (Label × Label)} (N : NearOk R st X) {Y : Config} (hY : minimizes Y)
    (A : Faceted Y) {σ : Equiv.Perm Label} (f : Fits R A σ) (c : Cells R st Y σ) : Near 1.2516 (Y ∘ σ) := by
  have un := hY.1.2
  have ne {i j : Label} (h : i ≠ j) : σ i ≠ σ j := σ.injective.ne h
  have edge {i j : Label} (h : ad R i j = true) : A.Edge (σ i) (σ j) := (f i j).trans h
  have lo {i j : Label} (h : ad R i j = true) : (loP (sE R st i j) : ℝ) ≤ 16384 * product Y (σ i) (σ j) :=
    loP_le un (cell_of ed A f c h).2 (Face.edge_inner A hY.1 (h07.s19 Y hY) (h07.s15 Y hY A) (by norm_num) (h07.s19 Y hY) (edge h))
  have up {i j : Label} (h : ad R i j = true) : 16384 * product Y (σ i) (σ j) ≤ upP (sE R st i j) :=
    le_upP un (cell_of ed A f c h).2 ((h07.s07 Y hY).2 _ _ (ne (cell_of ed A f c h).1))
  have cs (i j : Label) : chord Y (σ i) (σ j) ^ 2 = 2 - 2 * product Y (σ i) (σ j) := Face.chord_sq un _ _
  have H1 : ∀ i j, i < j → adjacent refRow i j = true → chord Y (σ i) (σ j) ≤ 1.2516 := by
    intro i j ij hr
    have k := N.2 i j ij
    unfold pairK at k
    rw [if_pos hr, Bool.or_eq_true] at k
    rcases k with k | k
    · exact (edge_le h07 hY A (edge k)).trans (by norm_num)
    · obtain ⟨⟨a, b⟩, -, k⟩ := List.any_eq_true.mp k
      unfold diaK at k
      simp only [Bool.and_eq_true] at k
      obtain ⟨⟨k1, k2, k3, k4, k5⟩, k6⟩ := k
      have k6 : ((upP (sE R st a b) : ℝ) + 36320) ≤ loP (sE R st a i) + loP (sE R st b i) + (loP (sE R st a j) + loP (sE R st b j)) := by
        exact_mod_cast Nat.le_of_ble_eq_true k6
      have q := T23.quadrilateral (Y := Y) (σ a) (σ b) (σ i) (σ j)
      rw [cs, cs, cs, cs, cs, cs] at q
      have := lo k2; have := lo k3; have := lo k4; have := lo k5; have := up k1
      refine (abs_le_of_sq_le_sq' ?_ (by norm_num)).2
      rw [cs]; norm_num; linarith
  have H2 : ∀ i j, i < j → adjacent refRow i j = false → 0.98 ≤ chord Y (σ i) (σ j) := by
    intro i j ij hr
    have k := N.2 i j ij
    unfold pairK at k
    rw [if_neg (by rw [hr]; exact Bool.false_ne_true), Bool.or_eq_true, Bool.not_eq_true'] at k
    rcases k with k | k
    · by_contra h
      have := h07.s11 Y hY A (σ i) (σ j) ⟨ne ij.ne, (not_le.mp h).le.trans (by norm_num)⟩
      exact Bool.false_ne_true (k.symm.trans ((f i j).symm.trans this))
    · have k := Nat.le_of_ble_eq_true k
      by_cases h : ad R i j = true
      · rcases (cell_of ed A f c h).2 with ⟨-, b, -⟩ | ⟨a, -⟩
        · omega
        · exact le_trans (by norm_num) a.le
      · by_contra g
        have := h07.s11 Y hY A (σ i) (σ j) ⟨ne ij.ne, (not_le.mp g).le.trans (by norm_num)⟩
        exact h ((f i j).symm.trans this)
  have sw (i j : Label) : chord Y (σ i) (σ j) = chord Y (σ j) (σ i) := norm_sub_rev _ _
  refine ⟨fun i j ij => le_trans (by norm_num) ((h07.s07 Y hY).2 _ _ (ne ij)).le, fun i j hr => ?_, fun i j ij hr => ?_⟩
  · rcases lt_trichotomy i j with q | q | q
    · exact H1 i j q hr
    · rw [q, row_irr] at hr; exact absurd hr Bool.false_ne_true
    · show chord Y (σ i) (σ j) ≤ _
      rw [sw]; exact H1 j i q ((ref_sym j i).trans hr)
  · rcases lt_or_gt_of_ne ij with q | q
    · exact H2 i j q hr
    · show _ ≤ chord Y (σ i) (σ j)
      rw [sw]; exact H2 j i q ((ref_sym j i).trans hr)

/-- A piece of a hull close to the reference hull: impossible, or with the Gram bound and the test of the chords. -/
def FineRow (R : RW) (t : List ℕ) (st : ℕ) : Prop := Excl R st ∨ Bound R t st ∧ ∃ X, NearOk R st X

/-- What is needed of the data of a hull `r`: the row (labels of `conf`), its list of edges, the products `t` of `conf`. -/
structure RowRef (r : ℕ) (R : RW) (t : List ℕ) : Prop where
  ok : Ok r R
  ed : EdOk R
  tau : RefOk t

/-- **A hull close to the reference hull**: a cover by pieces that are impossible or lead to the reference. -/
theorem nearRow_of_cover (h07 : Known) {r : ℕ} {R : RW} {t : List ℕ} (rr : RowRef r R t)
    {P : List Pc} {M : List Au} {S : List Se} (hM : ∀ m ∈ M, auK R m = true) (hp : ∀ p ∈ P, pcK p = true)
    (hS : ∀ s ∈ S, seK false R P M s = true) (hs : ∃ c, S.map Se.c = [c] ∧ fullK c = true) (X : ∀ p ∈ P, FineRow R t p.st) : NearRow r := by
  intro Y hY A hA p cr
  obtain ⟨c, e, h⟩ := hs
  obtain ⟨q, hq, σ, f, ce⟩ := cover_sound rr.ok hM hp (W := false) nofun hS (e ▸ Starts.full rr.ok h) hY A hA
  rcases X q hq with x | ⟨b, x, N⟩
  · exact (x Y hY A σ f ce).elim
  · have b := b Y hY A σ f ce
    rw [show gR q.st = 149 by unfold gR; rw [N.1]; rfl] at b
    exact ⟨σ, 1.2516, 1.5, compareB, near_box h07 rr.ed N hY A f ce, gram_le (by norm_num) rr.tau cr b⟩

/-- The same without a piece near the reference: the hull is impossible. -/
theorem out_of_full {r : ℕ} {R : RW} (ok : Ok r R) {P : List Pc} {M : List Au} {S : List Se} (hM : ∀ m ∈ M, auK R m = true) (hp : ∀ p ∈ P, pcK p = true)
    (hS : ∀ s ∈ S, seK false R P M s = true) (hs : ∃ c, S.map Se.c = [c] ∧ fullK c = true) (X : ∀ p ∈ P, Excl R p.st) : Out r := by
  obtain ⟨c, e, h⟩ := hs
  exact out_of_cover ok hM hp (W := false) nofun hS (e ▸ Starts.full ok h) X
end Cov
end T23
#print axioms T23.main_of_rows
#print axioms T23.Cov.nearRow_of_cover
#print axioms T23.Cov.out_of_full
