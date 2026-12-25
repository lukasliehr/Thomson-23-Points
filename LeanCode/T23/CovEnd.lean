import T23.OnePiece
import T23.CovX23

/-! # The reference hull: everything that `T23.Cov.Pieces` asks for. -/
namespace T23.Cov
open CaseGeometry T23.One T23.Ref
theorem refRow23 : RefRow R23 t23 := ⟨⟨by decide +kernel, by decide +kernel⟩, by decide +kernel, by decide +kernel⟩
theorem pieces : Pieces R23 t23 P23 A23 S23 where
  row := refRow23
  aut := List.all_eq_true.mp A23_ok
  pcs := List.all_eq_true.mp P23_ok
  cover := S23_ok
  starts := S23_full
  fine := fun h07 => X23 (pieceAll One.piece_sound h07)
end T23.Cov
#print axioms T23.Cov.pieces
