import T23.RefSym

/-! The symmetry group of the critical configuration: the images of the points 18, 19, 22 determine a map, and the
inner products with a point of the first orbit leave six possible images. -/

namespace T23.Ref
open Finset CAP CAP.Interval
open scoped RealInnerProductSpace
noncomputable section
variable {p : P6}

/-- The enclosure of an inner product, with numerals as arguments. -/
def ballIP (i j : ℕ) : Ball :=
  frcN (ob i) fun o => frcN (ob j) fun q => frcN (tn2 i j) fun t => frcN (sg2 i j) fun s => (bdot ops envNear o q t s).v

theorem ballIP_sound (h : Critical p) (i j : Fin 23) : FEnc pr bi (ballIP i j) ⟪conf p i, conf p j⟫ := by
  have H := fenc_inner h i j
  rw [ballIP, frcN_eq, frcN_eq, frcN_eq, frcN_eq]
  exact H

/-- The inner products of the pairs `i, j` and `k, l` differ. -/
def farP (i j k l : ℕ) : Bool :=
  (fun u : Ball => gtQ pr bi u 1 10000 || gtQ pr bi (negB bi u) 1 10000) (ops.sub (ballIP i j) (ballIP k l))

theorem farP_sound (h : Critical p) {i j k l : Fin 23} (e : farP i j k l = true) :
    ⟪conf p i, conf p j⟫ ≠ ⟪conf p k, conf p l⟫ := by
  intro z
  have H := fsub_sound (ballIP_sound h i j) (ballIP_sound h k l)
  rw [z, sub_self] at H
  rw [farP, Bool.or_eq_true] at e
  rcases e with e | e
  · have := gtQ_sound (by norm_num) e H
    norm_num at this
  · have := gtQ_sound (by norm_num) e (negB_sound H)
    norm_num at this

set_option maxRecDepth 100000 in
theorem frame_complete : ∀ i j : Fin 23, i ≠ j → farP i j 18 19 = false →
    ∀ k : Fin 23, i ≠ k → j ≠ k → farP i k 18 22 = false → farP j k 19 22 = false →
    ∀ l : Fin 23, farP i l 18 0 = false → farP j l 19 0 = false → farP k l 22 0 = false →
    ∃ q : Key, perm q 18 = i ∧ perm q 19 = j ∧ perm q 22 = k ∧ perm q 0 = l := by decide +kernel

/-- The images of the points 18, 19, 22 determine a linear map. -/
theorem landmark_ext (p : P6) (R S : V ≃ₗᵢ[ℝ] V) (h0 : R (conf p 18) = S (conf p 18))
    (h1 : R (conf p 19) = S (conf p 19)) (h2 : R (conf p 22) = S (conf p 22)) : R = S := by
  have r3 := (rR_pos p (show 3 < 5 by norm_num)).ne'
  have r4 := (rR_pos p (show 4 < 5 by norm_num)).ne'
  obtain ⟨a0, a1, a2⟩ := conf18 p
  obtain ⟨b0, b1, b2⟩ := conf19 p
  apply DFunLike.ext
  intro v
  have dec : v = (((v 0 + v 1 + v 2) / 3 - v 1) / rR p 3) • conf p 18 + ((v 2 - (v 0 + v 1 + v 2) / 3) / rR p 3) • conf p 19 +
      ((v 0 + v 1 + v 2) / 3 / rR p 4) • conf p 22 := by
    apply ext3
    · show v 0 = _ * conf p 18 0 + _ * conf p 19 0 + _ * conf p 22 0
      rw [a0, b0, conf22]; field_simp; ring
    · show v 1 = _ * conf p 18 1 + _ * conf p 19 1 + _ * conf p 22 1
      rw [a1, b1, conf22]; field_simp; ring
    · show v 2 = _ * conf p 18 2 + _ * conf p 19 2 + _ * conf p 22 2
      rw [a2, b2, conf22]; field_simp; ring
  rw [dec]
  simp only [map_add, map_smul, h0, h1, h2]

/-- Every symmetry of the critical configuration is one of the six maps. -/
theorem sym_classified (h : Critical p) (R : V ≃ₗᵢ[ℝ] V)
    (hR : Set.range (R ∘ conf p) = Set.range (conf p)) : ∃ k, R = symMap k := by
  have hh (i : Fin 23) : ∃ l, R (conf p i) = conf p l := by
    have hm : R (conf p i) ∈ Set.range (conf p) := by rw [← hR]; exact ⟨i, rfl⟩
    obtain ⟨l, hl⟩ := hm
    exact ⟨l, hl.symm⟩
  choose σ hσ using hh
  have hs : Function.Injective σ := fun i j e =>
    h.admissible.1 (R.injective ((hσ i).trans ((congrArg (conf p) e).trans (hσ j).symm)))
  have g (i j : Fin 23) : farP (σ i) (σ j) i j = false := by
    rw [← Bool.not_eq_true]
    refine fun e => farP_sound h e ?_
    rw [← hσ, ← hσ, R.inner_map_map]
  obtain ⟨q, q0, q1, q2, -⟩ := frame_complete (σ 18) (σ 19) (hs.ne (by decide)) (g 18 19) (σ 22) (hs.ne (by decide)) (hs.ne (by decide))
    (g 18 22) (g 19 22) (σ 0) (g 18 0) (g 19 0) (g 22 0)
  exact ⟨q, landmark_ext p _ _ ((hσ 18).trans (by rw [← q0]; exact (act p q 18).symm))
    ((hσ 19).trans (by rw [← q1]; exact (act p q 19).symm)) ((hσ 22).trans (by rw [← q2]; exact (act p q 22).symm))⟩

theorem sym_preserves (p : P6) (k : Key) : Set.range (symMap k ∘ conf p) = Set.range (conf p) := by
  have e : symMap k ∘ conf p = conf p ∘ perm k := funext (act p k)
  rw [e]
  exact (Finite.injective_iff_surjective.mp (perm_inj k)).range_comp _

theorem _root_.T23.Critical.symmetries (h : Critical p) (R : V ≃ₗᵢ[ℝ] V) :
    Set.range (R ∘ conf p) = Set.range (conf p) ↔ Symm6 R := by
  constructor
  · intro hR
    obtain ⟨⟨k, s⟩, rfl⟩ := sym_classified h R hR
    cases s
    · exact ⟨k, .inl fun v m => rfl⟩
    · exact ⟨k, .inr fun v m => rfl⟩
  · rintro ⟨k, hR | hR⟩
    · rw [show R = symMap (k, false) from DFunLike.ext _ _ fun v => PiLp.ext (hR v)]; exact sym_preserves p _
    · rw [show R = symMap (k, true) from DFunLike.ext _ _ fun v => PiLp.ext (hR v)]; exact sym_preserves p _

end
end T23.Ref
