"""Exact small Gram tests for threshold geometry. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product

def pd(M):
    while M:
        d=M[0][0]
        if d<=0:
            return False
        M=[[d*M[i][j]-M[i][0]*M[0][j] for i in range(1,len(M))]
              for j in range(1,len(M))]
    return True

def gram(t,s,b):
    e,f,g,h=s
    return [[1,t,e,f],[t,1,g,h],[e,g,1,b],[f,h,b,1]]

def check(a,b):
    """Check all premises at exact rational thresholds 0<a<b<1."""
    # For q=cos(beta), all radial contact angle cosines are <sqrt((1+q)/2).
    upper=(1+2*a)/(2+2*a)
    if any((b-x*y)**2>=upper*(1-x*x)*(1-y*y) for x,y in product((a,b),repeat=2)):
        raise ValueError(f"{a} {b} azimuth test failed")
    conditions=(0<a<b<1, 3*b*b<1+2*a, (1-a)*(1-b)>(b-a)**2)
    if not all(conditions):
        raise ValueError(f'geometry threshold out of range {a} {b} {conditions}')
    for s in product((a,b), repeat=4):
        if not pd(gram(a,s,b)):
            raise ValueError(f'lower endpoint {a} {b} {s}')
        if s in ((a,b,b,a),(b,a,a,b)):
            continue
        if not pd(gram(b,s,b)):
            raise ValueError(f'upper endpoint {a} {b} {s}')
    d=1-(b-a)**2/(1-b)
    D=4*b*b/(1+a)-1
    return d,1+a-b,D

def fmt(x,upper=False):
    k=x*10**7
    z=-((-k)//1) if upper else k//1
    return f"{z//10**7}.{z%10**7:07}"

if __name__=="__main__":
    print('n theta b min_side one_per_opposite_pair max_diagonal')
    for n,b,ths in ((17,734,[310,320,330,340,350,360,370,380,390,400,410,420,430,440,450,460]),
                    (18,744,[331,340,350,360,370,380,390,400,410,420,425,430,440,450,460,470,480])):
        for a in ths:
            x,y=Q(a,1000),Q(b,1000)
            d,M,D=check(x,y)
            print(n,fmt(x),fmt(y),fmt(d),fmt(M),fmt(D,True))
