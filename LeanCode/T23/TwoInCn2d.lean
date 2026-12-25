module

public import T23.TwoInD

/-! Certificate for S15: cells. -/

public section
namespace T23.Two

set_option Elab.async false in
theorem inn_n2_6 : inn.nOk 831 848 831 848 ⟨405, [983], 751130350344593811035156250000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

set_option Elab.async false in
theorem inn_n2_7 : inn.nOk 831 848 848 865 ⟨399, [950], 1235027967580943756103515625000000000000000000000000000000000000000000000000000, 0, []⟩ = true := by decide +kernel

end T23.Two
