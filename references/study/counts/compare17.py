"""Companion N=17 bounds at theta=7/20 and cap=367/500."""
from replay import competitor, cut, Path, Q, comb, sys
def verify17(exe):
    n=17
    competitor(n)
    a=Q(7,20)
    b=Q(367,500)
    cm,ch,cv,rhs=cut(exe,'n17H',n,a,b,allow=8000)
    assert cv==0 and ch<0 and max(Q(0),cm*comb(n,2))+2*ch<rhs
    print('PASS H <= 1 at 7/20')
    cm,ch,cv,rhs=cut(exe,'n17m',n,a,b,allow=900)
    assert ch==cv==0 and cm>0 and 38*cm<rhs
    print('PASS m >= 39')
    cm,ch,cv,rhs=cut(exe,'wide17v',n,a,b,allow=4700)
    assert ch==0 and cv<0 and max(Q(0),cm*comb(n,2))+10*cv<rhs
    print('PASS V <= 9')
if __name__=='__main__':
    verify17(Path(sys.argv[1]).resolve())
