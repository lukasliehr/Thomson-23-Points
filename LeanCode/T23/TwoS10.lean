import T23.TwoCap
import T23.TwoC06

namespace T23.Two

theorem s10 : S10 := by
  intro Y hY hU
  have h := cap_of_check C06 hY hU
  norm_num [capData] at h ⊢
  exact h

end T23.Two
