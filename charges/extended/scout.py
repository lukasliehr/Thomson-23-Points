from design import *
keys=(B0/'next/queues/order23-through-six.g6').read_bytes().splitlines()
for name in sys.argv[2:]:
 i=int(name)
 t=time.time()
 raw,d=fit(keys[i],None,int(sys.argv[1]),show=False)
 print(i,round(raw,7),round(time.time()-t,3),flush=True)
 np.savez('n'+name+'.npz',x=d,line=keys[i])
