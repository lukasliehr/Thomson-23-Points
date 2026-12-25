module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n2_0 : inn.nOk 814 831 814 831 ⟨563, [1043], 177218108648541641235351562500000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n2_1 : inn.nOk 814 831 831 848 ⟨484, [1013], 445210752180005645751953125000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
