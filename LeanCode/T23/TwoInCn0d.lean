module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n0_6 : inn.nOk 780 797 882 899 ⟨439, [963], 2004520167084891662597656250000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n0_7 : inn.nOk 780 797 899 916 ⟨476, [919], 2938690180344866943359375000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
