import T23.GenGood

/-! # The test of a long list of hulls in several modules -/
namespace T23.Gen

/-- the first `m` hulls of the list are good -/
def GoodTo (H m : ℕ) : Prop := ∀ k < m, darts 42 (hullAt H k) 0 = true
theorem GoodTo.nil {H : ℕ} : GoodTo H 0 := fun _ h => absurd h (by omega)
theorem GoodTo.snoc {H a c : ℕ} (h : GoodTo H a) (g : goodHulls H c a = true) : GoodTo H (a + c) := fun k hk => by
  rcases Nat.lt_or_ge k a with l | l
  · exact h k l
  · exact goodHulls_ok g k l hk
theorem GoodTo.all {H m : ℕ} (h : GoodTo H m) : goodHulls H m 0 = true := goodHulls_of fun j hj => by rw [zero_add]; exact h j hj

end T23.Gen
#print axioms T23.Gen.GoodTo.all
