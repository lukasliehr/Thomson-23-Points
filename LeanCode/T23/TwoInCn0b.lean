module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n0_2 : inn.nOk 780 797 814 831 ⟨673, [1098], 50665594252794885635375976562500000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n0_3 : inn.nOk 780 797 831 848 ⟨597, [1069], 262557166519732551574707031250000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
