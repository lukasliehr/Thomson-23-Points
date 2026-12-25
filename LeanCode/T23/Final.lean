import T23.Main
import T23.RefMain
import T23.GenBase

/-! # The main theorem from the statements on the hulls

The reference configuration (`S06_proof`) is proved; the facts on minimizers (`Known`) enter as a hypothesis. -/
namespace T23

/-- `FL`: the hulls that are left; `hs`: every minimizer has one of them; `ho`: only the reference hull is possible; `hn`: then the
minimizer is near the reference configuration. -/
theorem main_of_hulls (kn : Known) {FL : List ℕ} (hs : SHull FL) (ho : SOut FL) (hn : SNear) : Thm23 := main S06_proof kn.s19 hs ho hn

/-- The same if the hull of every minimizer is the reference hull. -/
theorem main_of_ref (kn : Known) (hs : SHull [Ref.refRow]) (hn : SNear) : Thm23 := main_of_hulls kn hs SOut.one hn

end T23
#print axioms T23.main_of_hulls
#print axioms T23.main_of_ref
