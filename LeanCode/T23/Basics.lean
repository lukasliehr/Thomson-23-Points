import T23.GenBase
import T23.TwoS10
import T23.TwoS11
import T23.TwoS16
import T23.TwoS19
import T23.FanEdge
import T23.FanS24c

/-! The facts about the hull and its neighbourhoods follow from the separation S07 and from S15 (every triangle of the hull graph is a facet).
S14, S23, S24a are in `T23/FanEdge.lean`, S24c in `T23/FanS24c.lean`. -/
namespace T23

theorem known_of (h7 : S07) (h15 : S15) : Known :=
  have h19 : S19 := Two.s19 h7
  have h11 : S11 := Two.s11 h7 Two.s10
  ⟨h7, h11, h15, Two.s16 h7, h19, S23_of h7 h19, S24a_of h7 h19 h15, S24c_of h7 h11 h19⟩

end T23
