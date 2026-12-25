module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p1_4 : inn.pOk 814 848 660 700 ⟨1231, [1342], 1131681120055502166748046875000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_5 : inn.pOk 814 848 700 740 ⟨1186, [1301], 0, 81970355189705261230468750000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_6 : inn.pOk 814 848 740 780 ⟨1137, [1256], 0, 272856133404356597900390625000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p1_7 : inn.pOk 814 848 780 820 ⟨1083, [1208], 0, 400301814385923461914062500000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

end T23.Two
