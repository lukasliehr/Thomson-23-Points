"""Generate or replay integer zonal witnesses. IDs in graph6 files are zero-based."""
from probe import *
import struct,hashlib
# For each graph family: product bounds, graph file, max degree, iteration budgets.
runs={
 'broad':((.53,.53,.816,.53,.53),'min5',23,[(90,170,170),(260,450,620)]),
 'gap':((.60,.33,.78,-.30,.20),'min5',6,[(105,175,190),(200,450,700),(600,1400,2400)]),
 'middle':((.49,.49,.82,.1,.35),'min5',6,[(105,175,190),(260,560,780),(600,1400,2400)]),
 'n4':((.53,.53,.816,.53,.53),'small',6,[(90,170,170),(260,450,620)]),
}
def generate(key):
    params,name,md,budgets=runs[key]
    types=table_types(*params)
    with open(key+'.bin','wb') as out, open(key+'.csv','w') as log:
        print('id,n4,max_degree,trials,sampled_margin,verified_margin',file=log)
        for num,A in graphs(name,md):
            degree=A.sum(axis=1)
            for k,steps in enumerate(budgets):
                s,v,buf=test(A,types,steps)
                if v>0:
                    out.write(struct.pack('<I',num)+buf)
                    break
            print(num,np.count_nonzero(degree==4),degree.max(),k+1,round(s,8),round(float(v),10) if v>0 else '',sep=',',file=log,flush=True)
def replay(key):
    params,name,md,budgets=runs[key]
    types=table_types(*params)
    raw=Path(key+'.bin').read_bytes()
    size=4+2*sum(RANKS)*N
    assert len(raw)%size==0
    witnesses={struct.unpack('<I',raw[i:i+4])[0]:raw[i+4:i+size] for i in range(0,len(raw),size)}
    assert len(witnesses)*size==len(raw)
    allcnt=collections.Counter();ok=collections.Counter();worst=1000;left=[]
    for num,A in graphs(name,md):
        deg=A.sum(axis=1)
        group=(int(deg.max()),int(np.count_nonzero(deg==4)))
        allcnt[group]+=1
        if num in witnesses:
            v=verify(types,domains(A,types),witnesses.pop(num))-U
            assert v>0,(num,v)
            worst=min(v,worst)
            ok[group]+=1
        else:left.append(num)
    assert not witnesses
    print(key,'params',params,'source',name,'max_degree',md,'tested',sum(allcnt.values()),'excluded',sum(ok.values()),'worst margin',float(worst) if ok else '-')
    print('maxdeg,n4,all,verified,left')
    for g,c in sorted(allcnt.items()):print(*g,c,ok[g],c-ok[g],sep=',')
    if len(left)<=50: print('remaining',left)
    print('sha256',hashlib.sha256(raw).hexdigest())
if __name__=='__main__':
    for key in sys.argv[2:]:
        if sys.argv[1]=='generate':generate(key)
        replay(key)
