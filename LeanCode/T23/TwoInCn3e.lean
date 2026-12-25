module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n3_8 : inn.nOk 882 899 899 916 ⟨399, [716], 7629806077577424316406250000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n3_9 : inn.nOk 899 916 899 916 ⟨399, [669], 8280672568420583496093750000000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
