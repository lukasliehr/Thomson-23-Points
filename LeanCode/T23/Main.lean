import T23.Rows

/-! # The main theorem from the statements of the parts -/

namespace T23
open Finset CaseGeometry

/-- A minimizer is congruent to the reference configuration. -/
theorem minimizer_congruent (h19 : S19) {FL : List ℕ} (hs : SHull FL) (ho : SOut FL) (hn : SNear)
    {Y : Config} (hy : minimizes Y) {p : Fin 6 → ℝ} (cr : Critical p) : Congruent Y (conf p) := by
  let A := chooseFacets hy.1 (by norm_num : (0 : ℝ) ≤ cap%) (h19 Y hy)
  obtain ⟨r, hr, row⟩ := hs Y hy A
  rcases ho r hr with e | no
  · obtain ⟨σ, h, g, H, near, le⟩ := hn Y hy A (e ▸ row) p cr
    exact congruent_perm σ (H.minimizer cr (minimizes_perm hy σ) near le)
  · exact absurd row (no Y hy A)

theorem main (h06 : S06) (h19 : S19) {FL : List ℕ} (hs : SHull FL) (ho : SOut FL) (hn : SNear) : Thm23 := by
  obtain ⟨p, cr, un, dg, e1, e2, ad, sy⟩ := h06
  refine ⟨p, cr, un, dg, e1, e2, ad, fun Y hy => ?_, sy⟩
  obtain ⟨Z, hz⟩ := exists_minimizer Y hy
  have e : energy Z = F p := energy_congruent (minimizer_congruent h19 hs ho hn hz cr)
  refine ⟨e ▸ hz.2 Y hy, fun h => ?_, fun h => energy_congruent h⟩
  exact minimizer_congruent h19 hs ho hn ⟨hy, fun W hw => h ▸ e ▸ hz.2 W hw⟩ cr

end T23
#print axioms T23.main
