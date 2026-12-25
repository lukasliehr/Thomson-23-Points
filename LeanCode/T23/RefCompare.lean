import T23.RefAlign
import T23.RefStat
import T23.Stationary

/-! The stationary comparison with the reference: the statement, in the labels of `conf`, and its form for minimizers.
The proofs are in `T23/RefCompareA.lean` and `T23/RefCompareB.lean`. -/

namespace T23.Ref
open Finset CaseGeometry
noncomputable section

/-- The hypotheses on the chords of a configuration, labelled as `conf`: every chord is at least `0.6`, the 63 edges of `refRow` are
at most `c`, the other pairs are at least `0.98`. -/
structure Near (c : ℝ) (Y : Config) : Prop where
  far : ∀ i j, i ≠ j → 0.6 ≤ chord Y i j
  edge : ∀ i j, adjacent refRow i j = true → chord Y i j ≤ c
  apart : ∀ i j, i ≠ j → adjacent refRow i j = false → 0.98 ≤ chord Y i j

/-- **The stationary comparison** for the bound `c` of the edges and the bound `g` of the Gram distance. -/
def Compare (c g : ℝ) : Prop := ∀ p, Critical p → ∀ Y : Config, admissible Y → stationary Y → Near c Y →
  gram (conf p) Y ≤ g → energy (conf p) < energy Y ∨ Congruent Y (conf p)

/-- Smaller windows and a smaller distance. -/
theorem Compare.mono {c c' g g' : ℝ} (H : Compare c g) (hc : c' ≤ c) (hg : g' ≤ g) : Compare c' g' :=
  fun p h Y hY sy n k => H p h Y hY sy ⟨n.far, fun i j e => (n.edge i j e).trans hc, n.apart⟩ (k.trans hg)

/-- The form for minimizers. -/
theorem Compare.minimizer {c g : ℝ} (H : Compare c g) {p : Fin 6 → ℝ} (h : Critical p) {Y : Config}
    (hY : minimizes Y) (n : Near c Y) (hg : gram (conf p) Y ≤ g) : Congruent Y (conf p) := by
  rcases H p h Y hY.1 (stationary_of_minimizes hY) n hg with e | e
  · exact absurd (hY.2 _ h.admissible) (not_le.mpr e)
  · exact e

/-- A minimizer whose hull is the reference hull after the relabelling `σ`, with edges of length at most `c`, satisfies the hypotheses. -/
theorem near_of_hull (h7 : S07) (h11 : S11) {c : ℝ} {Y : Config} (hY : minimizes Y) (A : Faceted Y)
    {σ : Equiv.Perm Label} (e : ∀ i j, adjacent A.mask (σ i) (σ j) = adjacent refRow i j)
    (hc : ∀ i j, adjacent refRow i j = true → chord Y (σ i) (σ j) ≤ c) : Near c (Y ∘ σ) := by
  have ne : ∀ {i j : Label}, i ≠ j → σ i ≠ σ j := fun h => σ.injective.ne h
  have ed : ∀ i j, Contact Y (σ i) (σ j) → adjacent refRow i j = true := fun i j h => by
    have := h11 Y hY A (σ i) (σ j) h
    rwa [Faceted.Edge, e] at this
  refine ⟨fun i j hij => le_trans (by norm_num) ((h7 Y hY).2 _ _ (ne hij)).le, hc, fun i j hij hr => ?_⟩
  by_contra h
  exact Bool.false_ne_true (hr.symm.trans (ed i j ⟨ne hij, (not_le.mp h).le.trans (by norm_num)⟩))

end
end T23.Ref
