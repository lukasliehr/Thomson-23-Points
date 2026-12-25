import T23.CovJoin

/-! # The border at .98 for the Gram bound: `Excl.brd` of `T23/CovJoin.lean` for `Bound` -/
namespace T23.Cov
open T23.One T23.One.K T23.Cov.K

theorem Bound.brd {R : RW} {t : List ℕ} {st st' : ℕ} (h : Bound R t st) (g : Nat.ble (gR st) (gR st') = true) (b : brdK st st' = true) : Bound R t st' := by
  intro Y hY A σ f c
  refine lt_of_lt_of_le (h Y hY A σ f fun k hk => ?_) (div_le_div_of_nonneg_right (Nat.cast_le.mpr (Nat.le_of_ble_eq_true g)) (by norm_num))
  obtain ⟨b1, b2⟩ := (Bool.and_eq_true _ _).mp (allN_all b k hk)
  have b1 := Nat.eq_of_beq_eq_true b1
  have c := c k hk
  rcases (Bool.or_eq_true _ _).mp b2 with b2 | b2
  · have b2 := Nat.eq_of_beq_eq_true b2
    unfold Cell at c ⊢
    rwa [b1, b2]
  · obtain ⟨b2, b3⟩ := (Bool.and_eq_true _ _).mp b2
    have b2 := Nat.eq_of_beq_eq_true b2
    have b3 := Nat.eq_of_beq_eq_true b3
    unfold Cell at c ⊢
    rw [b3] at c
    rw [b1, b2]
    rcases c with ⟨_, c, _⟩ | ⟨a, l, u, _⟩
    · exact absurd c (by norm_num)
    · exact .inr ⟨a, l, u, fun g => absurd g (by norm_num)⟩
end T23.Cov
#print axioms T23.Cov.Bound.brd
