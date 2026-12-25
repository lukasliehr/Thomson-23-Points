module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n1_2 : inn.nOk 797 814 831 848 ⟨545, [1042], 304236582104508819580078125000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n1_3 : inn.nOk 797 814 848 865 ⟨399, [1009], 711914202657319183349609375000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
