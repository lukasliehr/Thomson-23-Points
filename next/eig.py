from prox import *
import lzma
def extract(s='experiments/pilot'):
 raw=lzma.decompress((prev/(s.replace('pilot','shared')+'.xz')).read_bytes())
 r=np.frombuffer(raw,'u1').reshape(-1,1565)
 Z=r[:,1:].copy().view('<i2').reshape(len(r),34,23)/32768.
 L=np.stack([X.transpose(0,2,1)@X for X in np.split(Z,[11,17,22,26,30],axis=1)],1)
 A=np.array([adj(b) for b in (prev/(s+'.g6')).read_bytes().splitlines()])
 return A,L,r[:,0]
if __name__=='__main__':
 A,L,s=extract()
 ii=np.where(s==45)[0];A=A[ii]; L=L[ii]
 print('mean',L.mean((0,2,3))*2,'diagonal',np.diagonal(L,axis1=-2,axis2=-1).mean((0,2))*2)
 D=A.sum(1)
 for z in range(6):
  M=L[:,z]
  P=np.eye(23)-np.ones((23,23))/23
  l=np.linalg.eigvalsh(P@M@P)
  print(z,'spec',l.mean(0)[::-1][:12].round(5),'net',np.mean(M.sum(1).std(1)/23))
  for c in range(6):
   q=M[:,I,J][domains(A)==c]
   if len(q):print(c,len(q),q.mean().round(6),q.std().round(6))
