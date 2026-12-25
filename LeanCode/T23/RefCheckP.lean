import T23.RefData

/-! Certificate C01 of the blueprint, kernel check: inner products of all pairs. (Without Mathlib; 10 s and 2 GB at most.) -/

namespace T23.Ref
set_option maxRecDepth 100000
theorem pair_ok : pairCheck = true := by decide +kernel
end T23.Ref
