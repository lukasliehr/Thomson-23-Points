module

public import T23.FanLongFa
public import T23.FanLongFb
public import T23.FanLongCa
public import T23.FanLongCb
public import T23.FanLongCc
public import T23.FanLongCd
public import T23.FanLongCe
public import T23.FanLongCf

/-! All cells of the certificate for S24c. -/

@[expose] public section
namespace T23.Long

def sl0 : Sl := ⟨983, 51685, 51981, [ce0, ce1, ce2, ce3, ce4, ce5, ce6, ce7, ce8, ce9, ce10, ce11, ce12, ce13]⟩

theorem sl0_ok : slOk da 980 sl0 = true := by
  simp only [slOk, sl0, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce0_ok, ce1_ok, ce2_ok, ce3_ok, ce4_ok, ce5_ok, ce6_ok, ce7_ok, ce8_ok, ce9_ok, ce10_ok, ce11_ok, ce12_ok, ce13_ok, by decide⟩

def sl1 : Sl := ⟨993, 50697, 51686, [ce14, ce15, ce16, ce17, ce18, ce19, ce20, ce21, ce22, ce23]⟩

theorem sl1_ok : slOk da 983 sl1 = true := by
  simp only [slOk, sl1, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce14_ok, ce15_ok, ce16_ok, ce17_ok, ce18_ok, ce19_ok, ce20_ok, ce21_ok, ce22_ok, ce23_ok, by decide⟩

def sl2 : Sl := ⟨1009, 49095, 50698, [ce24, ce25, ce26, ce27, ce28, ce29, ce30, ce31]⟩

theorem sl2_ok : slOk da 993 sl2 = true := by
  simp only [slOk, sl2, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce24_ok, ce25_ok, ce26_ok, ce27_ok, ce28_ok, ce29_ok, ce30_ok, ce31_ok, by decide⟩

def sl3 : Sl := ⟨1032, 46748, 49096, [ce32, ce33, ce34, ce35, ce36, ce37]⟩

theorem sl3_ok : slOk da 1009 sl3 = true := by
  simp only [slOk, sl3, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce32_ok, ce33_ok, ce34_ok, ce35_ok, ce36_ok, ce37_ok, by decide⟩

def sl4 : Sl := ⟨1061, 43713, 46749, [ce38, ce39, ce40, ce41]⟩

theorem sl4_ok : slOk da 1032 sl4 = true := by
  simp only [slOk, sl4, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce38_ok, ce39_ok, ce40_ok, ce41_ok, by decide⟩

def sl5 : Sl := ⟨1097, 39829, 43714, [ce42, ce43, ce44]⟩

theorem sl5_ok : slOk da 1061 sl5 = true := by
  simp only [slOk, sl5, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce42_ok, ce43_ok, ce44_ok, by decide⟩

def sl6 : Sl := ⟨1139, 35133, 39830, [ce45, ce46]⟩

theorem sl6_ok : slOk da 1097 sl6 = true := by
  simp only [slOk, sl6, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce45_ok, ce46_ok, by decide⟩

def sl7 : Sl := ⟨1188, 29432, 35134, [ce47]⟩

theorem sl7_ok : slOk da 1139 sl7 = true := by
  simp only [slOk, sl7, cesOk, Ce.bx, Bool.and_eq_true]
  exact ⟨by decide, ce47_ok, by decide⟩

theorem all_ok : slsOk da 980 [sl0, sl1, sl2, sl3, sl4, sl5, sl6, sl7] = true := by
  simp only [slsOk, Bool.and_eq_true]
  exact ⟨sl0_ok, sl1_ok, sl2_ok, sl3_ok, sl4_ok, sl5_ok, sl6_ok, sl7_ok, by decide⟩

end T23.Long
