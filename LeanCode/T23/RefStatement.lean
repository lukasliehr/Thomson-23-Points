import T23.Model

/-! # The statements about the reference configuration

`S06` (A06 of the blueprint), proved in `T23/RefMain.lean`, and the main theorem in the notation of `T23/Model.lean`. -/

namespace T23
noncomputable section

/-- The critical points of the energy of the reference family in a small box. -/
def Critical (p : Fin 6 → ℝ) : Prop :=
  (∀ k, |p k - (![609, 2450, 8006, -3804, -2106, -5111] : Fin 6 → ℝ) k / 10 ^ 4| ≤ 1 / 10 ^ 4) ∧
    ∀ k, HasDerivAt (fun t => F (Function.update p k t)) 0 (p k)

/-- Lower ends of intervals of length `10^(-100)` for the parameters and for the energy. -/
def p0 : Fin 6 → ℝ := fun k => (![
  609098888350978647286694411417828909914215298696054655954592199580130366586544277124320028619279589,
  2450017884714105313881444284747400053193722623353607690537858307625250142667293908626664019627356233,
  8006073227069755445188109211196186838767026835325596844235499793171063923244497229424899138599593367,
  -3804135667424009050201086394482172576906529506286020030823020322896226221224063512220753377468501214,
  -2105769837926011398657864985415949525248273857431580715634896344874241819885474740373403246804107520,
  -5110721150687665338761868842310396579466187084490277739823901531457327417111868246534491356645249672] : Fin 6 → ℝ) k / 10 ^ 100
def e0 : ℝ := 2039301906628785361625711746375921873625629992865384612333789737795671338727815034909012213560492584470 / 10 ^ 100

/-- The maps of the symmetry group: three rotations by cyclic permutations of the axes and three half-turns. -/
def Symm6 (R : V ≃ₗᵢ[ℝ] V) : Prop :=
  ∃ k : Fin 3, (∀ (v : V) (m : Fin 3), R v m = v (m - k)) ∨ ∀ (v : V) (m : Fin 3), R v m = -v (k - m)

/-- A06 with the digits of T01. -/
def S06 : Prop := ∃ p : Fin 6 → ℝ, Critical p ∧ (∀ q, Critical q → q = p) ∧
  (∀ k, p0 k < p k ∧ p k < p0 k + 1 / 10 ^ 100) ∧ e0 < F p ∧ F p < e0 + 1 / 10 ^ 100 ∧ admissible (conf p) ∧
  ∀ R : V ≃ₗᵢ[ℝ] V, Set.range (R ∘ conf p) = Set.range (conf p) ↔ Symm6 R

/-- The statement of the main theorem (`Showcase.lean`, `Challenge.lean`): `S06`, and the configuration is the unique minimizer
of the energy up to orthogonal maps and relabelling. -/
def Thm23 : Prop := ∃ p : Fin 6 → ℝ, Critical p ∧ (∀ q, Critical q → q = p) ∧
  (∀ k, p0 k < p k ∧ p k < p0 k + 1 / 10 ^ 100) ∧ e0 < F p ∧ F p < e0 + 1 / 10 ^ 100 ∧ admissible (conf p) ∧
  (∀ Y : Config, admissible Y → F p ≤ energy Y ∧ (energy Y = F p ↔ Congruent Y (conf p))) ∧
  ∀ R : V ≃ₗᵢ[ℝ] V, Set.range (R ∘ conf p) = Set.range (conf p) ↔ Symm6 R

end
end T23
