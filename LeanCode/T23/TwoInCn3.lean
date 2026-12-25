module

public import T23.TwoInCn3a
public import T23.TwoInCn3b
public import T23.TwoInCn3c
public import T23.TwoInCn3d
public import T23.TwoInCn3e

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_n3 : innN3.ok inn.nOk 848 916 780 916 = true := by
  simp only [innN3, Tree.ok, inn_n3_0, inn_n3_1, inn_n3_2, inn_n3_3, inn_n3_4, inn_n3_5, inn_n3_6, inn_n3_7, inn_n3_8, inn_n3_9, Bool.and_self]
  try decide

end T23.Two
