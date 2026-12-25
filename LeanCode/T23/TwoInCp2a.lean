module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p2_0 : inn.pOk 848 882 500 540 ⟨1336, [1439], 4296609482992842407226562500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_1 : inn.pOk 848 882 540 580 ⟨1300, [1406], 4130714545578723754882812500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_2 : inn.pOk 848 882 580 620 ⟨1262, [1372], 3174322082920046997070312500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_3 : inn.pOk 848 882 620 660 ⟨1222, [1335], 1542929762616146545410156250000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
