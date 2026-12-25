module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n1_4 : inn.nOk 797 814 865 882 ⟨399, [974], 1306981523214836273193359375000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n1_5 : inn.nOk 797 814 882 899 ⟨399, [935], 2095486392489932250976562500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
