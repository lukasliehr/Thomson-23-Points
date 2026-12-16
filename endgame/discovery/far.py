from global_test import *
def widths(p,width=2,lo=.3122):
    i,j=porg[p][0];nc=int(adj[i]@adj[j]);u=center[p]
    return (max(-1,u-width,2*nc*lo*lo/(1+max(0,nc-1)*.808)-1),min(u+width,[.338,.515,.53][min(2,nc)]))
def fareqs(d,width=2,lo=.3122,n=29):
    h=[]
    for p in d.ind:
        t=center[p]
        init=d.pair(p,t)
        a,b=widths(p,width,lo)
        for u in np.linspace(a,b,n):
            if abs(u-t)>1e-6:
                q=(d.pair(p,u)-init)/(u-t)**2
                if p!=0:q-=d.jac[d.ind.index(p)]/(u-t)
                h.append(q[None,None,:])
    return h
class Test(Glob):
    def setup(self,w=2,lo=.3122):
        super().setup()
        self.psd=fareqs(self,w,lo)+self.psd[1:]
if __name__=='__main__':
    for w in [.1,.2,.4,2.]:
        print("width",w)
        for close in (False,True):
            d=Test(9,1,close);d.setup(w);d.solve()
