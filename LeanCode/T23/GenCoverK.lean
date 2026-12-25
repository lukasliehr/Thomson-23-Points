module
public import T23.GenRootK

/-! # The test `cover` for one first letter, so that several modules can do it (65,536 words of 8 letters) -/

@[expose] public noncomputable section
namespace T23.Gen

/-- the test of `cover` for the words with `n + 1` letters whose first letter is `d` -/
def cover1 (t0 : Tr) (B : Nat) (N : List Nat) (R : List (List Nat)) (n d : Nat) : Bool :=
  marks (Nat.succ n) (Nat.pow 4 n) R 0 fun M => allw (fun l a b => or (Nat.beq (Nat.land (Nat.shiftRight M a) 1) 1) (or (Nat.blt B (entry t0 (Nat.succ n) b)) (excess N l)))
    n [d] (Nat.sub d 4) (Nat.sub d 3)

end T23.Gen
