module

public import T23.TwoC11

/-! Certificate for S11 (four marks). -/

public section
namespace T23.Two

theorem four_side20 : ((four.cases.take 2).all (side2Ok four)) = true := by decide +kernel

end T23.Two
