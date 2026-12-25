import T23.CovRow
import T23.CovList

/-! # A hull is impossible: from a list of long and short edges and a cover of its start boxes -/
noncomputable section
namespace T23.Cov
open T23.One T23.One.K CaseGeometry T23.Cov.K

/-- every entry of the list `K` lies in a start box -/
def entK (R : RW) (es : List (Label × Label)) (K : List (ℕ × ℕ)) (S : List Se) : Bool := K.all fun p => S.any fun s => boxK R es p s.c

theorem out_of_rowList {r : ℕ} {R : RW} (ok : Ok r R) {es : List (Label × Label)} {K : List (ℕ × ℕ)} (H : HC1.RowList r es K)
    {P : List Pc} {M : List Au} {S : List Se} (hM : ∀ m ∈ M, auK R m = true) (hP : ∀ p ∈ P, pcK p = true) (hS : ∀ s ∈ S, seK false R P M s = true)
    (h : entK R es K S = true) (X : ∀ p ∈ P, Excl R p.st) : Out r :=
  out_of_cover ok hM hP (W := false) nofun hS (Starts.of_rowList ok H fun p hp => by
    obtain ⟨s, hs, t⟩ := List.any_eq_true.mp (List.all_eq_true.mp h p hp)
    exact ⟨s.c, List.mem_map_of_mem hs, t⟩) X
end T23.Cov
#print axioms T23.Cov.out_of_rowList
