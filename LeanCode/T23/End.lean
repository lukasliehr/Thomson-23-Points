import T23.All
import T23.KnownAll
import T23.TwoS15
import T23.GenEightAll
import T23.HcAll
import T23.ClassD00
import T23.ClassD10
import T23.ClassD20
import T23.ClassD30
import T23.ClassD40
import T23.ClassD50
import T23.ClassD01
import T23.ClassD11
import T23.ClassD21
import T23.ClassD31
import T23.ClassD41
import T23.ClassD51
import T23.ClassD02
import T23.ClassD12
import T23.ClassD22
import T23.ClassD32
import T23.ClassD42
import T23.ClassD52
import T23.ClassD62
import T23.ClassD03
import T23.ClassD13
import T23.ClassD23
import T23.ClassD33
import T23.ClassD43
import T23.ClassD53
import T23.ClassD63
import T23.ClassD04
import T23.ClassD14
import T23.ClassD24
import T23.ClassD34
import T23.ClassD44
import T23.ClassD54
import T23.ClassD64
import T23.ClassD35
import T23.ClassD45
import T23.ClassD55
import T23.CovEnd

/-! # The main theorem from its parts

All parts are proved. -/
noncomputable section
namespace T23
open T23.Gen

/-- The rows of the hulls that no test for many hulls excludes: the hull of the reference configuration and the hulls of `Hc.FL`. -/
def FL : List ℕ := Ref.refRow :: Hc.FL

theorem s07 : S07 := Two.s07 Ref.exists_below
/-- The facts on the separation and on the faces that all other parts use. -/
theorem kn : Known := known (Two.s15 s07 (Two.s19 s07))

/-- Every hull of a searched class is a row of `FL`. -/
theorem search (kn : Known) : ∀ p ∈ srch7, Done FL fun x y => x = p.1 ∧ y = p.2 := by
  intro p hp
  simp only [srch7, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact (fun kn => (ClassD00.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD10.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD20.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD30.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD40.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD50.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD01.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD11.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD21.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD31.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD41.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD51.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD02.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD12.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD22.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD32.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD42.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD52.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD62.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD03.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD13.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD23.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD33.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD43.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD53.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD63.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD04.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD14.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD24.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD34.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD44.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD54.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD64.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD35.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD45.done kn).mono (by decide +kernel)) kn
  · exact (fun kn => (ClassD55.done kn).mono (by decide +kernel)) kn

/-- The rows other than the reference are impossible. -/
theorem near (kn : Known) : ∀ r ∈ FL, r ≠ Ref.refRow → NearRow r := by
  intro r hr ne
  rcases List.mem_cons.mp hr with rfl | hr
  · exact absurd rfl ne
  · exact NearRow.of_out (Hc.out kn r hr)

/-- **Thomson's problem for 23 points** -/
theorem thomson23 : Thm23 :=
  thomson23_of (kn) (FL := FL) ⟨⟨Gen.eight, search⟩, ⟨_, _, _, _, _, Cov.pieces⟩, near⟩

end T23
#print axioms T23.thomson23
