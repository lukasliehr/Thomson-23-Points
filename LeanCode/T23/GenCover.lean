import T23.GenCoverK
import T23.GenRoot

/-! # `cover` from its four parts -/
namespace T23.Gen

theorem mark_eq {q : ℕ} : ∀ (n P M : ℕ), ∃ M', ∀ k : ℕ → Bool, mark q n P M k = k M'
  | 0, _, M => ⟨M, fun _ => rfl⟩
  | n + 1, P, M => by
    obtain ⟨M', h⟩ := mark_eq (q := q) n (rot4 q P) (Nat.lor M (Nat.shiftLeft 1 P))
    exact ⟨M', fun k => h k⟩
theorem marks_eq {h q : ℕ} : ∀ (R : List (List ℕ)) (M : ℕ), ∃ M', ∀ k : ℕ → Bool, marks h q R M k = k M'
  | [], M => ⟨M, fun _ => rfl⟩
  | r :: R, M => by
    obtain ⟨M1, h1⟩ := mark_eq (q := q) h (nm4 r) M
    obtain ⟨M2, h2⟩ := mark_eq (q := q) h (nm4 r.reverse) M1
    obtain ⟨M3, h3⟩ := marks_eq (h := h) (q := q) R M2
    refine ⟨M3, fun k => ?_⟩
    have e : marks h q (r :: R) M k = mark q h (nm4 r) M (fun M' => mark q h (nm4 r.reverse) M' fun M'' => marks h q R M'' k) := rfl
    rw [e, h1, h2, h3]

/-- **All words from the words with one first letter** -/
theorem cover_split {t0 : Tr} {B : ℕ} {N : List ℕ} {R : List (List ℕ)} {n : ℕ} (g : goodR R (n + 1) = true) (h4 : cover1 t0 B N R n 4 = true)
    (h5 : cover1 t0 B N R n 5 = true) (h6 : cover1 t0 B N R n 6 = true) (h7 : cover1 t0 B N R n 7 = true) : cover t0 B N R (n + 1) = true := by
  refine and_iff.mpr ⟨g, ?_⟩
  obtain ⟨M, e⟩ := marks_eq (h := n + 1) (q := 4 ^ n) R 0
  have h4 := (e _).symm.trans h4; have h5 := (e _).symm.trans h5; have h6 := (e _).symm.trans h6; have h7 := (e _).symm.trans h7
  refine (e _).trans ?_
  exact and_iff.mpr ⟨h4, and_iff.mpr ⟨h5, and_iff.mpr ⟨h6, h7⟩⟩⟩

end T23.Gen
#print axioms T23.Gen.cover_split
