from perf import *
n=int(sys.argv[1])
a=dataset(n,'raw',22,7)
train(a,'p%d'%n,w=.45,mode=2,deg=4,iters=270)
assess('p%d'%n,n)
