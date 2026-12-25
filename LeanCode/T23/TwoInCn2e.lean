module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n2_8 : inn.nOk 831 848 865 882 ⟨399, [914], 1900309858468120727539062500000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n2_9 : inn.nOk 831 848 882 899 ⟨399, [874], 2716152604533593444824218750000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
