import T23.RefPoint
import T23.RefCheck
import T23.RefStatement
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Algebra.Order.Chebyshev

/-! Existence, uniqueness and enclosure of the critical point of the reference family, from the checks of
`T23/RefCheck.lean`. The energy is strongly convex on the box of `Critical`, and its gradient at the stored centre is tiny.
The numbers of `Wide` and `convex_bound` were written by `work/ref/genroot.py`. -/

namespace T23.Ref
open Set Filter CAP CAP.Interval
open scoped Topology
set_option exponentiation.threshold 1000
noncomputable section

/-- The energy of the family with its derivatives of order at most two. -/
def E (p : P6) : J ℝ := jsum realO (fun i => jsum realO (pairR p i) 23) 23

theorem F_eqE (p : P6) : F p = (E p).v := F_eq p

theorem has_benergy {q B : ℕ} {e : Env Ball} {p : P6} (he : EnvRel q B e p) : Has q B (benergy (ballO q B) e) E p :=
  has_energy he 23

/-- The box of `Critical`. -/
def InQ (p : P6) : Prop := ∀ k, |p k - (![609, 2450, 8006, -3804, -2106, -5111] : Fin 6 → ℝ) k / 10 ^ 4| ≤ 1 / 10 ^ 4
def qlo : P6 := ![608 / 10000, 2449 / 10000, 8005 / 10000, -3805 / 10000, -2107 / 10000, -5112 / 10000]
def qhi : P6 := ![610 / 10000, 2451 / 10000, 8007 / 10000, -3803 / 10000, -2105 / 10000, -5110 / 10000]

theorem inQ_iff {p : P6} : InQ p ↔ p ∈ Icc qlo qhi := by
  rw [mem_Icc, Pi.le_def, Pi.le_def, ← forall_and]
  refine forall_congr' fun k => ?_
  rw [abs_le]
  have e1 : qlo k = (![609, 2450, 8006, -3804, -2106, -5111] : Fin 6 → ℝ) k / 10 ^ 4 - 1 / 10 ^ 4 := by
    fin_cases k <;> norm_num [qlo]
  have e2 : qhi k = (![609, 2450, 8006, -3804, -2106, -5111] : Fin 6 → ℝ) k / 10 ^ 4 + 1 / 10 ^ 4 := by
    fin_cases k <;> norm_num [qhi]
  rw [e1, e2]
  constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith

theorem wide_rel {p : P6} (h : InQ p) : EnvRel pr bi envWide p := by
  obtain ⟨h1, h2⟩ := inQ_iff.mp h
  have a1 : (608 / 10000 : ℝ) ≤ p 0 := h1 0
  have a2 : p 0 ≤ (610 / 10000 : ℝ) := h2 0
  have b1 : (2449 / 10000 : ℝ) ≤ p 1 := h1 1
  have b2 : p 1 ≤ (2451 / 10000 : ℝ) := h2 1
  have c1 : (8005 / 10000 : ℝ) ≤ p 2 := h1 2
  have c2 : p 2 ≤ (8007 / 10000 : ℝ) := h2 2
  have d1 : (-3805 / 10000 : ℝ) ≤ p 3 := h1 3
  have d2 : p 3 ≤ (-3803 / 10000 : ℝ) := h2 3
  have e1 : (-2107 / 10000 : ℝ) ≤ p 4 := h1 4
  have e2 : p 4 ≤ (-2105 / 10000 : ℝ) := h2 4
  have f1 : (-5112 / 10000 : ℝ) ≤ p 5 := h1 5
  have f2 : p 5 ≤ (-5110 / 10000 : ℝ) := h2 5
  refine ⟨fun _ => ?_, fun _ => ?_, fun _ => ?_, fun _ => ?_, fun _ => ?_, fun _ => ?_⟩
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideA, bi, pr] <;> linarith
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideB, bi, pr] <;> linarith
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideC, bi, pr] <;> linarith
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideD, bi, pr] <;> linarith
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideE, bi, pr] <;> linarith
  · refine abs_le.mpr ⟨?_, ?_⟩ <;> norm_num [envWide, wideF, bi, pr] <;> linarith

/-- The gradient. -/
def gr (p : P6) : P6 := ![(E p).a, (E p).b, (E p).c, (E p).d, (E p).e, (E p).f]

