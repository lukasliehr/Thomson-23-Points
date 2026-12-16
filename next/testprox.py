from prox import *
A=data(10)
for f in [0,1,2,4,8,12]:
 try:h=np.load(f'h{f}.npy')
 except:continue
 for eta in [.001,.005,.02,.08]:
  y=run(A,h,.45,eta,48,init=2)
  print(f,eta,'first',np.round([x[0] for x in y.values()],3),'med',np.median(y[48].reshape(5,-1),axis=1).round(3))
