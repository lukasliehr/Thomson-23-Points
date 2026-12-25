module

public import T23.TwoInCp1a
public import T23.TwoInCp1b

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_p1 : innP1.ok inn.pOk 814 848 500 820 = true := by
  simp only [innP1, Tree.ok, inn_p1_0, inn_p1_1, inn_p1_2, inn_p1_3, inn_p1_4, inn_p1_5, inn_p1_6, inn_p1_7, Bool.and_self]
  try decide

end T23.Two
