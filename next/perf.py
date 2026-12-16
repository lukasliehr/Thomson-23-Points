from train import *
def dataset(n,tag='raw',size=1000,seed=42):
 if tag=='raw':f=Path('../experiments/raw'+(str(n) if n!=23 else '')+'.g6')
 else:f=Path('inputs/'+tag+str(n)+'.g6')
 raw=f.read_bytes().splitlines();idx=np.random.default_rng(seed).choice(len(raw),min(size,len(raw)),replace=False)
 return np.array([adj(raw[i]) for i in idx])
def params(name):return {k:v.item() if len(v.shape)==0 else v for k,v in np.load(name+'.npz').items()}
def values(A,x,r,mode,deg,w,bins=101):
 X,C=polyfeatures(A,deg,mode)
 d=C.shape[1];n=len(A);K=len(x)
 Z1=np.einsum('ki,pij->pkj',x[:,:r],X)
 V=(x[:,r:]@C.reshape(n,d,-1)).reshape(n,K,N,N)
 Z=(V.transpose(0,1,3,2)@V)+Z1[:,:,:,None]*Z1[:,:,None,:]
 dom=domains(A)
 ZZ=Z[:,:,I,J].transpose(0,2,1)
 val=np.full(dom.shape,np.inf)
 for i in range(8):
  t=space(i,bins)
  j=dom==i
  if not np.any(j):continue
  val[j]=np.min(fe(t,i,w)-2*ZZ[j]@legs(t,K)[:,1:].T,axis=1)
 return np.sum(val,1)-np.trace(Z,axis1=-1,axis2=-2).sum(1)-U
def assess(name,n=23,num=500):
 p=params(name)
 for h in ['raw','hard']:
  A=dataset(n,h,num)
  v=np.hstack([values(B,**p) for B in np.array_split(A,8)])
  print(name,h,n,len(v),'success',round((v>0).mean(),3),'pct',np.percentile(v,[0,1,10,50,90,100]).round(3),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:
  n=int(name[1:3]) if name[1:3].isdigit() else 23
  assess(name,n)
