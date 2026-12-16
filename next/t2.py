from perf import *
mode=int(sys.argv[1]);n=int(sys.argv[2]);w=float(sys.argv[3])
a=dataset(n,'raw',35,187)
name='p%d_%s_%d'%(n,mode,round(w*100))
train(a,name,w=w,mode=mode,deg=4,iters=490,quant=.14)
assess(name,n,1500)
