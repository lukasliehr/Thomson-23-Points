module

public import T23.TwoInD

/-! Certificate for S15. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_g : innG.ok inn.gOk 500 820 0 1 = true := by decide +kernel

end T23.Two
