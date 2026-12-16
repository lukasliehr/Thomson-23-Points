"""Rigorous local comparison for Coulomb energy. See LOCAL.md for the argument.
Run from the study root using python-flint 0.8. The only input read in check
mode is an integer matrix for each n, stored as reference.txt. Each row is
normalized exactly in the mathematical argument. No LAPACK or optimizer is used.
"""
from pathlib import Path
from flint import arb as A, arb_mat as M, ctx
from itertools import combinations
import argparse
ctx.prec=420
if not __debug__: raise RuntimeError('Assertions must be enabled')

def eye(n):
    m=M(n,n)
    for i in range(n): m[i,i]=1
    return m

def pd(B):
    # LDL^T on the symmetric matrix enclosed by the lower triangle.
    n=B.nrows()
    assert n==B.ncols()
    v=B.tolist()
    for i in range(n):
        diag=v[i][i]
        assert diag>0,('not verified PD',n,i,diag)
        for j in range(i+1,n):
            c=v[j][i]/diag
            for k in range(i+1,j+1): v[j][k]-=c*v[k][i]

def normed(Z):
    rows=[]
    for z in Z:
        r=sum(v*v for v in z).sqrt()
        assert r>0
        rows.append([v/r for v in z])
    return rows

def derivatives(x,cubic):
    n=len(x); m=3*n; I=eye(m)
    U=M(n,m); R=M(3,m); H=M(m,m); g=M(m,1); E=A(0)
    if cubic: C=[M(m,m) for _ in range(m)]
    for i,row in enumerate(x):
        for j in range(3):
            U[i,3*i+j]=row[j]
            R[(j+1)%3,3*i+j]=row[(j+2)%3]
            R[(j+2)%3,3*i+j]=-row[(j+1)%3]
    J=I-U.transpose()*U
    maxb=A(0)
    for i,j in combinations(range(n),2):
        s=sum(x[i][k]*x[j][k] for k in range(3))
        r2=2-2*s
        assert r2>A('0.38')
        v=1/r2.sqrt(); E+=v
        a=v/r2; b=a/r2; f=b/r2
        maxb=max(maxb,b.upper())
        w=list(range(3*i,3*i+3))+list(range(3*j,3*j+3))
        L=x[j]+x[i]
        for k,l in enumerate(w):
            g[l,0]+=a*(L[k]-s*x[l//3][l%3])
            H[l,l]-=a*s/2
            H[l,w[(k+3)%6]]+=a/2
            for p,q in enumerate(w): H[l,q]+=3*b*L[k]*L[p]/2
            if cubic:
                for p,q in enumerate(w):
                    C[l][q,w[(p+3)%6]]+=3*b*L[k]/2
                    for t,z in enumerate(w):
                        C[l][q,z]+=5*f*L[k]*L[p]*L[t]/2
    rot=R.transpose()*R; rad=U.transpose()*U
    tangent=J*H*J
    if not cubic: return E,g,tangent+rot+rad
    # T(d) -= sum_i ||d_i||^2 (U H J d)_i
    cross=U*H*J
    for i in range(m):
        for j in range(m): C[i][j,j]-=cross[j//3,i]
    # The last two indices were already symmetric.
    tensors=[M(m,m,[(C[i][j,k]+C[j][i,k]+C[k][i,j])/3
                   for j in range(m) for k in range(m)]) for i in range(m)]
    return tangent,rot,rad,U*H*U.transpose(),tensors,maxb

def refine(folder,n):
    x=normed([[A(v) for v in line.split()] for line in (folder/'points.txt').read_text().splitlines()])
    assert len(x)==n
    for _ in range(4):
        _,g,B=derivatives(x,False)
        h=B.solve(g)*A('-0.5')
        x=normed([[(x[i][j]+h[3*i+j,0]).mid() for j in range(3)] for i in range(n)])
    scale=10**112
    (folder/'reference.txt').write_text(''.join(' '.join(str((v*scale).mid().floor().unique_fmpz()) for v in row)+'\n' for row in x))

# k, mu, sigma, lower bound on U H U^T, radius in aligned coordinates.
PARAM={
 15:(2,'.010','22',-1,'.044'), 16:(12,'.019','20',-1,'.049'),
 17:(4,'.0032','40',-2,'.024'), 18:(8,'.0115','26.2',-2,'.0375'),
 19:(48,'.000125','750',-1,'.0013'),20:(24,'.0096','36',-1,'.027'),
 21:(48,'.00044','390',-2,'.0025'),22:(32,'.015','34',0,'.029'),
 23:(32,'.022','30',-1,'.032'),24:(48,'.0175','36',1,'.027'),
 25:(48,'.00022','890',1,'.0011'),26:(48,'.0012','161',1,'.006'),
 27:(24,'.009','45',1,'.021'),28:(32,'.009','49',3,'.020'),
 29:(48,'.00155','240',4,'.004'),30:(48,'.00125','215',5,'.0045'),
 31:(48,'.017','43',4,'.022'),32:(48,'.029','36',4,'.027')}
def check(folder,n):
    rows=[[A(int(v)) for v in line.split()] for line in (folder/'reference.txt').read_text().splitlines()]
    assert len(rows)==n and all(len(r)==3 for r in rows)
    x=normed(rows)
    E,g,_=derivatives(x,False)
    assert (g.transpose()*g)[0,0]<A('1e-210')
    # Exact decimal bracket of width 10^-100.
    scale=10**100
    ell=(E*scale).floor().unique_fmpz()
    assert ell is not None and E-A('1e-200')>A(ell)/scale and E<A(ell+1)/scale
    k,mu,sigma,L,r=map(A,PARAM[n])
    assert k>L and mu>0 and sigma>0 and r>0 and r<A('.06')
    assert sigma*r<1 and A('0.38')/2>r*A(2).sqrt()
    m=3*n
    xb=[[a+A(0,'1e-43') for a in row] for row in x]
    # Only for unit rows in this small coordinate box.
    Z=M(xb)
    rho=A(n)/3-A('0.5')
    pd(Z.transpose()*Z-rho*eye(3))
    tan,rot,rad,HH,C,b=derivatives(xb,True)
    pd(HH-eye(n)*L)
    K=(k-L)/4+49*b/32
    assert mu-K*r*r>A('0.000001'),('insufficient remainder slack',n,K,mu-K*r*r)
    B=tan+rad*k+rot*A(10)-eye(m)*mu
    pd(B)
    inv=B.inv()
    Y=[inv*c for c in C]
    F=M(m,m*m,[a for y in Y for a in y.entries()])
    G=M(m,m*m,[a for y in Y for a in y.transpose().entries()])
    S=F*G.transpose()
    pd(eye(m)*(sigma*sigma)-S)
    # First use the coarse global alignment, then its sharper local form.
    # Choose a rational lower endpoint for a certified Gram radius.
    tau=((rho.sqrt()-r)*r*10000).lower().floor().unique_fmpz()
    z=A(tau)/10000
    assert z>0 and (A(3)/rho).sqrt()*z<rho.sqrt()/A(2).sqrt()
    assert z<r*(rho.sqrt()-r/A(2).sqrt())
    lower='.'.join(divmod_str(int(ell),scale))
    msg=(f'N={n}  OK  ||grad||<1e-105  E_floor_100={lower}\n'
         f'k,mu,sigma,L,r={PARAM[n]}  Gram_radius={int(tau)}/10000  '
         'energy_growth_coefficient>=1e-6')
    print(msg,flush=True)
    return msg+'\n'
def divmod_str(a,b):
    hi,lo=divmod(a,b)
    return str(hi),str(lo).zfill(100)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--refine',action='store_true',help='regenerate integer witnesses before checking')
    p.add_argument('--record',action='store_true',help='save successful checks in each folder')
    p.add_argument('cases',type=int,nargs='*')
    args=p.parse_args()
    for n in args.cases or list(range(17,33))+[15,16]:
        folder=Path(f'N{n}') if n>=17 else Path('study')/f'N{n}'
        if args.refine: refine(folder,n)
        result=check(folder,n)
        if args.record: (folder/'local.txt').write_text(result)
