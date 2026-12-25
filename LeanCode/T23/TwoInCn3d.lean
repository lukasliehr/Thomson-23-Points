module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n3_6 : inn.nOk 865 882 899 916 ⟨399, [757], 6689172368896616210937500000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n3_7 : inn.nOk 882 899 882 899 ⟨399, [762], 6375822312703114013671875000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
