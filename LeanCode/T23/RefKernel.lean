module

public import CAP.Interval.Kernel
public import CAP.Core.Force

/-! Kernel part for the reference configuration (`Init` only): jets of order two in the six parameters, evaluated in balls.
The jet formulas are generic in the arithmetic, so that the same definition is read over the real numbers in
`T23/RefJet.lean`. The lists of the 28 components were written by `work/ref/genjet.py`. -/

@[expose] public section
namespace T23.Ref
open CAP CAP.Interval

/-- An arithmetic. -/
structure Ops (α : Type) where
  nat : Nat → α
  add : α → α → α
  sub : α → α → α
  mul : α → α → α
  inv : α → α
  sqrt : α → α

/-- Value, first and second derivatives in the parameters `a, …, f`. -/
structure J (α : Type) where
  v : α
  a : α
  b : α
  c : α
  d : α
  e : α
  f : α
  aa : α
  ab : α
  ac : α
  ad : α
  ae : α
  af : α
  bb : α
  bc : α
  bd : α
  be : α
  bf : α
  cc : α
  cd : α
  ce : α
  cf : α
  dd : α
  de : α
  df : α
  ee : α
  ef : α
  ff : α

section
variable {α : Type} (O : Ops α)
/-- A constant. -/
def jcst (c : α) : J α :=
  ⟨c, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0,
    O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0⟩
def jnat (n : Nat) : J α := jcst O (O.nat n)
/-- A parameter: its value and the numbers `e₀, …, e₅` as first derivatives. -/
def jvar (x : α) (e0 e1 e2 e3 e4 e5 : Nat) : J α :=
  ⟨x, O.nat e0, O.nat e1, O.nat e2, O.nat e3, O.nat e4, O.nat e5, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0,
    O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0, O.nat 0,
    O.nat 0, O.nat 0⟩
def jmap (f : α → α → α) (u w : J α) : J α :=
  ⟨f u.v w.v, f u.a w.a, f u.b w.b, f u.c w.c, f u.d w.d, f u.e w.e, f u.f w.f, f u.aa w.aa, f u.ab w.ab, f u.ac w.ac,
    f u.ad w.ad, f u.ae w.ae, f u.af w.af, f u.bb w.bb, f u.bc w.bc, f u.bd w.bd, f u.be w.be, f u.bf w.bf, f u.cc w.cc,
    f u.cd w.cd, f u.ce w.ce, f u.cf w.cf, f u.dd w.dd, f u.de w.de, f u.df w.df, f u.ee w.ee, f u.ef w.ef, f u.ff w.ff⟩
def jadd (u w : J α) : J α := jmap O.add u w
def jsub (u w : J α) : J α := jmap O.sub u w

/-- The derivatives of a product. -/
def mul1 (u w ui wi : α) : α := O.add (O.mul ui w) (O.mul u wi)
def mul2 (u w ui uj wi wj uij wij : α) : α :=
  O.add (O.add (O.mul uij w) (O.add (O.mul ui wj) (O.mul uj wi))) (O.mul u wij)
def jmul (u w : J α) : J α :=
  ⟨O.mul u.v w.v, mul1 O u.v w.v u.a w.a, mul1 O u.v w.v u.b w.b, mul1 O u.v w.v u.c w.c, mul1 O u.v w.v u.d w.d,
    mul1 O u.v w.v u.e w.e, mul1 O u.v w.v u.f w.f, mul2 O u.v w.v u.a u.a w.a w.a u.aa w.aa,
    mul2 O u.v w.v u.a u.b w.a w.b u.ab w.ab, mul2 O u.v w.v u.a u.c w.a w.c u.ac w.ac,
    mul2 O u.v w.v u.a u.d w.a w.d u.ad w.ad, mul2 O u.v w.v u.a u.e w.a w.e u.ae w.ae,
    mul2 O u.v w.v u.a u.f w.a w.f u.af w.af, mul2 O u.v w.v u.b u.b w.b w.b u.bb w.bb,
    mul2 O u.v w.v u.b u.c w.b w.c u.bc w.bc, mul2 O u.v w.v u.b u.d w.b w.d u.bd w.bd,
    mul2 O u.v w.v u.b u.e w.b w.e u.be w.be, mul2 O u.v w.v u.b u.f w.b w.f u.bf w.bf,
    mul2 O u.v w.v u.c u.c w.c w.c u.cc w.cc, mul2 O u.v w.v u.c u.d w.c w.d u.cd w.cd,
    mul2 O u.v w.v u.c u.e w.c w.e u.ce w.ce, mul2 O u.v w.v u.c u.f w.c w.f u.cf w.cf,
    mul2 O u.v w.v u.d u.d w.d w.d u.dd w.dd, mul2 O u.v w.v u.d u.e w.d w.e u.de w.de,
    mul2 O u.v w.v u.d u.f w.d w.f u.df w.df, mul2 O u.v w.v u.e u.e w.e w.e u.ee w.ee,
    mul2 O u.v w.v u.e u.f w.e w.f u.ef w.ef, mul2 O u.v w.v u.f u.f w.f w.f u.ff w.ff⟩

