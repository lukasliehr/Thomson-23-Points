module

public import T23.TwoC11

/-! Certificate for S11 (four marks). -/

public section
namespace T23.Two

theorem four_cross1 : ((four.cases.drop 2).all (crossOk four)) = true := by decide +kernel

end T23.Two
