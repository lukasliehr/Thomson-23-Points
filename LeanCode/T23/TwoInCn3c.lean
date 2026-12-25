module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n3_4 : inn.nOk 865 882 865 882 ⟨399, [844], 3298074427141123657226562500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n3_5 : inn.nOk 865 882 882 899 ⟨399, [803], 4755570059088040161132812500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
