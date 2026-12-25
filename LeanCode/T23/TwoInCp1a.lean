module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p1_0 : inn.pOk 814 848 500 540 ⟨1383, [1481], 3141334848324839477539062500000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_1 : inn.pOk 814 848 540 580 ⟨1348, [1449], 3924404685691346435546875000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_2 : inn.pOk 814 848 580 620 ⟨1312, [1415], 3645147179682760009765625000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_3 : inn.pOk 814 848 620 660 ⟨1273, [1380], 2704326344135109863281250000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
