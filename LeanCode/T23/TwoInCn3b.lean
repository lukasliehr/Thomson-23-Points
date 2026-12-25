module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n3_2 : inn.nOk 848 865 882 899 ⟨399, [840], 3540901845456824951171875000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n3_3 : inn.nOk 848 865 899 916 ⟨399, [795], 5291726812900191040039062500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
