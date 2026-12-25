import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

/-! Definitions of the statement of `Showcase.lean`: configurations of 23 unit vectors, the energy
and the reference family. -/

open scoped BigOperators

namespace T23

abbrev V := EuclideanSpace ℝ (Fin 3)
abbrev Label := Fin 23
abbrev Config := Fin 23 → V

noncomputable def energy (X : Fin 23 → V) : ℝ :=
  ∑ i : Fin 23, ∑ j : Fin 23, if i < j then (‖X i - X j‖)⁻¹ else (0 : ℝ)

def admissible (X : Fin 23 → V) : Prop := Function.Injective X ∧ ∀ i, ‖X i‖ = 1

/-- The family of all orbits of `(p₀,p₁,1)`, `(p₂,p₃,1)`, `(p₄,p₅,1)`, `(1,-1,0)`, `(1,1,1)`, scaled to the sphere, under the
six rotations `v ↦ (m ↦ v (m - k))` and `v ↦ (m ↦ -v (k - m))`, where the coordinates `m` and `k` are numbers modulo 3.
The labels `0..5`, `6..11`, `12..17`, `18..20`, `21..22` belong to the five orbits; the point `i` has `k = i / 2`, and the
rotation is of the first kind for even `i`, of the second kind for odd `i`. -/
noncomputable def conf (p : Fin 6 → ℝ) (i : Fin 23) : V :=
  let v : Fin 3 → ℝ := if i.val < 6 then ![p 0, p 1, 1] else if i.val < 12 then ![p 2, p 3, 1] else
    if i.val < 18 then ![p 4, p 5, 1] else if i.val < 21 then ![1, -1, 0] else ![1, 1, 1]
  let n : ℝ := Real.sqrt (v 0 ^ 2 + v 1 ^ 2 + v 2 ^ 2)
  let k : Fin 3 := Fin.ofNat 3 (i.val / 2)
  WithLp.toLp 2 fun m => (if i.val % 2 = 0 then v (m - k) else -v (k - m)) / n

/-- The energy of the reference family. -/
noncomputable def F (p : Fin 6 → ℝ) : ℝ := energy (conf p)

def Congruent (Y X : Config) : Prop :=
  ∃ (R : V ≃ₗᵢ[ℝ] V) (σ : Equiv.Perm (Fin 23)), ∀ i, Y i = R (X (σ i))

end T23
