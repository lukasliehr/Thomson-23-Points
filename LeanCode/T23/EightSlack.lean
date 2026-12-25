import T23.EightCap
import T23.GenJoin
import T23.GenEightUse

/-! # The slack table of a certificate with one vertex of degree 8

The words are checked with a table `C.V` of slacks (unit `C.u`), as in `T23/ClassMain.lean`. The slacks of a minimizer have a sum that is at most the budget:
`Price8` of `T23/GenEightUse.lean`, the input of the search from the vertex of degree 8. -/
noncomputable section
namespace T23.C8
open Finset T23.Hull27 T23.Cls CaseGeometry
open scoped Classical

def StarsV (T : Atlas) (C : CD) : Prop :=
  ∀ v u, T.edge v u → Leaf C.D (C.Lb (T.nbr v).card) (C.B (T.nbr v).card) (C.V (T.nbr v).card) C.u (T.nbr v).card (wd T v u)

variable {T : Atlas} {C : CD} {O : List ℕ} {n K : ℕ → ℕ}

theorem StarsV.weak (S : StarsV T C) : StarsC T C.D C.Lb C.B := fun v u e => by
  have h := S v u e
  exact ⟨h.rot, by simp [tb], h.bit, fun y hy => by rw [zero_mul, add_zero]; exact (Nat.le_add_right _ _).trans (h.sum y hy)⟩

/-- slack of the star of `v` -/
def sv (C : CD) (T : Atlas) (v : Label) : ℕ := (T.nbr v).sup fun u => tb (C.V (T.nbr v).card) 16 65535 (num (wd T v u) (T.nbr v).card)
theorem sv_le (C : CD) {v u : Label} (e : T.edge v u) : tb (C.V (T.nbr v).card) 16 65535 (num (wd T v u) (T.nbr v).card) ≤ sv C T v :=
  le_sup (f := fun u => tb (C.V (T.nbr v).card) 16 65535 (num (wd T v u) (T.nbr v).card)) (Atlas.mem_nbr.mpr e)

