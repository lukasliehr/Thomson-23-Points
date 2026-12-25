module

public import T23.TwoInCn2a
public import T23.TwoInCn2b
public import T23.TwoInCn2c
public import T23.TwoInCn2d
public import T23.TwoInCn2e
public import T23.TwoInCn2f

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_n2 : innN2.ok inn.nOk 814 848 780 916 = true := by
  simp only [innN2, Tree.ok, inn_n2_0, inn_n2_1, inn_n2_2, inn_n2_3, inn_n2_4, inn_n2_5, inn_n2_6, inn_n2_7, inn_n2_8, inn_n2_9, inn_n2_10, Bool.and_self]
  try decide

end T23.Two
