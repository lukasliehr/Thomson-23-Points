module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n2_2 : inn.nOk 814 831 848 865 ⟨399, [981], 890314309004215393066406250000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n2_3 : inn.nOk 814 831 865 882 ⟨399, [945], 1521106465444658813476562500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
