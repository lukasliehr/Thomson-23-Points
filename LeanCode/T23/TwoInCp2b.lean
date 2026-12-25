module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p2_4 : inn.pOk 848 882 660 700 ⟨1179, [1295], 0, 56641121891504318237304687500000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_5 : inn.pOk 848 882 700 740 ⟨1133, [1253], 0, 266973734084127624511718750000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_6 : inn.pOk 848 882 740 780 ⟨1082, [1208], 0, 414675309041335021972656250000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p2_7 : inn.pOk 848 882 780 820 ⟨1027, [1158], 0, 475090691463023437500000000000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

end T23.Two
