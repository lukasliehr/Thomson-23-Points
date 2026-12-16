from discover import *
from polish import polish
d,a,k,n=map(int,sys.argv[1:5])
name=f'cycle{d}_{a}_{k}'
m=Model(23,a*.001,.808,k,k,L=15,H=11,T=7,M=5,pair=d)
if n>0:
 iterate(m,name+'.npz',n)
polish(m,name+'.npz',name+'p.npz')
witness(m,name+'p.npz',name+'.json')
