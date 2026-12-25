module

public import T23.TwoInCp3a
public import T23.TwoInCp3b

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_p3 : innP3.ok inn.pOk 882 916 500 820 = true := by
  simp only [innP3, Tree.ok, inn_p3_0, inn_p3_1, inn_p3_2, inn_p3_3, inn_p3_4, inn_p3_5, inn_p3_6, inn_p3_7, Bool.and_self]
  try decide

end T23.Two