/-- The bounds on the box: the derivatives, and the entries of the Hessian. -/
structure Wide (p : P6) : Prop where
  smooth : Smooth E p
  grad : ∀ k, |gr p k| < 1
  aa : 5496 / 100 < (E p).aa ∧ (E p).aa < 5584 / 100
  ab : 1003 / 100 < (E p).ab ∧ (E p).ab < 1083 / 100
  ac : -1358 / 100 < (E p).ac ∧ (E p).ac < -1326 / 100
  ad : 1883 / 100 < (E p).ad ∧ (E p).ad < 1914 / 100
  ae : 935 / 100 < (E p).ae ∧ (E p).ae < 949 / 100
  af : -988 / 100 < (E p).af ∧ (E p).af < -974 / 100
  bb : 6133 / 100 < (E p).bb ∧ (E p).bb < 6253 / 100
  bc : 2436 / 100 < (E p).bc ∧ (E p).bc < 2480 / 100
  bd : 1309 / 100 < (E p).bd ∧ (E p).bd < 1341 / 100
  be : -948 / 100 < (E p).be ∧ (E p).be < -933 / 100
  bf : -1493 / 100 < (E p).bf ∧ (E p).bf < -1463 / 100
  cc : 2327 / 100 < (E p).cc ∧ (E p).cc < 2398 / 100
  cd : 996 / 100 < (E p).cd ∧ (E p).cd < 1050 / 100
  ce : -1147 / 100 < (E p).ce ∧ (E p).ce < -1117 / 100
  cf : 751 / 100 < (E p).cf ∧ (E p).cf < 768 / 100
  dd : 3272 / 100 < (E p).dd ∧ (E p).dd < 3340 / 100
  de : 641 / 100 < (E p).de ∧ (E p).de < 671 / 100
  df : 1304 / 100 < (E p).df ∧ (E p).df < 1329 / 100
  ee : 4155 / 100 < (E p).ee ∧ (E p).ee < 4277 / 100
  ef : -2465 / 100 < (E p).ef ∧ (E p).ef < -2362 / 100
  ff : 5725 / 100 < (E p).ff ∧ (E p).ff < 5880 / 100

private theorem iv {q B : ℕ} {x : Ball} {r l' h' : ℝ} {l h : ℕ} (c : ivQ q B x l h = true) (hx : FEnc q B x r)
    (e1 : (l : ℝ) / 100 - 1000 = l') (e2 : (h : ℝ) / 100 - 1000 = h') : l' < r ∧ r < h' := by
  subst e1 e2; exact ivQ_sound c hx

theorem wide {p : P6} (h : InQ p) : Wide p := by
  have H : Has pr bi (benergy ops envWide) E p := has_benergy (wide_rel h)
  have c := wide_ok
  simp only [wideCheck, Bool.and_eq_true] at c
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨c0, g0⟩, g1⟩, g2⟩, g3⟩, g4⟩, g5⟩, haa⟩, hab⟩, hac⟩, had⟩, hae⟩, haf⟩, hbb⟩, hbc⟩, hbd⟩, hbe⟩, hbf⟩, hcc⟩, hcd⟩, hce⟩, hcf⟩, hdd⟩, hde⟩, hdf⟩, hee⟩, hef⟩, hff⟩ := c
  refine ⟨H.smooth c0, fun k => ?_,
    iv haa H.rel.aa ?_ ?_, iv hab H.rel.ab ?_ ?_, iv hac H.rel.ac ?_ ?_, iv had H.rel.ad ?_ ?_,
    iv hae H.rel.ae ?_ ?_, iv haf H.rel.af ?_ ?_, iv hbb H.rel.bb ?_ ?_, iv hbc H.rel.bc ?_ ?_,
    iv hbd H.rel.bd ?_ ?_, iv hbe H.rel.be ?_ ?_, iv hbf H.rel.bf ?_ ?_, iv hcc H.rel.cc ?_ ?_,
    iv hcd H.rel.cd ?_ ?_, iv hce H.rel.ce ?_ ?_, iv hcf H.rel.cf ?_ ?_, iv hdd H.rel.dd ?_ ?_,
    iv hde H.rel.de ?_ ?_, iv hdf H.rel.df ?_ ?_, iv hee H.rel.ee ?_ ?_, iv hef H.rel.ef ?_ ?_,
    iv hff H.rel.ff ?_ ?_⟩
  · have one {x : Ball} {r : ℝ} (c : absQ pr bi x 1 1 = true) (hx : FEnc pr bi x r) : |r| < 1 := by
      have := absQ_sound one_pos c hx
      rwa [Nat.cast_one, div_one] at this
    fin_cases k
    · exact one g0 H.rel.a
    · exact one g1 H.rel.b
    · exact one g2 H.rel.c
    · exact one g3 H.rel.d
    · exact one g4 H.rel.e
    · exact one g5 H.rel.f
  all_goals norm_num

theorem mono_ray {f : ℝ → ℝ} (h : ∀ x ∈ Icc (0:ℝ) 1, ∃ d, HasDerivAt f d x ∧ 0 ≤ d) : MonotoneOn f (Icc (0:ℝ) 1) := by
  refine monotoneOn_of_deriv_nonneg (convex_Icc _ _) (fun x hx => ?_) (fun x hx => ?_) (fun x hx => ?_)
  · obtain ⟨d, hd, _⟩ := h x hx
    exact hd.continuousAt.continuousWithinAt
  · rw [interior_Icc] at hx
    obtain ⟨d, hd, _⟩ := h x (Ioo_subset_Icc_self hx)
    exact hd.differentiableAt.differentiableWithinAt
  · rw [interior_Icc] at hx
    obtain ⟨d, hd, h0⟩ := h x (Ioo_subset_Icc_self hx)
    rw [hd.deriv]; exact h0

