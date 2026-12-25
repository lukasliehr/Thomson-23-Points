import T23.RefData

/-! Certificate C01 of the blueprint, kernel check: derivatives of the energy on the box of `Critical`. (Without Mathlib; 10 s and 2 GB at most.) -/

namespace T23.Ref
set_option maxRecDepth 100000
theorem wide_ok : wideCheck = true := by decide +kernel
end T23.Ref
