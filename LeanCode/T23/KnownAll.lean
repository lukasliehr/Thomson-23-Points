import T23.RefPairs
import T23.TwoS07
import T23.Basics

/-! All facts of `Known`. The only hypothesis left is S15. -/
namespace T23

theorem known (h15 : S15) : Known := known_of (Two.s07 Ref.exists_below) h15

end T23
