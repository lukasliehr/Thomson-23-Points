import T23.RefData

/-! Certificate C01 of the blueprint, kernel check: digits of the parameters and of the energy. (Without Mathlib; 10 s and 2 GB at most.) -/

namespace T23.Ref
set_option maxRecDepth 100000
theorem digit_ok : digitCheck = true := by decide +kernel
end T23.Ref
