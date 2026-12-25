module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n3_0 : inn.nOk 848 865 848 865 ⟨399, [917], 1754557263114286499023437500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n3_1 : inn.nOk 848 865 865 882 ⟨399, [880], 2432925821903040771484375000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
