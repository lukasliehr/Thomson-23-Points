import T23.GenWScale
import T23.GenBlk

/-! # The weighted search with a list of hulls in blocks -/

noncomputable section
namespace T23.GenW
open T23.Gen

/-- A weighted search with a list in blocks is a search with one long list. -/
theorem SearchV.blk {D E : List Gen.Cls} {J : List ℕ → ℕ → Bool} {C : Gen.Cls} {N : List ℕ} {T : Tr} {n : ℕ}
    (h : SearchV E (orJ (sumJ D) (orJ J (hullJB T n))) C N) : SearchV E (orJ (sumJ D) (orJ J (hullJ (listB T n) n))) C N := by
  have s : Sub (orJ (sumJ D) (orJ J (hullJB T n))) (orJ (sumJ D) (orJ J (hullJ (listB T n) n))) := (Sub.refl _).or ((Sub.refl _).or (hullJB_sub T n))
  exact fun T c I v n1 n2 => h T c I v (s.never n1) (s.never n2)
end T23.GenW
#print axioms T23.GenW.SearchV.blk
