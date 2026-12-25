module

public import T23.TwoInCn1a
public import T23.TwoInCn1b
public import T23.TwoInCn1c
public import T23.TwoInCn1d

/-! Certificate for S15. -/

public section
namespace T23.Two

theorem inn_n1 : innN1.ok inn.nOk 797 814 780 916 = true := by
  simp only [innN1, Tree.ok, inn_n1_0, inn_n1_1, inn_n1_2, inn_n1_3, inn_n1_4, inn_n1_5, inn_n1_6, Bool.and_self]
  try decide

end T23.Two
