module

public import T23.TwoInCn0a
public import T23.TwoInCn0b
public import T23.TwoInCn0c
public import T23.TwoInCn0d

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_n0 : innN0.ok inn.nOk 780 797 780 916 = true := by
  simp only [innN0, Tree.ok, inn_n0_0, inn_n0_1, inn_n0_2, inn_n0_3, inn_n0_4, inn_n0_5, inn_n0_6, inn_n0_7, Bool.and_self]
  try decide

end T23.Two
