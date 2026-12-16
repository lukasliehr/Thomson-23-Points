from discover import *
a,b=float(sys.argv[1]),float(sys.argv[2])
k=int(sys.argv[3])
n=int(sys.argv[4]) if len(sys.argv)>4 else 20
m=Model(23,a,b,k if k<100 else k//100,k%100,L=15,H=13,T=9,M=5,pair=a>.70)
name=f"{round(10000*a)}-{round(10000*b)}-{k}"
if n>0:
 iterate(m,name+'.npz',n)
if n<0:
 from polish import polish
 polish(m,name+'.npz',name+'p.npz')
if n<=0:
 witness(m,name+('p' if n<0 else '')+'.npz','../proof/'+name+'.json')
