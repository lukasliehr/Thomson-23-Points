import T23.CovSound

/-! # One start box is impossible: its own pieces and its own subdivision

With `excl_of_cover` every start box of a hull gets its own theorem `Excl`; the start boxes are then the pieces of a trivial cover (`out_of_rowList`).
So an entry of a row list that comes later changes nothing that is built. -/
namespace T23.Cov
open T23.One T23.One.K CaseGeometry T23.Cov.K

theorem excl_of_cover {r : ℕ} {R : RW} (ok : Ok r R) {P : List Pc} {M : List Au} (hM : ∀ m ∈ M, auK R m = true) (hP : ∀ p ∈ P, pcK p = true)
    {s : Se} (hS : seK false R P M s = true) (X : ∀ p ∈ P, Excl R p.st) : Excl R s.c := by
  intro Y hY A σ f cc
  obtain ⟨h1, h2⟩ := Bool.and_eq_true_iff.mp hS
  obtain ⟨p, hp, g, ga, gc⟩ := cv_sound (W := false) (Y := Y) (σ := σ) ok hM hP nofun s.T s.c h2 cc (box_inv h1)
  exact X p hp _ hY A (g.trans σ) (fun i j => by rw [Equiv.trans_apply, Equiv.trans_apply, f, ga]) gc
end T23.Cov
#print axioms T23.Cov.excl_of_cover
