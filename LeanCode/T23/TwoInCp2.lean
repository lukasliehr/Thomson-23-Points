module

public import T23.TwoInCp2a
public import T23.TwoInCp2b

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_p2 : innP2.ok inn.pOk 848 882 500 820 = true := by
  simp only [innP2, Tree.ok, inn_p2_0, inn_p2_1, inn_p2_2, inn_p2_3, inn_p2_4, inn_p2_5, inn_p2_6, inn_p2_7, Bool.and_self]
  try decide

end T23.Two
