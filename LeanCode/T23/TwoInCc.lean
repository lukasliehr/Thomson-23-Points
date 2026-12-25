module

public import T23.TwoInD

/-! Certificate for S15. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_pair : inn.cOk = true := by decide +kernel
set_option Elab.async false in
theorem inn_lOk : inn.lOk = true := by decide +kernel

end T23.Two
