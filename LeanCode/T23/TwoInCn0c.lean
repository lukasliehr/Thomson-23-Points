module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n0_4 : inn.nOk 780 797 848 865 ⟨446, [1037], 649475170421952285766601562500000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n0_5 : inn.nOk 780 797 865 882 ⟨399, [1002], 1228904685298865966796875000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
