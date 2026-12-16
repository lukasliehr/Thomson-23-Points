from fit import *
from scipy.optimize import linprog
import scipy.sparse as sp
def optimize(name,enabled):
    free={q:[(-float(os.environ["W"]),-.033) if os.environ.get("LO") else (.033,float(os.environ["W"]))] if q<43 else [(.033,.808-center[q])] for q in enabled}
    lines=list(patterns(free))
    keys=sorted(set((k,a) for k,comb,ln in lines for a,b in enumerate(comb) if b))
    D=int(os.environ.get("D",1))
    vkeys=[]
    for f,tri in enumerate(faces):
      os0=opposite(tri)
      for jj,p in enumerate(os0):
        if p in enabled:
          for k in range(2):
            for h in range(3):
                if h==jj:continue
                for power in range(D):
                    vkeys.append((f,jj,k,h,power))
    n=2*len(keys)+len(vkeys)
    spars=[]
    eq=np.zeros((len(free)*2,n))
    for i,(h,a) in enumerate(keys):
        q=d.records[h][1][a]
        j=enabled.index(q)
        eq[2*j:2*j+2,i*2:i*2+2]=np.eye(2)*len(porg[h+37])/len(porg[q])
    def info(h,comb,ln):
        data=[]
        for i,b in enumerate(comb):
            if b:
                k=keys.index((h,i))
                data.extend([(2*k,1,None,None,0),(2*k+1,1,None,i,1)])
        for f,ax,j,_ in d.records[h][3]:
            for jj,ix in enumerate(ax):
                if not comb[ix]:continue
                for k in range(2):
                    sign=int(k==j)-int(j==2)
                    if sign:
                        for z,iz in enumerate(ax):
                            if jj==z:continue
                            for pw in range(D):
                                u=2*len(keys)+vkeys.index((f,jj,k,z,pw))
                                data.append((u,sign,iz,ix,pw))
        return data
    res=[info(*u) for u in lines]
    def cons(i,V):
        k,comb,ln=lines[i]
        B=np.zeros((len(V),n+1))
        m=sum(bool(v) for v in comb)
        B[:,-1]=m
        for a,b,j,l,pw in res[i]:
            c=1 if j is None else V[:,j]/.033
            if pw:c=c*(V[:,l]-ln[l,0])/(ln[l,1]-ln[l,0])
            B[:,a]+=b*c
        return np.c_[B,funcs[k](V)*1e6]
    for i,(k,comb,ln) in enumerate(lines):
        V=softgrid(*ln.T)
        H=cons(i,V)
        spars.append(H[np.argsort(H[:,-1])[:40]])
        spars.append(H[::27])
    for step in range(18):
        Z=np.vstack(spars)
        M=sp.csc_matrix(Z[:,:-1])
        Ar=sp.vstack([sp.hstack([M,sp.csc_matrix((len(Z),n))]),sp.hstack([sp.eye(n),sp.csc_matrix((n,1)),-sp.eye(n)]),sp.hstack([-sp.eye(n),sp.csc_matrix((n,1)),-sp.eye(n)])],format='csc')
        ans=linprog(np.r_[np.zeros(n),-1.,np.ones(n)*.0004],A_ub=Ar,b_ub=np.r_[Z[:,-1],np.zeros(n*2)],A_eq=np.c_[eq,np.zeros((len(eq),n+1))],b_eq=np.zeros(len(eq)),bounds=(-250000,250000),options={'threads':1})
        if not ans.success: print(ans.message);return
        coeff=ans.x[:n]
        worst=1e6
        for i,(k,comb,ln) in enumerate(lines):
            def ff(v):
                s=funcs[k](v)*1e6
                for a,b,j,l,pw in res[i]:
                    if not coeff[a]:continue
                    c=1 if j is None else v[:,j]/.033
                    if pw:c=c*(v[:,l]-ln[l,0])/(ln[l,1]-ln[l,0])
                    s-=b*c*coeff[a]
                return s
            val,T=minimize(ff,*ln.T)
            worst=min(worst,val/sum(bool(v) for v in comb))
            spars.append(cons(i,T[None,:]))
        print('step',step,ans.x[n],worst,flush=True)
        if ans.x[n]<-10:break
        if worst>ans.x[n]*.95 and worst>0:break
    B=np.rint(coeff*1e6).astype(int)
    for p in enabled:
        refs=[i for i,(h,a) in enumerate(keys) if d.records[h][1][a]==p]
        weights=[len(porg[37+keys[a][0]])//3 for a in refs]
        for j in range(2):
            assert min(weights)==1 or all(w==2 for w in weights)
            amt=sum(B[2*a+j]*w for a,w in zip(refs,weights))
            ii=refs[weights.index(min(weights))]
            B[2*ii+j]-=amt//min(weights)
    entries=[[h,a,[int(B[2*i]),int(B[2*i+1])]] for i,(h,a) in enumerate(keys)]
    fx=[[*k,int(B[2*len(keys)+i])] for i,k in enumerate(vkeys) if B[2*len(keys)+i]]
    json.dump(dict(entries=entries,enabled=enabled,fx=fx),open(name+'.json','w'))
if __name__=='__main__':optimize(sys.argv[1],list(map(int,sys.argv[2:])))
