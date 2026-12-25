module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p3_0 : inn.pOk 882 916 500 540 ⟨1280, [1391], 4747861423884190673828125000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_1 : inn.pOk 882 916 540 580 ⟨1243, [1357], 3569292546939032592773437500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_2 : inn.pOk 882 916 580 620 ⟨1204, [1321], 1654836995091989746093750000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_3 : inn.pOk 882 916 620 660 ⟨1162, [1283], 0, 74924464202345397949218750000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

end T23.Two
