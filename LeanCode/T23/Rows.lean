import T23.RefCompare

/-! # The statements about the hull of a minimizer that the main theorem needs

`FL` is the list of the hulls that are left after the search; one of them is the hull `Ref.refRow` of the reference configuration. -/
noncomputable section
namespace T23
open CaseGeometry

/-- The hull is the given one, after a relabelling. -/
def IsRow {Y : Config} (A : Faceted Y) (r : ℕ) : Prop :=
  ∃ σ : Equiv.Perm Label, ∀ i j, adjacent A.mask (σ i) (σ j) = adjacent r i j

/-- The hull of every minimizer is a row of the list. The same as `T23.Gen.AllRows`. -/
def SHull (FL : List ℕ) : Prop := ∀ Y, minimizes Y → ∀ A : Faceted Y, ∃ r ∈ FL, IsRow A r
/-- The hull `r` is impossible for a minimizer. -/
def Out (r : ℕ) : Prop := ∀ Y, minimizes Y → ∀ A : Faceted Y, ¬ IsRow A r
/-- All rows of the list except the reference hull are impossible. -/
def SOut (FL : List ℕ) : Prop := ∀ r ∈ FL, r = Ref.refRow ∨ Out r
/-- A minimizer with the reference hull is so near the reference configuration that a stationary comparison applies. -/
def SNear : Prop := ∀ Y, minimizes Y → ∀ A : Faceted Y, IsRow A Ref.refRow → ∀ p, Critical p →
  ∃ (σ : Equiv.Perm Label) (h g : ℝ), Ref.Compare h g ∧ Ref.Near h (Y ∘ σ) ∧ Ref.gram (conf p) (Y ∘ σ) ≤ g

/-- Two sides `a b`, `a c` of a face of a minimizer with the hull `r` are not both longer than `con%`. -/
def Cov.NoTwo (r : ℕ) : Prop :=
  ∀ Y, minimizes Y → ∀ A : Faceted Y, IsRow A r → ∀ a b c, A.Edge a b → A.Edge a c → A.Edge b c → chord Y a b ≤ con% ∨ chord Y a c ≤ con%

/-- The 24 edges of the orbits 7 to 10 (chords .8101, .8440, .8661, .8791), those of orbit 8 and those of orbit 9; format of `Ref.refRow`. -/
def Cov.freeRow : ℕ := 0x54000000a8000000918000004a100000246000008000000040000000200000001000000008000000040003200000049000000248000005040000028200000441000000800000010000000100000000400000004000000080000
def Cov.row8 : ℕ := 0x180000002100000006000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000800000010000000100000000400000004000000080000
def Cov.row9 : ℕ := 0x9000000048000000240000000000000000000000000000000000000000000000000001000000008000000040000001000000008000000040000000000000000000000000000000000000000000000000000
/-- An edge of the orbits 0 to 6 of the reference hull is not longer than `con%`. -/
def Cov.ShortRef : Prop :=
  ∀ Y, minimizes Y → ∀ (A : Faceted Y) (σ : Equiv.Perm Label), (∀ i j, adjacent A.mask (σ i) (σ j) = adjacent Ref.refRow i j) →
    ∀ i j, adjacent Ref.refRow i j = true → adjacent Cov.freeRow i j = false → chord Y (σ i) (σ j) ≤ con%
/-- In a face `a b c` of the reference hull with `a b` in orbit 8 and `a c` in orbit 9 these two sides are not both longer than `con%`. -/
def Cov.NotBoth : Prop :=
  ∀ Y, minimizes Y → ∀ (A : Faceted Y) (σ : Equiv.Perm Label), (∀ i j, adjacent A.mask (σ i) (σ j) = adjacent Ref.refRow i j) →
    ∀ a b c, adjacent Cov.row8 a b = true → adjacent Cov.row9 a c = true → adjacent Ref.refRow b c = true →
      chord Y (σ a) (σ b) ≤ con% ∨ chord Y (σ a) (σ c) ≤ con%

/-- the test of the faces: two sides of a face are in the orbits 0 to 6 except for one, or they are of the orbits 8 and 9 -/
def Cov.oneFree (a b c : Label) : Bool := !(adjacent Ref.refRow a b && (adjacent Ref.refRow a c && adjacent Ref.refRow b c)) ||
  ((!adjacent Cov.freeRow a b || !adjacent Cov.freeRow a c) || ((adjacent Cov.row8 a b && adjacent Cov.row9 a c) || (adjacent Cov.row9 a b && adjacent Cov.row8 a c)))
theorem Cov.oneFree_ok : ∀ a b c : Label, Cov.oneFree a b c = true := by decide +kernel
theorem Cov.ref_sym : ∀ i j : Label, adjacent Ref.refRow i j = adjacent Ref.refRow j i := by decide +kernel

/-- **No face of the reference hull has two long sides.** -/
theorem Cov.noTwo (hs : Cov.ShortRef) (hb : Cov.NotBoth) : Cov.NoTwo Ref.refRow := by
  rintro Y hY A ⟨σ, f⟩ a b c ab ac bc
  obtain ⟨a, rfl⟩ := σ.surjective a
  obtain ⟨b, rfl⟩ := σ.surjective b
  obtain ⟨c, rfl⟩ := σ.surjective c
  have ab := (f a b).symm.trans ab
  have ac := (f a c).symm.trans ac
  have bc := (f b c).symm.trans bc
  have t := Cov.oneFree_ok a b c
  unfold Cov.oneFree at t
  rw [ab, ac, bc] at t
  simp only [Bool.and_self, Bool.not_true, Bool.false_or, Bool.or_eq_true, Bool.not_eq_true', Bool.and_eq_true] at t
  rcases t with (t | t) | (⟨t, u⟩ | ⟨t, u⟩)
  · exact .inl (hs Y hY A σ f a b ab t)
  · exact .inr (hs Y hY A σ f a c ac t)
  · exact hb Y hY A σ f a b c t u bc
  · exact (hb Y hY A σ f a c b u t ((Cov.ref_sym c b).trans bc)).symm

/-- With the reference hull as the only row nothing has to be excluded. -/
theorem SOut.one : SOut [Ref.refRow] := fun _ h => .inl (List.mem_singleton.mp h)

theorem energy_perm (Y : Config) (σ : Equiv.Perm Label) : energy (Y ∘ σ) = energy Y :=
  energy_congruent ⟨LinearIsometryEquiv.refl ℝ V, σ, fun _ => rfl⟩
theorem minimizes_perm {Y : Config} (h : minimizes Y) (σ : Equiv.Perm Label) : minimizes (Y ∘ σ) :=
  ⟨⟨h.1.1.comp σ.injective, fun i => h.1.2 (σ i)⟩, fun Z hz => (energy_perm Y σ).trans_le (h.2 Z hz)⟩
theorem congruent_perm {X Y : Config} (σ : Equiv.Perm Label) (h : Congruent (Y ∘ σ) X) : Congruent Y X := by
  obtain ⟨R, τ, e⟩ := h
  exact ⟨R, σ.symm.trans τ, fun i => by simpa using e (σ.symm i)⟩

end T23
