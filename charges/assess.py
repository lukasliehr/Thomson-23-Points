from ring import *
def load(name):
    if name in ('peak','low','high','deg'):
        get=getter(name)
        def fun(A):
            G,e,op,m=gr(A)
            C=np.zeros((253,7))
            C[e],offset=get(A,e)
            return C,offset
        return fun
    raw=np.load(name+'.npz');x=raw['x'];floor=raw['floor']-.000035
    bank=Bank(tuple(raw['degrees'].tolist()),tuple(raw['targets'].tolist()),int(raw['ell']))
    def f(A):return bank.coefs(A,x,floor),0.
    return f
def score(keys,names,path):
    fs=list(map(load,names))
    out=[]
    for j in keys:
        A=adj(queue[j])
        scores=[]
        for f in fs:
            c,off=f(A)
            s,b,F=inspect(A,c,off,steps=(140,235,320))
            scores.append(b)
        print(j,defect(A),*['%.6f'%v for v in scores],flush=True)
        out.append([j,defect(A)]+scores)
    np.save(path,np.array(out))
    for k,name in enumerate(names):
        y=np.array(out)[:,2+k]
        print('summary',name,len(keys),np.sum(y>0),np.percentile(y,[0,20,50,80,100]),flush=True)
if __name__=='__main__':
    tags=sys.argv[4:];fam=family(sys.argv[1])
    ids=np.random.default_rng(42).choice(len(fam),min(int(sys.argv[2]),len(fam)),replace=False)
    score([fam[i][0] for i in ids],tags,sys.argv[3])
