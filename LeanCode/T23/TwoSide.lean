module

public import T23.TwoPlane

/-! Checker for the inequality of one pair of marks at one node. With `x = 1 - v² / 2` it is a polynomial inequality
in the distance factor `v`. -/

@[expose] public section
namespace T23.Two

/-- `∏_{j<k} (l-j)(l+j+1)`. -/
def iwp (l : Int) : Nat → Int
  | 0 => 1
  | k + 1 => iwp l k * ((l - Int.ofNat k) * (l + Int.ofNat k + 1))

/-- `2 / wt l k`. -/
def iw (l : Int) (k : Nat) : Int := if k = 0 then 2 else iwp l k

/-- The coefficient of the order `k`, from the degree `l` on. -/
def rowC (k : Nat) : Nat → List Int → List Int → Int
  | l, g :: gs, w :: ws => w * (g * g) * iw (Int.ofNat l) k + rowC k (l + 1) gs ws
  | _, _, _ => 0

/-- The cost as a polynomial in `v²`; `a`, `b` are `2 T_k`, `2 T_(k+1)`; `t` are multipliers in units `2^-40`. -/
def costP (W : List Int) : Nat → List (List Int) → List Nat → Poly → Poly → Poly
  | _, [], _, _, _ => []
  | k, g :: G, t, a, b => add (smul (rowC k 0 g W + 2 ^ 122 * Int.ofNat (headL t)) (add [1] a))
      (costP W (k + 1) G (tailL t) b (sub (mul [2, -1] b) a))

/-- `v S(v²)`. -/
def odd : Poly → Poly
  | [] => []
  | a :: p => 0 :: a :: odd p

/-- Upper bounds of `2^40 / p_l`; the coefficients of the degrees 8, 9 and 15 vanish. -/
def wS : List Int := [0, 1663641578373, 2380059963558, 3692866112945, 6360999264478, 12689563649961, 31981881016679, 129096549036555, 0, 0, 550227260244636, 383006923305130, 487888373542017, 1015266242741766, 4232873811047059, 0]

/-- The inequality with the bound `E / 2^20`; `P0 = p_0`, `P1 = ∑ p_l` in units `1 / S`. -/
def sideP (S P0 P1 : Int) (D : Node) (t : List Nat) (E : Int) : Poly :=
  add [3 * S * 1000000 * 2 ^ 102 * (2 ^ 60 * D.N + D.lam * D.h),
      D.σ * (2 ^ 162 * (10000000 * (20 * P0 - P1) - 203930191 * S) + 2 ^ 102 * 60 * 1000000 * S * D.m
        - 2 ^ 142 * 3 * S * 1000000 * E)]
    (odd (smul (-(3 * S * 1000000 * D.σ)) (costP wS 0 D.G t [2] [2, -1])))

/-- The degrees 8, 9 and 15 do not occur. -/
def colsOK (D : Node) : Bool :=
  Nat.blt D.L 15 && Nat.ble D.G.length 16 && D.G.all fun g => Nat.ble g.length (D.L + 1) && (decide (g.getD 8 0 = 0) && decide (g.getD 9 0 = 0))

/-- The test for `a / d ≤ v ≤ 2`. -/
def sideOK (S P0 P1 : Int) (D : Node) (t : List Nat) (E d a : Int) (l : List Int) : Bool :=
  colsOK D && (Nat.ble t.length D.G.length && (decide (0 < D.σ) && (decide (0 < D.N) && (decide (0 < d) && (decide (2 * d ≤ last a l) &&
    posCuts (sideP S P0 P1 D t E) d a l)))))

end T23.Two
