module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n2_4 : inn.nOk 814 831 882 899 ⟨399, [906], 2337103692628554382324218750000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n2_5 : inn.nOk 814 831 899 916 ⟨399, [861], 3547879421824136962890625000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