private theorem ray_estimate (f g H : ℝ → ℝ) (L : ℝ)
    (hf : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt f (g t) t)
    (hg : ∀ t ∈ Icc (0:ℝ) 1, HasDerivAt g (H t) t)
    (hL : ∀ t ∈ Icc (0:ℝ) 1, L ≤ H t) : f 0 + g 0 + L/2 ≤ f 1 ∧ L ≤ g 1 - g 0 := by
  have h0 : (0:ℝ) ∈ Icc 0 1 := ⟨le_rfl,zero_le_one⟩
  have h1 : (1:ℝ) ∈ Icc 0 1 := ⟨zero_le_one,le_rfl⟩
  have m : MonotoneOn (fun t => g t-t*L) (Icc (0:ℝ) 1) := by
    apply mono_ray
    intro t ht
    refine ⟨H t-L, ?_, sub_nonneg.mpr (hL t ht)⟩
    exact ((hg t ht).fun_sub ((hasDerivAt_id' t).mul_const L)).congr_deriv (by ring)
  have b (t) (ht : t ∈ Icc (0:ℝ) 1) : g 0+t*L ≤ g t := by
    have e := m h0 ht ht.1
    change g 0-0*L ≤ g t-t*L at e
    linarith
  have n : MonotoneOn (fun t => f t-t*g 0-t^2*(L/2)) (Icc (0:ℝ) 1) := by
    apply mono_ray
    intro t ht
    refine ⟨g t-g 0-t*L, ?_, by linarith [b t ht]⟩
    apply (HasDerivAt.fun_sub ((hf t ht).fun_sub ((hasDerivAt_id' t).mul_const (g 0))) (((hasDerivAt_id' t).pow 2).mul_const (L/2))).congr_deriv
    norm_num <;> ring
  have e := n h0 h1 zero_le_one
  change f 0-0*g 0-0^2*(L/2) ≤ f 1-1*g 0-1^2*(L/2) at e
  constructor <;> linarith [b 1 h1]

/-- The derivative of the energy in a direction, and that of the gradient. -/
def slope (p e : P6) : ℝ := ∑ k, gr p k * e k
def hess (p e : P6) : P6 :=
  ![(E p).aa * e 0 + (E p).ab * e 1 + (E p).ac * e 2 + (E p).ad * e 3 + (E p).ae * e 4 + (E p).af * e 5,
    (E p).ab * e 0 + (E p).bb * e 1 + (E p).bc * e 2 + (E p).bd * e 3 + (E p).be * e 4 + (E p).bf * e 5,
    (E p).ac * e 0 + (E p).bc * e 1 + (E p).cc * e 2 + (E p).cd * e 3 + (E p).ce * e 4 + (E p).cf * e 5,
    (E p).ad * e 0 + (E p).bd * e 1 + (E p).cd * e 2 + (E p).dd * e 3 + (E p).de * e 4 + (E p).df * e 5,
    (E p).ae * e 0 + (E p).be * e 1 + (E p).ce * e 2 + (E p).de * e 3 + (E p).ee * e 4 + (E p).ef * e 5,
    (E p).af * e 0 + (E p).bf * e 1 + (E p).cf * e 2 + (E p).df * e 3 + (E p).ef * e 4 + (E p).ff * e 5]
def nsq (e : P6) : ℝ := ∑ k, e k ^ 2

theorem curve {p : P6} (w : Wide p) (γ : ℝ → P6) (e : P6) (s : ℝ) (h : γ s = p) (hd : ∀ k, HasDerivAt (fun t => γ t k) (e k) s) :
    HasDerivAt (fun t => (E (γ t)).v) (slope p e) s ∧ ∀ k, HasDerivAt (fun t => gr (γ t) k) (hess p e k) s := by
  obtain ⟨h0, h1, h2, h3, h4, h5, h6⟩ := w.smooth γ e s h hd
  refine ⟨h0.congr_deriv ?_, fun k => ?_⟩
  · rw [slope, Fin.sum_univ_six]; rfl
  · fin_cases k
    exacts [h1, h2, h3, h4, h5, h6]

theorem convex_six {p : P6} (w : Wide p) (x0 x1 x2 x3 x4 x5 : ℝ) :
    1 / 4 * (x0 ^ 2 + x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2 + x5 ^ 2) ≤
    ((E p).aa * x0 + (E p).ab * x1 + (E p).ac * x2 + (E p).ad * x3 + (E p).ae * x4 + (E p).af * x5) * x0 +
    ((E p).ab * x0 + (E p).bb * x1 + (E p).bc * x2 + (E p).bd * x3 + (E p).be * x4 + (E p).bf * x5) * x1 +
    ((E p).ac * x0 + (E p).bc * x1 + (E p).cc * x2 + (E p).cd * x3 + (E p).ce * x4 + (E p).cf * x5) * x2 +
    ((E p).ad * x0 + (E p).bd * x1 + (E p).cd * x2 + (E p).dd * x3 + (E p).de * x4 + (E p).df * x5) * x3 +
    ((E p).ae * x0 + (E p).be * x1 + (E p).ce * x2 + (E p).de * x3 + (E p).ee * x4 + (E p).ef * x5) * x4 +
    ((E p).af * x0 + (E p).bf * x1 + (E p).cf * x2 + (E p).df * x3 + (E p).ef * x4 + (E p).ff * x5) * x5 := by
  obtain ⟨-, -, ⟨aal, aau⟩, ⟨abl, abu⟩, ⟨acl, acu⟩, ⟨adl, adu⟩, ⟨ael, aeu⟩, ⟨afl, afu⟩, ⟨bbl, bbu⟩, ⟨bcl, bcu⟩, ⟨bdl, bdu⟩, ⟨bel, beu⟩, ⟨bfl, bfu⟩, ⟨ccl, ccu⟩, ⟨cdl, cdu⟩, ⟨cel, ceu⟩, ⟨cfl, cfu⟩, ⟨ddl, ddu⟩, ⟨del, deu⟩, ⟨dfl, dfu⟩, ⟨eel, eeu⟩, ⟨efl, efu⟩, ⟨ffl, ffu⟩⟩ := w
  generalize (E p).aa = aa at *
  generalize (E p).ab = ab at *
  generalize (E p).ac = ac at *
  generalize (E p).ad = ad at *
  generalize (E p).ae = ae at *
  generalize (E p).af = af at *
  generalize (E p).bb = bb at *
  generalize (E p).bc = bc at *
  generalize (E p).bd = bd at *
  generalize (E p).be = be at *
  generalize (E p).bf = bf at *
  generalize (E p).cc = cc at *
  generalize (E p).cd = cd at *
  generalize (E p).ce = ce at *
  generalize (E p).cf = cf at *
  generalize (E p).dd = dd at *
  generalize (E p).de = de at *
  generalize (E p).df = df at *
  generalize (E p).ee = ee at *
  generalize (E p).ef = ef at *
  generalize (E p).ff = ff at *
  have aaq := mul_nonneg (sub_pos.mpr aal).le (sq_nonneg x0)
  have abp := mul_nonneg (sub_pos.mpr abl).le (sq_nonneg ((1 / 2) * x0 + x1))
  have abm := mul_nonneg (sub_pos.mpr abu).le (sq_nonneg ((1 / 2) * x0 - x1))
  have acp := mul_nonneg (sub_pos.mpr acl).le (sq_nonneg (2 * x0 + x2))
  have acm := mul_nonneg (sub_pos.mpr acu).le (sq_nonneg (2 * x0 - x2))
  have adp := mul_nonneg (sub_pos.mpr adl).le (sq_nonneg ((13 / 10) * x0 + x3))
  have adm := mul_nonneg (sub_pos.mpr adu).le (sq_nonneg ((13 / 10) * x0 - x3))
  have aep := mul_nonneg (sub_pos.mpr ael).le (sq_nonneg ((7 / 10) * x0 + x4))
  have aem := mul_nonneg (sub_pos.mpr aeu).le (sq_nonneg ((7 / 10) * x0 - x4))
  have afp := mul_nonneg (sub_pos.mpr afl).le (sq_nonneg ((2 / 5) * x0 + x5))
  have afm := mul_nonneg (sub_pos.mpr afu).le (sq_nonneg ((2 / 5) * x0 - x5))
  have bbq := mul_nonneg (sub_pos.mpr bbl).le (sq_nonneg x1)
  have bcp := mul_nonneg (sub_pos.mpr bcl).le (sq_nonneg (4 * x1 + x2))
  have bcm := mul_nonneg (sub_pos.mpr bcu).le (sq_nonneg (4 * x1 - x2))
  have bdp := mul_nonneg (sub_pos.mpr bdl).le (sq_nonneg ((13 / 5) * x1 + x3))
  have bdm := mul_nonneg (sub_pos.mpr bdu).le (sq_nonneg ((13 / 5) * x1 - x3))
  have bep := mul_nonneg (sub_pos.mpr bel).le (sq_nonneg ((7 / 5) * x1 + x4))
  have bem := mul_nonneg (sub_pos.mpr beu).le (sq_nonneg ((7 / 5) * x1 - x4))
  have bfp := mul_nonneg (sub_pos.mpr bfl).le (sq_nonneg ((4 / 5) * x1 + x5))
  have bfm := mul_nonneg (sub_pos.mpr bfu).le (sq_nonneg ((4 / 5) * x1 - x5))
  have ccq := mul_nonneg (sub_pos.mpr ccl).le (sq_nonneg x2)
  have cdp := mul_nonneg (sub_pos.mpr cdl).le (sq_nonneg ((13 / 20) * x2 + x3))
  have cdm := mul_nonneg (sub_pos.mpr cdu).le (sq_nonneg ((13 / 20) * x2 - x3))
  have cep := mul_nonneg (sub_pos.mpr cel).le (sq_nonneg ((7 / 20) * x2 + x4))
  have cem := mul_nonneg (sub_pos.mpr ceu).le (sq_nonneg ((7 / 20) * x2 - x4))
  have cfp := mul_nonneg (sub_pos.mpr cfl).le (sq_nonneg ((1 / 5) * x2 + x5))
  have cfm := mul_nonneg (sub_pos.mpr cfu).le (sq_nonneg ((1 / 5) * x2 - x5))
  have ddq := mul_nonneg (sub_pos.mpr ddl).le (sq_nonneg x3)
  have dep := mul_nonneg (sub_pos.mpr del).le (sq_nonneg ((7 / 13) * x3 + x4))
  have dem := mul_nonneg (sub_pos.mpr deu).le (sq_nonneg ((7 / 13) * x3 - x4))
  have dfp := mul_nonneg (sub_pos.mpr dfl).le (sq_nonneg ((4 / 13) * x3 + x5))
  have dfm := mul_nonneg (sub_pos.mpr dfu).le (sq_nonneg ((4 / 13) * x3 - x5))
  have eeq := mul_nonneg (sub_pos.mpr eel).le (sq_nonneg x4)
  have efp := mul_nonneg (sub_pos.mpr efl).le (sq_nonneg ((4 / 7) * x4 + x5))
  have efm := mul_nonneg (sub_pos.mpr efu).le (sq_nonneg ((4 / 7) * x4 - x5))
  have ffq := mul_nonneg (sub_pos.mpr ffl).le (sq_nonneg x5)
  have s0 := mul_nonneg (by norm_num : (0:ℝ) ≤ (107823 / 2000)) (sq_nonneg (x0 + (20860 / 107823) * x1 + (-26840 / 107823) * x2 + (37970 / 107823) * x3 + (6280 / 35941) * x4 + (-6540 / 35941) * x5))
  have s1 := mul_nonneg (by norm_num : (0:ℝ) ≤ (6118001857 / 107823000)) (sq_nonneg (x1 + (2930230540 / 6118001857) * x2 + (1032627650 / 6118001857) * x3 + (-1210576515 / 6118001857) * x4 + (-1388987340 / 6118001857) * x5))
  have s2 := mul_nonneg (by norm_num : (0:ℝ) ≤ (961024298452 / 152950046425)) (sq_nonneg (x2 + (6343703372671 / 3844097193808) * x3 + (-1100538040067 / 1922048596904) * x4 + (13854759130703 / 7688194387616) * x5))
  have s3 := mul_nonneg (by norm_num : (0:ℝ) ≤ (31689583771112819 / 4997326351950400)) (sq_nonneg (x3 + (55344665676435330 / 31689583771112819) * x4 + (1082171418620435 / 63379167542225638) * x5))
  have s4 := mul_nonneg (by norm_num : (0:ℝ) ≤ (47140268958968613839 / 3168958377111281900)) (sq_nonneg (x4 + (-59182288167284920315 / 47140268958968613839) * x5))
  have s5 := mul_nonneg (by norm_num : (0:ℝ) ≤ (14948660801656497831559 / 2357013447948430691950)) (sq_nonneg (x5))
  linear_combination aaq + 1 * abp + 1 * abm + (1 / 4) * acp + (1 / 4) * acm + (5 / 13) * adp + (5 / 13) * adm + (5 / 7) * aep + (5 / 7) * aem + (5 / 4) * afp + (5 / 4) * afm + bbq + (1 / 8) * bcp + (1 / 8) * bcm + (5 / 26) * bdp + (5 / 26) * bdm + (5 / 14) * bep + (5 / 14) * bem + (5 / 8) * bfp + (5 / 8) * bfm + ccq + (10 / 13) * cdp + (10 / 13) * cdm + (10 / 7) * cep + (10 / 7) * cem + (5 / 2) * cfp + (5 / 2) * cfm + ddq + (13 / 14) * dep + (13 / 14) * dem + (13 / 8) * dfp + (13 / 8) * dfm + eeq + (7 / 8) * efp + (7 / 8) * efm + ffq + s0 + s1 + s2 + s3 + s4 + s5

/-- The second derivative is at least 1/4 in every direction. -/
theorem convex_bound {p : P6} (w : Wide p) (e : P6) : 1 / 4 * nsq e ≤ ∑ k, hess p e k * e k := by
  rw [nsq, Fin.sum_univ_six, Fin.sum_univ_six]
  exact convex_six w (e 0) (e 1) (e 2) (e 3) (e 4) (e 5)

theorem estimates {p r : P6} (h : InQ p) (k : InQ r) :
    (E p).v + slope p (r - p) + 1 / 8 * nsq (r - p) ≤ (E r).v ∧ 1 / 4 * nsq (r - p) ≤ slope r (r - p) - slope p (r - p) := by
  have q (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) : InQ (fun k => p k + u * (r - p) k) := by
    intro i
    have h1 := abs_le.mp (h i)
    have k1 := abs_le.mp (k i)
    show |p i + u * (r i - p i) - _| ≤ _
    rw [abs_le]
    constructor <;> nlinarith [hu.1, hu.2]
  have line (c d u : ℝ) : HasDerivAt (fun u => c + u * d) d u :=
    (((hasDerivAt_id' u).mul_const d).const_add c).congr_deriv (one_mul d)
  have D (u : ℝ) (hu : u ∈ Icc (0:ℝ) 1) :=
    curve (wide (q u hu)) (fun u k => p k + u * (r - p) k) (r - p) u rfl fun k => line _ _ _
  have t := ray_estimate (fun u => (E fun k => p k + u * (r - p) k).v)
    (fun u => slope (fun k => p k + u * (r - p) k) (r - p)) _ (1 / 4 * nsq (r - p))
    (fun u hu => (D u hu).1)
    (fun u hu => HasDerivAt.fun_sum fun i _ => ((D u hu).2 i).mul_const ((r - p) i))
    (fun u hu => convex_bound (wide (q u hu)) _)
  have e0 : (fun k => p k + 0 * (r - p) k) = p := by funext k; simp
  have e1 : (fun k => p k + 1 * (r - p) k) = r := by funext k; simp
  simp only [e0, e1] at t
  exact ⟨by linarith [t.1], t.2⟩

private theorem deriv_k {p : P6} (h : InQ p) (k : Fin 6) :
    HasDerivAt (fun t => F (Function.update p k t)) (gr p k) (p k) := by
  simp only [F_eqE]
  refine ((curve (wide h) (fun t => Function.update p k t) (Pi.single k 1) (p k) (Function.update_eq_self k p) fun j => ?_).1).congr_deriv ?_
  · by_cases e : j = k
    · subst e
      simp only [Function.update_self, Pi.single_eq_same]
      exact hasDerivAt_id' _
    · simp only [Function.update_of_ne e, Pi.single_eq_of_ne e]
      exact hasDerivAt_const _ _
  · rw [slope, Finset.sum_eq_single k (fun j _ e => by rw [Pi.single_eq_of_ne e, mul_zero]) (fun e => absurd (Finset.mem_univ k) e),
      Pi.single_eq_same, mul_one]

/-- The critical points are the zeros of the gradient. -/
theorem critical_iff {p : P6} : Critical p ↔ InQ p ∧ ∀ k, gr p k = 0 :=
  ⟨fun h => ⟨h.1, fun k => (deriv_k h.1 k).unique (h.2 k)⟩, fun h => ⟨h.1, fun k => h.2 k ▸ deriv_k h.1 k⟩⟩

theorem nsq_zero {e : P6} (h : nsq e ≤ 0) : e = 0 := by
  funext k
  have := (Finset.single_le_sum (fun i _ => sq_nonneg (e i)) (Finset.mem_univ k)).trans h
  exact pow_eq_zero_iff two_ne_zero |>.mp (le_antisymm this (sq_nonneg _))

theorem slope_zero {p : P6} (h : ∀ k, gr p k = 0) (e : P6) : slope p e = 0 :=
  Finset.sum_eq_zero fun k _ => by rw [h k, zero_mul]

theorem critical_unique {p q : P6} (h : Critical p) (k : Critical q) : q = p := by
  obtain ⟨h1, h2⟩ := critical_iff.mp h
  obtain ⟨k1, k2⟩ := critical_iff.mp k
  have e := (estimates h1 k1).2
  rw [slope_zero h2, slope_zero k2] at e
  exact sub_eq_zero.mp (nsq_zero (by linarith))

/-! ## The centre -/

def seeds : Fin 6 → ℕ := ![seedA, seedB, seedC, seedD, seedE, seedF]
/-- The stored centre. -/
def ctr : P6 := fun k => ((seeds k : ℝ) - bi) / 2 ^ pr

theorem ctr_margin : (∀ k, qlo k + 1 / 100000 < ctr k) ∧ ∀ k, ctr k + 1 / 100000 < qhi k := by
  constructor <;> intro k <;> fin_cases k <;>
    norm_num [ctr, seeds, qlo, qhi, seedA, seedB, seedC, seedD, seedE, seedF, pr, bi]

theorem seed_rel {r : ℕ} {p : P6} (h : ∀ k, |p k - ctr k| * 2 ^ pr ≤ r) :
    EnvRel pr bi ⟨(seedA, r, true), (seedB, r, true), (seedC, r, true), (seedD, r, true), (seedE, r, true), (seedF, r, true)⟩ p := by
  have key (k : Fin 6) : |p k * 2 ^ pr - ((seeds k : ℝ) - bi)| ≤ r := by
    have e : p k * 2 ^ pr - ((seeds k : ℝ) - bi) = (p k - ctr k) * 2 ^ pr := by
      rw [ctr, sub_mul, div_mul_cancel₀ _ (by positivity)]
    rw [e, abs_mul, abs_of_pos (by positivity : (0:ℝ) < 2 ^ pr)]
    exact h k
  exact ⟨fun _ => key 0, fun _ => key 1, fun _ => key 2, fun _ => key 3, fun _ => key 4, fun _ => key 5⟩

/-- `2 ^ (-364)`. -/
def ep : ℝ := 1 / 2 ^ 364

theorem mid_slope (k : Fin 6) : |gr ctr k| < 1 / 2 ^ 370 := by
  have H : Has pr bi (benergy ops envMid) E ctr := has_benergy (seed_rel (r := 0) fun k => by simp)
  have c := mid_ok
  simp only [midCheck, Bool.and_eq_true] at c
  obtain ⟨⟨⟨⟨⟨c1, c2⟩, c3⟩, c4⟩, c5⟩, c6⟩ := c
  have e : ((1 : ℕ) : ℝ) / ((2404907604760405225358828131112281116032698930082119547604265954848982041717359046106827774346003151904701415424 : ℕ) : ℝ) = 1 / 2 ^ 370 := by
    norm_num
  rw [← e]
  fin_cases k
  exacts [absQ_sound (by norm_num) c1 H.rel.a, absQ_sound (by norm_num) c2 H.rel.b, absQ_sound (by norm_num) c3 H.rel.c,
    absQ_sound (by norm_num) c4 H.rel.d, absQ_sound (by norm_num) c5 H.rel.e, absQ_sound (by norm_num) c6 H.rel.f]

private theorem slope_abs {p : P6} {M : ℝ} (h : ∀ k, |gr p k| ≤ M) (e : P6) : |slope p e| ≤ M * ∑ k, |e k| := by
  rw [Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun k _ => ?_)
  rw [abs_mul]; exact mul_le_mul_of_nonneg_right (h k) (abs_nonneg _)

theorem exists_near : ∃ p : P6, Critical p ∧ ∀ k, |p k - ctr k| ≤ ep := by
  obtain ⟨m1, m2⟩ := ctr_margin
  have epl : ep < 1 / 1000000 := by norm_num [ep]
  have hs : InQ ctr := inQ_iff.mpr ⟨fun k => by linarith [m1 k], fun k => by linarith [m2 k]⟩
  have half (p q : P6) (hp : InQ p) (hq : InQ q) : (E p).v - (E q).v ≤ 6 * dist p q := by
    have e := (estimates hp hq).1
    have s := slope_abs (fun k => ((wide hp).grad k).le) (q - p)
    have d : ∑ k, |(q - p) k| ≤ 6 * dist p q := by
      refine (Finset.sum_le_card_nsmul _ _ (dist p q) fun k _ => ?_).trans (by simp)
      rw [dist_comm, Pi.sub_apply, ← Real.dist_eq]; exact dist_le_pi_dist q p k
    have n : 0 ≤ nsq (q - p) := Finset.sum_nonneg fun k _ => sq_nonneg _
    linarith [neg_abs_le (slope p (q - p))]
  have cont : ContinuousOn (fun p : P6 => (E p).v) (Icc qlo qhi) := by
    have l : LipschitzOnWith 6 (fun p : P6 => (E p).v) (Icc qlo qhi) := by
      refine LipschitzOnWith.of_dist_le_mul fun p hp q hq => ?_
      rw [Real.dist_eq]
      have h1 := half p q (inQ_iff.mpr hp) (inQ_iff.mpr hq)
      have h2 := half q p (inQ_iff.mpr hq) (inQ_iff.mpr hp)
      rw [dist_comm] at h2
      show |(E p).v - (E q).v| ≤ 6 * dist p q
      exact abs_le.mpr ⟨by linarith, h1⟩
    exact l.continuousOn
  obtain ⟨p, hp, hmin⟩ := (isCompact_Icc : IsCompact (Icc qlo qhi)).exists_isMinOn ⟨ctr, inQ_iff.mp hs⟩ cont
  have low : (E p).v ≤ (E ctr).v := isMinOn_iff.mp hmin ctr (inQ_iff.mp hs)
  have e := (estimates hs (inQ_iff.mpr hp)).1
  have close : ∀ k, |p k - ctr k| ≤ ep := by
    have a1 := slope_abs (fun k => (mid_slope k).le) (p - ctr)
    have a2 := neg_abs_le (slope ctr (p - ctr))
    have a3 := sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := fun k => |(p - ctr) k|)
    simp only [sq_abs, Finset.card_univ, Fintype.card_fin] at a3
    change _ ≤ ((6 : ℕ) : ℝ) * nsq (p - ctr) at a3
    have a4 (k : Fin 6) : |(p - ctr) k| ≤ ∑ k, |(p - ctr) k| :=
      Finset.single_le_sum (f := fun k => |(p - ctr) k|) (fun i _ => abs_nonneg _) (Finset.mem_univ k)
    generalize ∑ k, |(p - ctr) k| = S at *
    have t : S ≤ ep := by
      by_contra! hn
      have eps : (0:ℝ) < 1 / 2 ^ 370 := by positivity
      have e6 : ep = 64 * (1 / 2 ^ 370) := by norm_num [ep]
      rw [e6] at hn
      generalize (1 / 2 ^ 370 : ℝ) = g at *
      have h0 : 0 < S := by linarith
      push_cast at a3
      nlinarith only [mul_pos h0 (sub_pos.mpr hn), mul_pos h0 eps, a1, a2, a3, e, low]
    exact fun k => (a4 k).trans t
  refine ⟨p, critical_iff.mpr ⟨inQ_iff.mpr hp, fun k => ?_⟩, close⟩
  have lm : IsLocalMin (fun t => F (Function.update p k t)) (p k) := by
    have c := abs_le.mp (close k)
    have n : ∀ᶠ t in 𝓝 (p k), t ∈ Icc (qlo k) (qhi k) :=
      Icc_mem_nhds (by linarith [c.1, m1 k]) (by linarith [c.2, m2 k])
    refine n.mono fun t ht => ?_
    simp only [F_eqE]
    have : (E p).v ≤ (E (Function.update p k t)).v := by
      refine isMinOn_iff.mp hmin _ ⟨fun j => ?_, fun j => ?_⟩
      · by_cases h : j = k
        · subst h; rw [Function.update_self]; exact ht.1
        · rw [Function.update_of_ne h]; exact hp.1 j
      · by_cases h : j = k
        · subst h; rw [Function.update_self]; exact ht.2
        · rw [Function.update_of_ne h]; exact hp.2 j
    simpa only [Function.update_eq_self] using this
  exact lm.hasDerivAt_eq_zero (deriv_k (inQ_iff.mpr hp) k)

theorem exists_critical : ∃ p, Critical p := exists_near.imp fun _ h => h.1

/-! ## Digits -/

/-- The small box contains the critical point. -/
theorem near_env {p : P6} (h : Critical p) : EnvRel pr bi envNear p := by
  obtain ⟨r, h', close⟩ := exists_near
  obtain rfl := critical_unique h' h
  refine seed_rel fun k => (mul_le_mul_of_nonneg_right (close k) (by positivity)).trans ?_
  norm_num [ep, pr]

/-- The digits of the critical point and of its energy. -/
theorem digits {p : P6} (h : Critical p) : (∀ k, p0 k < p k ∧ p k < p0 k + 1 / 10 ^ 100) ∧ e0 < F p ∧ F p < e0 + 1 / 10 ^ 100 := by
  have c' := digit_ok
  simp only [digitCheck, Bool.and_eq_true] at c'
  obtain ⟨⟨⟨⟨⟨⟨⟨a1, a2⟩, b1, b2⟩, c1, c2⟩, d1, d2⟩, e1, e2⟩, f1, f2⟩, g1, g2⟩ := c'
  have N := near_env h
  have H : FEnc pr bi (benergy ops envNear).v (E p).v := (has_benergy N).rel.v
  rw [← F_eqE] at H
  have pos : 0 < (10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 : ℕ) := by norm_num
  have up {x : Ball} {r l : ℝ} {n : ℕ} (hx : FEnc pr bi x r) (c1 : gtQ pr bi x n 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 = true)
      (c2 : ltQ pr bi x (n + 1) 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 = true) (e : l = n / 10 ^ 100) : l < r ∧ r < l + 1 / 10 ^ 100 := by
    have h1 := gtQ_sound pos c1 hx
    have h2 := ltQ_sound pos c2 hx
    subst e
    push_cast at h1 h2
    constructor
    · refine lt_of_eq_of_lt ?_ h1; norm_num
    · refine lt_of_lt_of_eq h2 ?_; ring
  have dn {x : Ball} {r l : ℝ} {n : ℕ} (hx : FEnc pr bi x r) (c1 : gtQ pr bi (negB bi x) n 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 = true)
      (c2 : ltQ pr bi (negB bi x) (n + 1) 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 = true) (e : l = -(n + 1) / 10 ^ 100) : l < r ∧ r < l + 1 / 10 ^ 100 := by
    obtain ⟨h1, h2⟩ := up (negB_sound hx) c1 c2 rfl
    subst e
    constructor
    · rw [neg_div, add_div]; linarith
    · rw [neg_div, add_div]; linarith
  refine ⟨fun k => ?_, up H g1 g2 (by norm_num [e0])⟩
  fin_cases k
  · exact up N.a a1 a2 (by norm_num [p0])
  · exact up N.b b1 b2 (by norm_num [p0])
  · exact up N.c c1 c2 (by norm_num [p0])
  · exact dn N.d d1 d2 (by norm_num [p0])
  · exact dn N.e e1 e2 (by norm_num [p0])
  · exact dn N.f f1 f2 (by norm_num [p0])

end
end T23.Ref
