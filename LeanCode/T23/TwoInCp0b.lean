module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p0_4 : inn.pOk 780 814 660 700 ⟨1277, [1383], 2182120026801889953613281250000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_5 : inn.pOk 780 814 700 740 ⟨1233, [1343], 543508722434642333984375000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_6 : inn.pOk 780 814 740 780 ⟨1185, [1300], 0, 139228121717894531250000000000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_7 : inn.pOk 780 814 780 820 ⟨1132, [1252], 0, 291899514120378601074218750000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

end T23.Two
