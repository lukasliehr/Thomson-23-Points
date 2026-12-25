import T23.CovSound

/-! # A subdivision in several modules: the parts of the tree are checked one by one -/
namespace T23.Cov
open T23.One T23.One.K T23.Cov.K

theorem nd_ok {W : Bool} {R : RW} {P : List Pc} {M : List Au} {D : List ℕ} {k m c c1 c2 : ℕ} {a b : Cv}
    (h : (Nat.blt k 63 && (Nat.blt (loS (sta c k)) m && Nat.blt m (hiS (sta c k)))) = true)
    (h1 : Nat.beq (put c k (Nat.add (loS (sta c k)) (Nat.mul 64 m))) c1 = true) (h2 : Nat.beq (put c k (Nat.add m (Nat.mul 64 (hiS (sta c k))))) c2 = true)
    (t1 : cvK W R P M D a c1 = true) (t2 : cvK W R P M D b c2 = true) : cvK W R P M D (.nd k m a b) c = true := by
  obtain rfl := Nat.eq_of_beq_eq_true h1
  obtain rfl := Nat.eq_of_beq_eq_true h2
  exact Bool.and_eq_true_iff.mpr ⟨h, Bool.and_eq_true_iff.mpr ⟨t1, t2⟩⟩

theorem se_ok {W : Bool} {R : RW} {P : List Pc} {M : List Au} {D : List ℕ} {c : ℕ} {T : Cv} (h : bvK D c = true) (t : cvK W R P M D T c = true) :
    seK W R P M ⟨D, c, T⟩ = true := Bool.and_eq_true_iff.mpr ⟨h, t⟩
/-! ### The border at .98: the intervals up to 20 and up to 21 mean the same -/
/-- `st'` is `st`, where the upper end 20 of an interval may be replaced by 21 -/
def brdK (st st' : ℕ) : Bool := allN (fun k => Nat.beq (loS (sta st k)) (loS (sta st' k)) &&
  (Nat.beq (hiS (sta st k)) (hiS (sta st' k)) || (Nat.beq (hiS (sta st k)) 20 && Nat.beq (hiS (sta st' k)) 21))) 63

theorem Excl.brd {R : RW} {st st' : ℕ} (h : Excl R st) (b : brdK st st' = true) : Excl R st' := by
  intro Y hY A σ f c
  refine h Y hY A σ f fun k hk => ?_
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
#print axioms T23.Cov.Excl.brd
#print axioms T23.Cov.nd_ok
#print axioms T23.Cov.se_ok
