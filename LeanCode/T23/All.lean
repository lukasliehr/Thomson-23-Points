import T23.CovRow
import T23.EightAll
import T23.ClassAll

/-! # The main theorem from its parts

`thomson23_of`: the facts `Known` on minimizers (proved in `T23/KnownAll.lean` and `T23/TwoS15.lean`) and the inputs of the structure `Open` give the main theorem.
`T23/End.lean` puts in the proved parts. -/
namespace T23
open T23.Gen

/-- The hull of every minimizer is one of the rows `FL`. -/
structure OpenHulls (FL : List ℕ) : Prop where
  /-- searches: a class of the list with one vertex of degree 8 is impossible -/
  eight : Known → ∀ p ∈ C8.srch8, C8.Shut8 fun x y z => z = 1 ∧ (x, y) = p
  /-- searches: the hulls of a class of the list with all degrees at most 7 are rows of `FL` -/
  search : Known → ∀ p ∈ srch7, Done FL fun x y => x = p.1 ∧ y = p.2

theorem OpenHulls.rows {FL : List ℕ} (H : OpenHulls FL) (kn : Known) : SHull FL :=
  rows7 kn (C8.sdeg (C8.parts kn (H.eight kn))) (H.search kn)

/-- The inputs on the hulls, for the list `FL` of the hulls that no test for many hulls excludes. -/
structure Open (FL : List ℕ) : Prop where
  hulls : OpenHulls FL
  /-- the reference hull: the row, the pieces (each impossible or with the Gram bound) and their cover -/
  ref : ∃ R t P M S, Cov.Pieces R t P M S
  /-- the other hulls of the list: impossible (`Cov.out_of_full`) or near the reference (`Cov.nearRow_of_cover`) -/
  near : Known → ∀ r ∈ FL, r ≠ Ref.refRow → NearRow r

theorem thomson23_of (kn : Known) {FL : List ℕ} (H : Open FL) : Thm23 := by
  refine main_of_rows kn (H.hulls.rows kn) fun r hr => ?_
  by_cases e : r = Ref.refRow
  · obtain ⟨R, t, P, M, S, D⟩ := H.ref
    exact e ▸ NearRow.ref (D.near kn)
  · exact H.near kn r hr e

end T23
#print axioms T23.thomson23_of
