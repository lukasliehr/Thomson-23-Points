"""Write a compact witness. Discovery only."""
import json,sys,numpy as np,ghost
t=np.load(sys.argv[1]+'.npz')
x=t['x']; K=int(t['K']);c=int(round(1000*float(t['c'])))
m=ghost.Model(c/1000,float(t['b']),K,H=K+1,L=20)
D=2**44
def dy(a): return np.rint(a*D).astype('int64').tolist()
def make(M):
 lam,V=np.linalg.eigh(M)
 return dy((V*np.sqrt(np.maximum(lam,0))).T)
w={'c':c,'K':K,'L':20,'force':dy(x[1:2+K]),'leg':dy(x[-20:].clip(0)),'factors':[make(M) for M in m.matrices(x)]}
print('proposal',c,K,x[0]*253)
json.dump(w,open(sys.argv[1]+'.json','w'),separators=(',',':'))
