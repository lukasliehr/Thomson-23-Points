import T23.HullCertPLib
import T23.HullCertUse9

/-! # The library of face types, checked in ranges: one theorem for about 1,000 oriented types (a single theorem for 65,000 types needed 97 GB) -/
noncomputable section
namespace T23.HC1

/-- a range of `orders` -/
theorem lib_part {C : Dat} {B nB P O n a : ℕ} (hb : ∀ i < nB, Base C (typ B i)) (h : orders B nB P O n a = true) :
    ∀ i, a ≤ i → i < a + n → (∀ l < 7, vb (typ P i) l < 2 ^ 26) ∧ Good C (bt (typ P i) 16 12) (bt (typ P i) 56 12) (bt (typ P i) 96 12) (v7 (vb (typ P i))) := by
  intro j h0 hj
  unfold orders at h
  obtain ⟨s, b, h1, h2⟩ := ord_abs typ order B nB P O n a h j h0 hj
  exact order_good h2 (hb b h1)

end T23.HC1
#print axioms T23.HC1.lib_part
