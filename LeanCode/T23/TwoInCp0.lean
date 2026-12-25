module

public import T23.TwoInCp0a
public import T23.TwoInCp0b

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_p0 : innP0.ok inn.pOk 780 814 500 820 = true := by
  simp only [innP0, Tree.ok, inn_p0_0, inn_p0_1, inn_p0_2, inn_p0_3, inn_p0_4, inn_p0_5, inn_p0_6, inn_p0_7, Bool.and_self]
  try decide

end T23.Two