/-- The derivatives of a reciprocal, with `w = 1 / u` and `s = w ^ 2`. -/
def inv1 (s ui : α) : α := O.sub (O.nat 0) (O.mul ui s)
def inv2 (w s ui uj uij : α) : α := O.sub (O.mul (O.nat 2) (O.mul (O.mul ui uj) (O.mul s w))) (O.mul uij s)
def jinvAux (u : J α) (w s : α) : J α :=
  ⟨w, inv1 O s u.a, inv1 O s u.b, inv1 O s u.c, inv1 O s u.d, inv1 O s u.e, inv1 O s u.f, inv2 O w s u.a u.a u.aa,
    inv2 O w s u.a u.b u.ab, inv2 O w s u.a u.c u.ac, inv2 O w s u.a u.d u.ad, inv2 O w s u.a u.e u.ae, inv2 O w s u.a u.f u.af,
    inv2 O w s u.b u.b u.bb, inv2 O w s u.b u.c u.bc, inv2 O w s u.b u.d u.bd, inv2 O w s u.b u.e u.be, inv2 O w s u.b u.f u.bf,
    inv2 O w s u.c u.c u.cc, inv2 O w s u.c u.d u.cd, inv2 O w s u.c u.e u.ce, inv2 O w s u.c u.f u.cf, inv2 O w s u.d u.d u.dd,
    inv2 O w s u.d u.e u.de, inv2 O w s u.d u.f u.df, inv2 O w s u.e u.e u.ee, inv2 O w s u.e u.f u.ef, inv2 O w s u.f u.f u.ff⟩
def jinv (u : J α) : J α := jinvAux O u (O.inv u.v) (O.mul (O.inv u.v) (O.inv u.v))

/-- The derivatives of the square root `s`, with `w = 1 / (2 s)` and `z = 2 w ^ 2`. -/
def sqrt2J (w z ui uj uij : α) : α := O.sub (O.mul uij w) (O.mul z (O.mul ui (O.mul uj w)))
def jsqrtAux (u : J α) (s w z : α) : J α :=
  ⟨s, O.mul u.a w, O.mul u.b w, O.mul u.c w, O.mul u.d w, O.mul u.e w, O.mul u.f w, sqrt2J O w z u.a u.a u.aa,
    sqrt2J O w z u.a u.b u.ab, sqrt2J O w z u.a u.c u.ac, sqrt2J O w z u.a u.d u.ad, sqrt2J O w z u.a u.e u.ae,
    sqrt2J O w z u.a u.f u.af, sqrt2J O w z u.b u.b u.bb, sqrt2J O w z u.b u.c u.bc, sqrt2J O w z u.b u.d u.bd,
    sqrt2J O w z u.b u.e u.be, sqrt2J O w z u.b u.f u.bf, sqrt2J O w z u.c u.c u.cc, sqrt2J O w z u.c u.d u.cd,
    sqrt2J O w z u.c u.e u.ce, sqrt2J O w z u.c u.f u.cf, sqrt2J O w z u.d u.d u.dd, sqrt2J O w z u.d u.e u.de,
    sqrt2J O w z u.d u.f u.df, sqrt2J O w z u.e u.e u.ee, sqrt2J O w z u.e u.f u.ef, sqrt2J O w z u.f u.f u.ff⟩
def jsqrt (u : J α) : J α :=
  jsqrtAux O u (O.sqrt u.v) (O.inv (O.mul (O.nat 2) (O.sqrt u.v)))
    (O.mul (O.nat 2) (O.mul (O.inv (O.mul (O.nat 2) (O.sqrt u.v))) (O.inv (O.mul (O.nat 2) (O.sqrt u.v)))))
end

/-! ## Orbit, turn and kind of the 23 points

The point `i` belongs to the orbit `ob i` of `(a, b, 1)`, `(c, d, 1)`, `(e, f, 1)`, `(1, -1, 0)` or `(1, 1, 1)`. With the first
point `v` of the orbit, `k = tn i` and indices modulo 3, its coordinate `m` is `v (m - k)` for `sn i = 0` and `-v (k - m)` for
`sn i = 1`. -/

