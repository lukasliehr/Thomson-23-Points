import T23.FanCharged
import T23.FanLongMain

/-! S24c: two charged edges of the hull with the same opposite pair agree. -/
namespace T23

theorem S24c_of (h7 : S07) (h11 : S11) (h19 : S19) : S24c := S24c_of' (Long.no_data h7) h7 h11 h19

end T23
