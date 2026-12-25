import T23.EightDeg
import T23.EightNine
import T23.EightMult
import T23.EightP3
import T23.EightQ60
import T23.EightQ61
import T23.EightQ71
import T23.EightQ02
import T23.EightQ22
import T23.EightQ32
import T23.EightQ42
import T23.EightQ52
import T23.EightQ62

/-! # The certificates for degrees at least 8: everything outside the searched classes `srch8` -/
namespace T23.C8
open T23.CaseGeometry Finset
open scoped Classical

/-- the rectangles `[a, b, c, d]`, `a ≤ n4 ≤ b`, `c ≤ n7 ≤ d`, with one vertex of degree 8 that are excluded by certificates -/
def rects : List (ℕ × ℕ × ℕ × ℕ) := [(0, 23, 3, 23), (6, 7, 0, 0), (6, 6, 1, 1), (7, 7, 1, 1), (0, 1, 2, 2), (2, 2, 2, 2), (3, 3, 2, 2), (4, 4, 2, 2), (5, 5, 2, 2), (6, 8, 2, 2)]

/-- a certificate `Q` for `z = 1` covers its rectangle -/
theorem rect_of {a b c d e : ℕ} (he : 1 ≤ e) (H : Shut8 fun x y z => (a ≤ x ∧ x ≤ b) ∧ (c ≤ y ∧ y ≤ d) ∧ (1 ≤ z ∧ z ≤ e)) : Shut8 (Rect (a, b, c, d)) :=
  shut_mono (fun x y z h => ⟨h.1, h.2.1, h.2.2.ge, h.2.2.trans_le he⟩) H

theorem one (h07 : Known) : ∀ r ∈ rects, Shut8 (Rect r) := by
  intro r hr
  simp only [rects, List.mem_cons, List.not_mem_nil, or_false] at hr
  rcases hr with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact rect_of (by norm_num) (P3.top h07)
  · exact rect_of (by norm_num) (Q60.top h07)
  · exact rect_of (by norm_num) (Q61.top h07)
  · exact rect_of (by norm_num) (Q71.top h07)
  · exact rect_of (by norm_num) (Q02.top h07)
  · exact rect_of (by norm_num) (Q22.top h07)
  · exact rect_of (by norm_num) (Q32.top h07)
  · exact rect_of (by norm_num) (Q42.top h07)
  · exact rect_of (by norm_num) (Q52.top h07)
  · exact rect_of (by norm_num) (Q62.top h07)

/-- not two vertices of degree 8 -/
theorem two (h07 : Known) : Shut8 fun _ _ z => 2 ≤ z := fun Y hY A le q => by
  have b h : nd A h ≤ 23 := (card_le_univ _).trans_eq (Fintype.card_fin 23)
  exact Mult.top h07 Y hY A le ⟨⟨Nat.zero_le _, b 4⟩, ⟨Nat.zero_le _, b 7⟩, q, b 8⟩

/-- **Only the searches for the classes `srch8` are left.** -/
theorem parts (h07 : Known) (search : ∀ p ∈ srch8, Shut8 fun x y z => z = 1 ∧ (x, y) = p) : Parts srch8 where
  nine := Nine.top h07
  two := two h07
  cert := cert_of h07 (by decide +kernel) (one h07)
  search := search
end T23.C8
#print axioms T23.C8.parts
