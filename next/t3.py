from perf import *
mode=int(sys.argv[1]);n=int(sys.argv[2]);w=float(sys.argv[3])
a=dataset(n,'raw',24,108)
tr=dataset(n,'hard',16,108)
a=np.r_[a,tr]
name='g%d_%s_%d'%(n,mode,round(w*100))
train(a,name,w=w,mode=mode,deg=4,iters=610,quant=.18)
assess(name,n,1500)
