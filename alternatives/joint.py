"""Covariance of angular sectors and a complex tangent Gram on a common star."""
from solver import *
def star(C,G,H,cones,obj,mode):
    eq=Lin();PSD=Lin();offset=len(obj);sizes=[];linked=mode>=2
    data=C.data
    next0={}
    for x,y,z in data['chart']['faces']:
        next0[x,y]=z;next0[y,z]=x;next0[z,x]=y
    for group in C.verts:
        i=group[0][0];cyc=[int(np.flatnonzero(C.A[i])[0])]
        while next0[i,cyc[-1]]!=cyc[0]:cyc.append(next0[i,cyc[-1]])
        d=len(cyc);n=1+2*d
        def A(j):return 1+j%d
        def Z(j):return 1+d+j%d
        row=PSD.row(np.zeros(n*(n+1)//2));sizes.append(n);PSD.rhs[row]=1
        gram=PSD.row(np.zeros(d*(2*d+1)));sizes.append(2*d)
        def loc(a,b):return min(a,b)+max(a,b)*(max(a,b)+1)//2
        known={(0,0)}
        def add(a,b,ids,v):
            if (min(a,b),max(a,b)) in known:return
            known.add((min(a,b),max(a,b)));PSD.add(row+loc(a,b),ids,v*(1. if a==b else np.sqrt(2)))
        def real(j,k,ids,v):
            for shift in (0,d):PSD.add(gram+loc(j+shift,k+shift),ids,v*(1. if j==k else np.sqrt(2)))
        def imag(j,k,ids,v):
            PSD.add(gram+loc(j,k+d),ids,-np.sqrt(2)*v)
            PSD.add(gram+loc(k,j+d),ids,np.sqrt(2)*v)
        for j in range(d):
            f,a,b,c=C.face(i,cyc[j],cyc[(j+1)%d]);X=C.faceatom[f];ids=C.ids[C.n+f]
            u,v,w=X[:,a],X[:,b],X[:,c]
            alpha=np.arccos((u-v*w)/np.sqrt((1-v*v)*(1-w*w)))
            Y=[1.,(alpha-2*np.pi/d)/.35,(w-.67)/.17,(v-.67)/.17]
            ix=[0,A(j),Z(j),Z(j+1)]
            for x,r in enumerate(ix):
                for y,s in enumerate(ix[:x+1]):add(r,s,ids,Y[x]*Y[y])
            real(j,j,ids,1-w*w)
            real(j,(j+1)%d,ids,u-v*w)
            imag(j,(j+1)%d,ids,np.sqrt(1-u*u-v*v-w*w+2*u*v*w))
        for j,k in zip(*np.tril_indices(n)):
            if (k,j) in known:continue
            if k>=1+d and j>=1+d:
                a,b=k-1-d,j-1-d
                s,t=cyc[a],cyc[b]
                p=C.pid[edge(s,t)];real(a,b,C.ids[p],C.atom[p])
                if linked and (b-a in (2,d-2)):
                    center=cyc[a+1 if b-a==2 else (b+1)%d]
                    p=C.pid[edge(i,center)]
                    m,l,r,h=C.hinge[p]
                    for perm in C.perms:
                        if edge(perm[m],perm[l])==edge(i,center) and edge(perm[r],perm[h])==edge(s,t):break
                    else:raise RuntimeError()
                    sg=1 if perm[m]==i else -1
                    ord0=1 if perm[r]==s else -1
                    # x_i=(R,sg*Q,0). z_k has known sign convention. The orientation of the star fixes any reflection.
                    orientation=1 if next0[perm[m],perm[l]]==perm[r] else -1
                    R=np.sqrt((1+C.atom[p])/2);Q=sg*np.sqrt((1-C.atom[p])/2)
                    # product at i from the conditional cross moments
                    def entries(x,y,vals,det=False):
                        vals=vals/np.sqrt(2)
                        if det:imag(a,b,x,vals)
                        else:
                            PSD.add(row+loc(k,j),x,vals*np.sqrt(2)/.17**2)
                            real(a,b,x,-vals)
                    for pa,pb,fac in [(0,0,R*R),(1,1,Q*Q),(0,1,R*Q),(1,0,R*Q)]:
                        ids=C.cross[p,pa,pb];entries(ids,0,fac)
                    for pa,pb,fac in [(1,2,R),(2,1,-R),(2,0,Q),(0,2,-Q)]:
                        ids=C.cross[p,pa,pb];entries(ids,0,-orientation*ord0*fac,True)
                    for u in (s,t):
                        z=C.pid[edge(i,u)]
                        PSD.add(row+loc(k,j),C.ids[z],np.sqrt(2)*(-.67*C.atom[z]+.67**2/2)/.17**2)
                    continue
                real(a,b,offset,-.17**2/np.sqrt(2))
                for u in (s,t):
                    p=C.pid[edge(i,u)]
                    real(a,b,C.ids[p],-.67*C.atom[p]+.67**2/2)
                imag(a,b,offset+1,1.)
                PSD.add(row+loc(k,j),offset,1);offset+=2
            else:
                PSD.add(row+loc(k,j),offset,1);offset+=1
        for j in range(1,n):
            r=eq.row([0.])
            for k in range(d):
                h=A(k);p=row+loc(h,j)
                eq.add(r,p,1. if h==j else 1./np.sqrt(2.))
    B=PSD.make(offset);F=eq.make(B.shape[0])
    G=sp.vstack([sp.hstack([G,sp.csc_matrix((len(H),offset-len(obj)))]),F@B,-B],format='csc')
    H=np.r_[H,eq.rhs,PSD.rhs]
    return G,H,cones+[cl.ZeroConeT(len(eq.rhs))]+[cl.PSDTriangleConeT(m) for m in sizes],np.r_[obj,np.zeros(offset-len(obj))]