theorem starv_le (r : T.Regular) (pure : T.Pure) (S : StarsV T C) (y : Label → Label → Bool) (v : Label) :
    tb (C.B (T.nbr v).card) 32 4294967295 (lc T C.Lb v) + C.u * sv C T v ≤ ∑ x ∈ T.nbr v, cval T C.D (lc T C.Lb) y v x := by
  have ne : (T.nbr v).Nonempty := card_pos.mp (by have := nbr_pos r v; omega)
  obtain ⟨u, hu, e⟩ := exists_mem_eq_sup _ ne fun u => tb (C.V (T.nbr v).card) 16 65535 (num (wd T v u) (T.nbr v).card)
  have e' := Atlas.mem_nbr.mp hu
  have h := (S v u e').sum (fun i => y v (T.ringAt v u i)) (congrArg (y v) (by simpa using Atlas.ringAt_add_card r e' 0))
  rw [← lc_eq r S.weak e'] at h
  rw [sv, e]
  refine h.trans_eq ?_
  rw [sum_ring_nat r e']
  exact sum_congr rfl fun i _ => by rw [win_ring r pure e', cval, Atlas.ringAt_succ]

/-- `CapOK` with the table of slacks in the check of the words -/
structure CapV (C : CD) (O : List ℕ) (n K : ℕ → ℕ) : Prop where
  z : C.z = 0
  small : ∀ h ∈ O, 4 ≤ h ∧ h ≤ 8
  room : ∀ h ∈ O, ∀ e < 4, n e ≤ byt (K h) e + (if min (h - 4) 3 = e then 1 else 0) ∨ h ≤ byt (K h) e
  words : ∀ h ∈ O, words (leaf C.D (C.Lb h) (C.B h) (C.V h) C.u h) (K h) h 0 0 0 = true
  labs : ∀ h ∈ O, labs C.D.d C.m 0 (C.g h) (C.B h) C.Q [0, 1, 2, 3] (min (h - 4) 3) 256 = true
  big : ∀ h ∈ O, ∀ a < 256, tb (C.B h) 32 4294967295 a < 7 * 2 ^ 24 ∨ 8 * 2 ^ 24 ≤ tb (C.B h) 32 4294967295 a

theorem CapV.stars (W : CapV C O n K) (r : T.Regular) (mem : ∀ v, (T.nbr v).card ∈ O)
    (cap : ∀ e < 4, (univ.filter fun x => dc T x = e).card ≤ n e) : StarsV T C := by
  intro v u e
  have h4 := nbr_pos r v
  have ok := W.words _ (mem v)
  have z : pack (fun _ => 0) = 0 := rfl
  rw [← z] at ok
  have s := words_sound (T.nbr v).card 0 0 (fun _ => 0) ok (wd T v u) (fun i _ => dc_lt T _) (fun d hd => by
    rw [zero_add]
    have l : cnt (wd T v u) (T.nbr v).card d ≤ (T.nbr v).card := (card_filter_le _ _).trans_eq (card_range _)
    rcases W.room _ (mem v) d hd with b | b
    · have a := cnt_le r e d
      have c := cap d hd
      rw [dc] at a; omega
    · omega)
  rw [zero_add, pow_zero, one_mul] at s
  exact leaf_sound (by omega) (fun i _ => dc_lt T _) s

theorem CapV.low (W : CapV C O n K) (r : T.Regular) (pure : T.Pure) (mem : ∀ v, (T.nbr v).card ∈ O) (S : StarsV T C) (v : Label) :
    (∀ o ∈ [0, 1, 2, 3], dc T v + 4 * o + 16 * lc T C.Lb v ∈ C.Q) ∧
      2 * (C.m + wt C.D.d (16 * lc T C.Lb v)) * 3141593 + ((dc T v + 4) * 0 + C.g (T.nbr v).card) * 1000000 ≤
        tb (C.B (T.nbr v).card) 32 4294967295 (lc T C.Lb v) * 1000000 := by
  obtain ⟨u, hu⟩ : (T.nbr v).Nonempty := card_pos.mp (by have := nbr_pos r v; omega)
  have a := starc_le r pure S.weak (fun _ _ => false) (Atlas.mem_nbr.mp hu)
  have b : ∑ x ∈ T.nbr v, cval T C.D (lc T C.Lb) (fun _ _ => false) v x ≤ ∑ _x ∈ T.nbr v, (2 ^ 24 - 1) :=
    sum_le_sum fun x _ => Nat.le_sub_one_of_lt (ent_lt _ _)
  rw [sum_const, smul_eq_mul] at b
  have c : (T.nbr v).card * (2 ^ 24 - 1) ≤ 8 * (2 ^ 24 - 1) := Nat.mul_le_mul_right _ (W.small _ (mem v)).2
  exact labs_sound (W.labs _ (mem v)) _ (lc_lt v) ((W.big _ (mem v) _ (lc_lt v)).resolve_right (by omega))

theorem CapV.loc (W : CapV C O n K) (r : T.Regular) (pure : T.Pure) (mem : ∀ v, (T.nbr v).card ∈ O) (S : StarsV T C) : Loc C T (lc T C.Lb) := by
  refine ⟨fun v o ho => (W.low r pure mem S v).1 o (by simp only [List.mem_cons, List.not_mem_nil, or_false]; omega), fun v x e => winc_used r pure S.weak e, fun y v => ?_⟩
  obtain ⟨u, hu⟩ : (T.nbr v).Nonempty := card_pos.mp (by have := nbr_pos r v; omega)
  have a := starc_le r pure S.weak y (Atlas.mem_nbr.mp hu)
  have b := (W.low r pure mem S v).2
  rw [W.z]
  rw [mul_zero] at b ⊢
  exact b.trans (Nat.mul_le_mul_right _ a)

/-- **The inequality of a class certificate with the slacks.** -/
theorem slack_bound (h07 : S07) (h11 : S11) (h15 : S15) (h16 : S16) (h19 : S19) (h23 : S23) (h24a : S24a) (h24c : S24c) {Y : Config} (hY : minimizes Y)
    (A : Faceted Y) (ok : OK C) (W : CapV C O n K) (mem : ∀ v, (A.atlas.nbr v).card ∈ O) (V : StarsV A.atlas C) :
    (C.u : ℝ) * ∑ v, (sv C A.atlas v : ℝ) + ∑ v, (C.g (A.atlas.nbr v).card : ℝ) < 2 ^ 20 * (2 * U - Face.e0 C.H - 42 * C.c) - 126 * (0 : ℕ) := by
  have cap := h19 Y hY
  have fac := h15 Y hY A
  have hh : (0 : ℝ) ≤ cap% := by norm_num
  have deg := A.lower_degree hY.1 hh cap fac
  have r := A.regular hY.1 hh cap fac deg
  have pure := A.pure_atlas hY.1 hh cap fac
  have cnt := (A.sphere_counts hY.1 hh cap fac deg).2
  have eq := tiles_eq A hY.1 hh cap fac
  have S := W.loc r pure mem V
  let L : Label → Label → Bool := fun x y => decide (con% < chord Y x y)
  have Ls : ∀ x y, L x y = L y x := fun x y => by show decide _ = decide _; rw [show chord Y x y = chord Y y x from norm_sub_rev _ _]
  obtain ⟨m, hm, sm⟩ := Atlas.regroup r pure fun v x => (cval A.atlas C.D (lc A.atlas C.Lb) L v x : ℝ) / 2 ^ 20 + C.c / 3
  have key := Face.hull_one h07 h11 h15 h19 h23 h24a h24c hY A (p := C.p) (m := C.m) (d := fun v => wt C.D.d (16 * lc A.atlas C.Lb v))
    (X := fun x y z => C.x (dc A.atlas x) (dc A.atlas (opp A.atlas x y z))) (f := m) (H := C.H) (b := C.b) ok.len ok.side ok.out ok.lam
    (fun x y z => by rw [opp_symm]) (fun y z x x' ne t t' => by
      obtain ⟨a1, a2, a3⟩ := distinct (A.tile_card t)
      obtain ⟨-, b2, b3⟩ := distinct (A.tile_card t')
      rw [eq] at t t'
      have := edge_ok ok pure ne t t' a1 a2 a3 b2 b3
      exact ⟨fun _ a ha => this _ (by omega), fun _ a ha => this _ (by omega)⟩) (fun t ht => by
      have ht' := ht
      rw [eq] at ht'
      obtain ⟨⟨⟨x, y⟩, e⟩, -, rfl⟩ := mem_image.mp ht'
      obtain ⟨z, q⟩ := pure x y e
      have ts : A.atlas.tile ⟨(x, y), e⟩ = {x, y, z} := by show ({x, y, A.atlas.turn x y} : Finset Label) = _; rw [q.a.next]
      rw [ts] at ht ⊢
      have nl := not_all_long h16 h19 hY A ht (r.ne q.a.edge) (r.ne q.b.edge) (r.ne q.c.edge)
      refine face_ok ok r pure S (fun _ _ => rfl) Ls q (fun h => nl ⟨of_decide_eq_true h.1, of_decide_eq_true h.2.1, of_decide_eq_true h.2.2⟩) ?_
      have := hm x y e
      rwa [q.a.next] at this)
  rw [eq, sm] at key
  have e2 : 2 * energy Y < 2 * U := by have := (h07 Y hY).1; linarith
  have all := sum_le_sum fun v (_ : v ∈ univ) => star_real (h := (A.atlas.nbr v).card) (z := 0) (starv_le r pure V L v)
    (by have := (W.low r pure mem V v).2; rwa [mul_zero] at this ⊢)
  have cR : (∑ v, ((A.atlas.nbr v).card : ℝ)) = 126 := by exact_mod_cast cnt
  exact Cls.total (g := fun v => C.g (A.atlas.nbr v).card) cR key e2 all
end T23.C8

namespace T23.Gen
open Finset T23.Hull27 T23.Hull27.Atlas CaseGeometry T23.Cls
open scoped Classical

variable {T : Atlas} {C : CD} {t : Tr}

theorem word8_eq (r : T.Regular) (v u : Label) : (T.word v u).map (min · 7) = (List.range (T.nbr v).card).map fun i => C8.wd T v u i + 4 := by
  unfold Atlas.word
  rw [List.map_map]
  refine List.map_congr_left fun i _ => ?_
  have := r.degree (T.ringAt v u i)
  show min (T.nbr (T.ringAt v u i)).card 7 = C8.dc T (T.ringAt v u i) + 4
  unfold C8.dc; omega

theorem both8 {B : ℕ} (r : T.Regular) (S : C8.StarsV T C) (ok : ∀ v, slOK t C.V (T.nbr v).card = true) :
    Both T (C8.sv C T) (fun h ds => Cls.sl ⟨B, t⟩ h (ds.map (min · 7))) := by
  refine ⟨fun v u e => ?_, fun v u e => ?_⟩
  · refine le_trans ?_ (C8.sv_le C e)
    show Cls.sl _ _ _ ≤ _
    rw [word8_eq r]
    exact sl_le (ok v) fun i _ => C8.dc_lt T _
  · refine le_trans ?_ (C8.sv_le C e)
    show Cls.sl _ _ _ ≤ _
    rw [(S v u e).rev, rev_num _ 0 (C8.wd T v u) fun i _ => C8.dc_lt T _, zero_mul, zero_add, List.map_reverse, word8_eq r, ← List.map_reverse]
    have : (List.range (T.nbr v).card).reverse.map (fun i => C8.wd T v u i + 4) =
        (List.range (T.nbr v).card).map fun i => C8.wd T v u ((T.nbr v).card - 1 - i) + 4 := by
      refine List.ext_getElem (by simp) fun i h1 h2 => ?_
      simp
    rw [this]
    exact sl_le (c := fun i => C8.wd T v u ((T.nbr v).card - 1 - i)) (ok v) fun i _ => C8.dc_lt T _

/-- the comparison of one word in `slOK` -/
def slF (t : Tr) (V : ℕ → ℕ) (h P Q : ℕ) : Bool := Nat.ble (tabVal t 3 h Q) (tb (V h) 16 65535 P)
/-- the comparison of the tables, one fact for each first letter -/
theorem slOK_split {V : ℕ → ℕ} {n : ℕ} (h0 : cmp (slF t V (n + 1)) n 0 4 1 = true) (h1 : cmp (slF t V (n + 1)) n 1 4 2 = true)
    (h2 : cmp (slF t V (n + 1)) n 2 4 3 = true) (h3 : cmp (slF t V (n + 1)) n 3 4 4 = true) : slOK t V (n + 1) = true :=
  and_iff.mpr ⟨h0, and_iff.mpr ⟨h1, and_iff.mpr ⟨h2, h3⟩⟩⟩

/-- **The prices of a certificate for the class with `a` vertices of degree 4, `b` of degree 7 and one of degree 8.** -/
theorem price8_of {O : List ℕ} {n K : ℕ → ℕ} {G B a b : ℕ} (ok : C8.OK C) (W : C8.CapV C O n K) (hu : 0 < C.u)
    (sl : ∀ h ∈ O, slOK t C.V h = true) (bud : C.R ≤ ((C.u * (B + 1) + G : ℕ) : ℤ) * (2 ^ 30 * 1000000))
    (ar : ∀ x y : ℕ, a + x + y + b + 1 = 23 → a * 4 + x * 5 + y * 6 + b * 7 + 1 * 8 = 126 →
      ((4 ∈ O ∨ a = 0) ∧ (5 ∈ O ∨ x = 0) ∧ (6 ∈ O ∨ y = 0) ∧ (7 ∈ O ∨ b = 0) ∧ 8 ∈ O) ∧ (a ≤ n 0 ∧ x ≤ n 1 ∧ y ≤ n 2 ∧ b + 1 ≤ n 3) ∧
      G ≤ a * C.g 4 + x * C.g 5 + y * C.g 6 + b * C.g 7 + 1 * C.g 8) (h07 : Known) : Price8 ⟨B, t⟩ a b := by
  intro Y hY A le e8 e4 e7
  obtain ⟨deg, cnt⟩ := C8.degrees h07 hY A
  have e1 := C8.sum_deg A deg le (fun _ => 1)
  have e2 := C8.sum_deg A deg le (fun h => h)
  have e3 := C8.sum_deg A deg le C.g
  rw [C8.Icc48] at e1 e2 e3
  rw [sum_const, card_univ, Fintype.card_fin, smul_eq_mul] at e1
  rw [cnt] at e2
  beta_reduce at e1 e2
  rw [e4, e7, e8] at e1 e2 e3
  obtain ⟨⟨o4, o5, o6, o7, o8⟩, ⟨n0, n1, n2, n3⟩, bG⟩ := ar (C8.nd A 5) (C8.nd A 6) (by omega) (by omega)
  obtain ⟨l0, l1, l2, l3⟩ := C8.letters A deg le
  rw [e4] at l0
  rw [e7, e8] at l3
  have mem v : (A.atlas.nbr v).card ∈ O := by
    have a := deg v; have c := le v
    have k h (e : (A.atlas.nbr v).card = h) := C8.nd_pos A e
    obtain h | h | h | h | h : (A.atlas.nbr v).card = 4 ∨ (A.atlas.nbr v).card = 5 ∨ (A.atlas.nbr v).card = 6 ∨ (A.atlas.nbr v).card = 7 ∨
      (A.atlas.nbr v).card = 8 := by omega
    all_goals have p := k _ h; rw [h]
    · exact o4.resolve_right (by omega)
    · exact o5.resolve_right (by omega)
    · exact o6.resolve_right (by omega)
    · exact o7.resolve_right (by omega)
    · exact o8
  have caps : ∀ e < 4, (univ.filter fun x => C8.dc A.atlas x = e).card ≤ n e := fun e he => by
    have : e = 0 ∨ e = 1 ∨ e = 2 ∨ e = 3 := by omega
    rcases this with rfl | rfl | rfl | rfl
    · exact l0.trans n0
    · exact l1.trans n1
    · exact l2.trans n2
    · exact l3.trans n3
  have cap := h07.s19 Y hY
  have fac := h07.s15 Y hY A
  have hh : (0 : ℝ) ≤ cap% := by norm_num
  have r := A.regular hY.1 hh cap fac deg
  have pure := A.pure_atlas hY.1 hh cap fac
  have V := W.stars r mem caps
  refine ⟨C8.sv C A.atlas, both8 r V fun v => sl _ (mem v), ?_⟩
  have k := C8.slack_bound h07.s07 h07.s11 h07.s15 h07.s16 h07.s19 h07.s23 h07.s24a h07.s24c hY A ok W mem V
  have R := C.R_ge
  rw [W.z] at R
  have l : (C.R : ℝ) ≤ ((C.u : ℝ) * (B + 1) + G) * (2 ^ 30 * 1000000) := by exact_mod_cast bud
  have l' := le_of_mul_le_mul_left ((R.trans l).trans_eq (mul_comm _ _)) (by norm_num : (0 : ℝ) < 2 ^ 30 * 1000000)
  clear l R
  have g : (G : ℝ) ≤ ∑ v, (C.g (A.atlas.nbr v).card : ℝ) := by
    have : G ≤ ∑ v, C.g (A.atlas.nbr v).card := by rw [e3]; exact bG
    exact_mod_cast this
  have u : (0 : ℝ) < C.u := by exact_mod_cast hu
  have m : (C.u : ℝ) * ∑ v, (C8.sv C A.atlas v : ℝ) < C.u * (B + 1) := by linarith
  have := lt_of_mul_lt_mul_left m u.le
  have : (∑ v, C8.sv C A.atlas v) < B + 1 := by exact_mod_cast this
  show _ ≤ B
  omega
end T23.Gen
#print axioms T23.Gen.price8_of
