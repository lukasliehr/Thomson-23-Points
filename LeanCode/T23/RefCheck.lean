import T23.RefCheckW
import T23.RefCheckM
import T23.RefCheckD
import T23.RefCheckP
import T23.Mask

/-! Certificate C01 of the blueprint: the kernel checks for the reference configuration. -/

namespace T23.Ref
set_option maxRecDepth 100000

theorem isEdge_row : ∀ i j : Fin 23, isEdge i j = CaseGeometry.adjacent refRow i j := by decide +kernel
theorem refRow_symm : ∀ i j : Fin 23, CaseGeometry.adjacent refRow i j = CaseGeometry.adjacent refRow j i := by decide +kernel
theorem refRow_diag : ∀ i : Fin 23, CaseGeometry.adjacent refRow i i = false := by decide +kernel
theorem isEdge_card : (Finset.univ.filter fun p : Fin 23 × Fin 23 => p.1 < p.2 ∧ isEdge p.1 p.2 = true).card = 63 := by
  decide +kernel

end T23.Ref
