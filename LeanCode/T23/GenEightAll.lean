import T23.EightDeg
import T23.ClassDe00
import T23.ClassDe01
import T23.ClassDe10
import T23.ClassDe11
import T23.ClassDe20
import T23.ClassDe21
import T23.ClassDe30
import T23.ClassDe31
import T23.ClassDe40
import T23.ClassDe41
import T23.ClassDe50
import T23.ClassDe51

/-! # The searched classes with one vertex of degree 8

Each class (number of vertices of degree 4, number of vertices of degree 7) of `C8.srch8` has a complete list of hulls (`T23.Gen.E<ab>.among`),
and every hull of the list is excluded (`T23.ClassDe<ab>.done`). -/
namespace T23.Gen

/-- **No hull of a minimizer has one vertex of degree 8, all other degrees at most 7 and numbers (n4, n7) in the list `C8.srch8`.**
This is the field `eight` of `T23.OpenHulls`. -/
theorem eight (h07 : Known) : ∀ p ∈ C8.srch8, C8.Shut8 fun x y z => z = 1 ∧ (x, y) = p := by
  intro p hp
  simp only [C8.srch8, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ClassDe00.done h07
  · exact ClassDe10.done h07
  · exact ClassDe20.done h07
  · exact ClassDe30.done h07
  · exact ClassDe40.done h07
  · exact ClassDe50.done h07
  · exact ClassDe01.done h07
  · exact ClassDe11.done h07
  · exact ClassDe21.done h07
  · exact ClassDe31.done h07
  · exact ClassDe41.done h07
  · exact ClassDe51.done h07

end T23.Gen
#print axioms T23.Gen.eight