def ob (i : Nat) : Nat := cond (Nat.blt i 18) (Nat.div i 6) (cond (Nat.blt i 21) 3 4)
def tn (i : Nat) : Nat := Nat.mod (Nat.div i 2) 3
def sn (i : Nat) : Nat := Nat.mod i 2
/-- The place in `v` of the coordinate `m` of the point with the turn `t` and the kind `s`. -/
def pl (m t s : Nat) : Nat := cond (Nat.beq s 1) (Nat.mod (Nat.sub (Nat.add t 3) m) 3) (Nat.mod (Nat.sub (Nat.add m 3) t) 3)
/-- The turn and the kind of a pair: the map that takes the first points of the orbits to a pair congruent to `i, j`. -/
def tn2 (i j : Nat) : Nat :=
  cond (Nat.beq (sn i) 1) (Nat.mod (Nat.sub (Nat.add (tn i) 3) (tn j)) 3) (Nat.mod (Nat.sub (Nat.add (tn j) 3) (tn i)) 3)
def sg2 (i j : Nat) : Nat := Nat.mod (Nat.add (sn i) (sn j)) 2

/-- The parameters. -/
structure Env (α : Type) where
  a : α
  b : α
  c : α
  d : α
  e : α
  f : α

section
variable {α : Type} (O : Ops α) (e : Env α)
/-- The coordinate `m` of the first point of the orbit `o`, before the scaling. -/
def jz (o m : Nat) : J α :=
  cond (Nat.beq o 0) (cond (Nat.beq m 0) (jvar O e.a 1 0 0 0 0 0) (cond (Nat.beq m 1) (jvar O e.b 0 1 0 0 0 0) (jnat O 1)))
    (cond (Nat.beq o 1) (cond (Nat.beq m 0) (jvar O e.c 0 0 1 0 0 0) (cond (Nat.beq m 1) (jvar O e.d 0 0 0 1 0 0) (jnat O 1)))
      (cond (Nat.beq o 2) (cond (Nat.beq m 0) (jvar O e.e 0 0 0 0 1 0) (cond (Nat.beq m 1) (jvar O e.f 0 0 0 0 0 1) (jnat O 1)))
        (cond (Nat.beq o 3) (cond (Nat.beq m 0) (jnat O 1) (cond (Nat.beq m 1) (jsub O (jnat O 0) (jnat O 1)) (jnat O 0))) (jnat O 1))))
/-- The reciprocal of the norm of this point. -/
def jrad (o : Nat) : J α :=
  jinv O (jsqrt O (jadd O (jadd O (jmul O (jz O e o 0) (jz O e o 0)) (jmul O (jz O e o 1) (jz O e o 1))) (jmul O (jz O e o 2) (jz O e o 2))))
/-- `x` for the kind 0, `-x` for the kind 1. -/
def jsg (s : Nat) (x : J α) : J α := cond (Nat.beq s 1) (jsub O (jnat O 0) x) x
/-- The inner product of two points of the orbits `o`, `q`, with the turn `t` and the kind `s`. -/
def jdot (o q t s : Nat) : J α :=
  jmul O (jmul O (jrad O e o) (jrad O e q))
    (jsg O s (jadd O (jadd O (jmul O (jz O e o 0) (jz O e q (pl 0 t s))) (jmul O (jz O e o 1) (jz O e q (pl 1 t s))))
      (jmul O (jz O e o 2) (jz O e q (pl 2 t s)))))
/-- The reciprocal of the chord. -/
def jterm (o q t s : Nat) : J α :=
  jinv O (jsqrt O (jsub O (jnat O 2) (jmul O (jnat O 2) (jdot O e o q t s))))
/-- A sum. -/
noncomputable def jsum (t : Nat → J α) : Nat → J α :=
  Nat.rec (motive := fun _ => J α) (jnat O 0) (fun k ih => jadd O ih (t k))
/-- The energy. -/
noncomputable def jenergy : J α :=
  jsum O (fun i => jsum O (fun j => cond (Nat.blt i j) (jterm O e (ob i) (ob j) (tn2 i j) (sg2 i j)) (jnat O 0)) 23) 23
end

/-! ## Balls -/

abbrev Ball := Nat × Nat × Bool

/-- Newton iteration for the witness of a square root. Its quality is tested by `sqrtB`. -/
noncomputable def root (n t : Nat) : Nat → Nat :=
  Nat.rec (motive := fun _ => Nat) t (fun _ ih => frcN ih (fun s => Nat.div (Nat.add s (Nat.div n s)) 2))

/-- Precision `p`, bias `2 ^ (p + 20)`. -/
noncomputable def ballO (p B : Nat) : Ops Ball where
  nat n := (Nat.add B (Nat.shiftLeft n p), 0, true)
  add := fadd B
  sub := fsub B
  mul := fmul p B
  inv := finv p B
  sqrt x := fsqrt p B x (root (Nat.shiftLeft (Nat.sub x.1 B) p) (Nat.shiftLeft 1 (Nat.add p 1)) 14)

