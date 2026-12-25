module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n0_0 : inn.nOk 780 797 780 797 ⟨782, [1152], 26519837326089286804199218750000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n0_1 : inn.nOk 780 797 797 814 ⟨732, [1126], 0, 0, []⟩ = true := by decide +kernel

end T23.Two
