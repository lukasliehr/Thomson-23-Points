module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p0_0 : inn.pOk 780 814 500 540 ⟨1424, [1518], 1956322814466547241210937500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_1 : inn.pOk 780 814 540 580 ⟨1391, [1487], 3135002051064936523437500000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_2 : inn.pOk 780 814 580 620 ⟨1355, [1455], 3739954639875461425781250000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p0_3 : inn.pOk 780 814 620 660 ⟨1318, [1420], 3247700415979192504882812500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