/-- `F x`, with `x` as numerals. -/
noncomputable def frcB {β : Type} (x : Ball) (F : Ball → β) : β :=
  frcN x.1 (fun b => frcN x.2.1 (fun r => Bool.rec (motive := fun _ => β) (F (b, r, false)) (F (b, r, true)) x.2.2))
/-- The jet with numerals. -/
noncomputable def jforce (u : J Ball) : J Ball :=
  frcB u.v fun v => frcB u.a fun a => frcB u.b fun b => frcB u.c fun c => frcB u.d fun d => frcB u.e fun e =>
    frcB u.f fun f => frcB u.aa fun aa => frcB u.ab fun ab => frcB u.ac fun ac => frcB u.ad fun ad => frcB u.ae fun ae =>
    frcB u.af fun af => frcB u.bb fun bb => frcB u.bc fun bc => frcB u.bd fun bd => frcB u.be fun be => frcB u.bf fun bf =>
    frcB u.cc fun cc => frcB u.cd fun cd => frcB u.ce fun ce => frcB u.cf fun cf => frcB u.dd fun dd => frcB u.de fun de =>
    frcB u.df fun df => frcB u.ee fun ee => frcB u.ef fun ef => frcB u.ff fun ff =>
  ⟨v, a, b, c, d, e, f, aa, ab, ac, ad, ae, af, bb, bc, bd, be, bf, cc, cd, ce, cf, dd, de, df, ee, ef, ff⟩

section
variable (O : Ops Ball) (e : Env Ball)
/-- The factors with numerals. -/
noncomputable def bz (o m : Nat) : J Ball := jforce (jz O e o m)
noncomputable def brad (o : Nat) : J Ball :=
  jforce (jinv O (jforce (jsqrt O (jforce (jadd O (jforce (jadd O (jforce (jmul O (bz O e o 0) (bz O e o 0)))
    (jforce (jmul O (bz O e o 1) (bz O e o 1))))) (jforce (jmul O (bz O e o 2) (bz O e o 2))))))))
noncomputable def bdot (o q t s : Nat) : J Ball :=
  jforce (jmul O (jforce (jmul O (brad O e o) (brad O e q)))
    (jforce (jsg O s (jforce (jadd O (jforce (jadd O (jforce (jmul O (bz O e o 0) (bz O e q (pl 0 t s))))
      (jforce (jmul O (bz O e o 1) (bz O e q (pl 1 t s)))))) (jforce (jmul O (bz O e o 2) (bz O e q (pl 2 t s)))))))))
noncomputable def bterm (o q t s : Nat) : J Ball :=
  jforce (jinv O (jforce (jsqrt O (jforce (jsub O (jnat O 2) (jforce (jmul O (jnat O 2) (bdot O e o q t s))))))))
noncomputable def bsum (t : Nat → J Ball) : Nat → J Ball :=
  Nat.rec (motive := fun _ => J Ball) (jnat O 0) (fun k ih => jforce (jadd O ih (t k)))
noncomputable def benergy : J Ball :=
  bsum O (fun i => bsum O (fun j => cond (Nat.blt i j)
    (frcN (ob i) fun o => frcN (ob j) fun q => frcN (tn2 i j) fun t => frcN (sg2 i j) fun s => bterm O e o q t s) (jnat O 0)) 23) 23
end

/-- `x < n / d`. -/
def ltQ (p B : Nat) (x : Ball) (n d : Nat) : Bool :=
  x.2.2 && Nat.blt (Nat.mul d (Nat.add x.1 x.2.1)) (Nat.add (Nat.mul d B) (Nat.shiftLeft n p))
/-- `n / d < x`. -/
def gtQ (p B : Nat) (x : Ball) (n d : Nat) : Bool :=
  x.2.2 && Nat.blt (Nat.add (Nat.add (Nat.mul d B) (Nat.shiftLeft n p)) (Nat.mul d x.2.1)) (Nat.mul d x.1)
/-- `-x`. -/
def negB (B : Nat) (x : Ball) : Ball := fsub B (Nat.add B 0, 0, true) x
/-- `|x| < n / d`. -/
def absQ (p B : Nat) (x : Ball) (n d : Nat) : Bool :=
  ltQ p B x n d && ltQ p B (negB B x) n d

/-- `l / 100 - 1000 < x < h / 100 - 1000`. -/
def ivQ (p B : Nat) (x : Ball) (l h : Nat) : Bool :=
  (fun y : Ball => gtQ p B y l 100 && ltQ p B y h 100) (fadd B (Nat.add B (Nat.shiftLeft 1000 p), 0, true) x)

/-- A test for all pairs `i < j < n`. -/
noncomputable def pairsAll (n : Nat) (f : Nat → Nat → Bool) : Bool :=
  Nat.rec (motive := fun _ => Bool) true
    (fun j ih => ih && Nat.rec (motive := fun _ => Bool) true (fun i jh => jh && f i j) j) n

end T23.Ref
