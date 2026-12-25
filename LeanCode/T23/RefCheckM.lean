import T23.RefData

/-! Certificate C01 of the blueprint, kernel check: the gradient at the stored centre. (Without Mathlib; 10 s and 2 GB at most.) -/

namespace T23.Ref
set_option maxRecDepth 100000
theorem mid_ok : midCheck = true := by decide +kernel
end T23.Ref
