module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n1_0 : inn.nOk 797 814 797 814 ⟨682, [1100], 0, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n1_1 : inn.nOk 797 814 814 831 ⟨623, [1072], 68263454381270656585693359375000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
