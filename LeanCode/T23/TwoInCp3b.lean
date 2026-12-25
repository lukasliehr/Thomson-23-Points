module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_p3_4 : inn.pOk 882 916 660 700 ⟨1118, [1243], 0, 311515789158426086425781250000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_5 : inn.pOk 882 916 700 740 ⟨1070, [1200], 0, 481250873888768554687500000000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_6 : inn.pOk 882 916 740 780 ⟨1018, [1153], 0, 520240342503907104492187500000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_p3_7 : inn.pOk 882 916 780 820 ⟨961, [1102], 0, 468784797174553466796875000000000000000000000000000000000000000000, []⟩ = true := by decide +kernel

end T23.Two
