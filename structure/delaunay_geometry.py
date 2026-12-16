"""Radial restrictions for a Delaunay vertex of degree three.
Assumes covering height .81 and product cap .810. Integer arithmetic.
"""
from fractions import Fraction as Q
from math import isqrt
from itertools import combinations_with_replacement
from functools import lru_cache
if not __debug__: raise RuntimeError('Assertions must be enabled')
B=810
R2=Q(3439,6561)
r2=Q(1000-B,1000+B)
S=10**9
def radical(x):return isqrt(x.numerator*S*S//x.denominator)
def ceildiv(x,y):return -((-x)//y)
@lru_cache(None)
def p(t):return radical(Q(1000-t,1000+t))
def signed_sine(c):return isqrt(S*S-c*c)
bins=[(i,min(i+1,B)) for i in range(680,B,1)]
def bounds():
    # A universal lower bound on each t_A.
    assert 0<2*r2<R2
    P2=(R2-2*r2)**2/R2
    assert (1-P2)/(1+P2)>Q(680,1000)
    # Jensen's inequality for arccos(p_i/R), followed by a secant.
    # The secant covers the entire allowed range of p.
    lo=Q(radical(r2),S)
    hi=Q(radical(P2)+1,S)
    assert hi**2<Q(1,3)
    f=lambda x:(1-x*x)/(1+x*x)
    Rupper=Q(radical(R2)+1,S)
    avg=f(lo)+(f(hi)-f(lo))*(Rupper/2-lo)/(hi-lo)
    assert avg>Q(766,1000)
    print('PASS t_A > .680 and average t_A > .766')
@lru_cache(None)
def width(t):
    c=radical(Q(1000-t,1000+t)/R2)
    s=signed_sine(c)+1
    return c,s
@lru_cache(None)
def wc(i,j):
    a,b=width(i); c,d=width(j)
    x=(a*c-b*d)//S
    assert -S<x<0
    return x
@lru_cache(None)
def endpoint(rng,beta):
    # cos(phi_i) = upper bound on cos azimuth between i and B.
    def cosup(u):
        a,b=B*1000-u*beta,(10**6-u*u)*(10**6-beta*beta)
        assert a>0
        return isqrt(S*S*a*a//b)+1
    c=max(map(cosup,rng))
    assert 0<c<S
    return c,signed_sine(c)
def check():
    bounds()
    total=0
    tight={}
    levels=[(770,460),(775,471),(780,484),(785,496),(790,509),(793,517),(795,522),(800,536),(805,549),(810,560)]
    for inds in combinations_with_replacement(bins,3):
        i,j,k=(v[1] for v in inds)
        if wc(i,j)+width(k)[0]>0:continue
        total+=1
        beta=next(b for a,b in levels if sum(v[0] for v in inds)<=3*a)
        boxes=[]
        for h in range(3):
            X,Y,Z=inds[h:]+inds[:h]
            x,y,z=X[1],Y[1],Z[1]
            a,b=wc(x,z),wc(y,z)
            # Upper bound on cos of the angle between X and Y.
            c=ceildiv(a*b-signed_sine(a)*signed_sine(b),S)
            assert -S<c<0
            s=signed_sine(c)+1
            def ga(t):return isqrt((10**6-t*t)*S*S//10**6)
            aa_lo=X[0]*Y[0]*(S//10**6)+(wc(x,y)*(ga(X[0])+1)*(ga(Y[0])+1))//S**2
            aa_hi=x*y*(S//10**6)+ceildiv(c*ga(x)*ga(y),S**2)
            boxes.append((aa_lo,aa_hi))
            r,t=p(x),p(y)
            for U,u,v in [(X,r,t),(Y,t,r)]:
                d,e=endpoint(U,beta)
                # Lower bound on p_B on the segment XY, at an endpoint
                # of the allowed azimuth interval.
                low=u*d//S+((v*S-u*c)*e)//(s*S)
                assert low>p(beta)+1,(inds,h,beta,low,p(beta))
        u=sorted([a for a,b in boxes])
        v=sorted([b for a,b in boxes])
        for av,b in levels:
            if b<beta:continue
            if av not in tight:tight[av]=[u,v]
            tight[av]=[[min(i,j) for i,j in zip(u,tight[av][0])],[max(i,j) for i,j in zip(v,tight[av][1])]]
    print('PASS',total,'possible triples out of',len(bins)*(len(bins)+1)*(len(bins)+2)//6)
    targets=[458,470,482,495,508,516,521,535,548,560]
    print('M <=  t_B <  t_AA <  (all in thousandths)')
    for (av,b),target in zip(levels,targets):
        low,high=tight[av]
        assert min(low)>358*10**6 and max(high)<target*10**6
        print(av,b,target)
    print('PASS every neighbor-neighbor product > .358')
    return levels
if __name__=='__main__':check()
