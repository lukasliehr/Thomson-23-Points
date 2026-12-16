"""Third pass conditional on distances/PATHS.md for residual hull graphs."""
from exact import *
import exact
RULES=['peak.json','low.json']
caps=tuple(table_types(.3122,.53,.808,.105,.460))
extra=tuple((Q(-1),Q(h,1000)) for h in (0,-259,-690,-950))
def paths(A):
    D=A@A
    q=D@A
    u=q[I,J]
    w=D@D
    v=w[I,J]
    h=(w@A)[I,J]
    code=np.full(253,-1)
    free=(A[I,J]==0)&(D[I,J]==0)
    code[free&(u==1)]=0
    code[free&(u==0)]=1
    code[free&(u==0)&(v==0)]=2
    code[free&(u==0)&(v==0)&(h==0)]=3
    return code
class PathRule(Rule):
    def __init__(self,name):
        super().__init__(name)
        block,n=coeff(extra,5)
        assert n==self.rows
        self.start=len(self.values)
        self.values=np.vstack([self.values,np.ctypeslib.as_array(block).reshape(4,n,7)])
        self.tab=self.values.ctypes.data_as(ct.POINTER(ct.c_int64))
        self.C=np.vstack([self.C,np.zeros((4,7))])
    def slots(self,A):
        idx=super().slots(A)
        q=paths(A)
        idx[q>=0]=self.start+q[q>=0]
        return idx
def run(args):
    i,A=args
    idx=domains(A,caps)
    k=paths(A)
    idx[k>=0]=6+k[k>=0]
    gr=np.ascontiguousarray(np.array(caps+extra,float)[idx])
    V=np.empty((sum(RANKS),23))
    for j,r in enumerate(tab):
        s=r.slots(A)
        C=np.ascontiguousarray(r.C[s])
        C[A[I,J]==1,0]+=float(r.offset(A))/63
        val=libs().minimize(gr.ctypes.data,V.ctypes.data,148,280,370,.025,3,C.ctypes.data)
        if val<=0:continue
        buf=pack(V)
        if buf and r.margin(s,buf,A)>0:return bytes([j])+buf
    return bytes([255])+bytes(size)
def todo(family):
    gs=cases(family)
    for label in ('final','extra'):
        data=lzma.decompress(Path(f'{family}-{label}.xz').read_bytes())
        assert len(data)==(size+1)*len(gs)
        gs=[r for r,status in zip(gs,data[::size+1]) if status==255]
    return gs
def main(workers):
    global tab,libs
    exact.types=caps
    tab=[PathRule(name) for name in RULES]
    lists=[todo('small'),todo('min5')]
    if workers:
        from fit import libs
        import multiprocessing as mp
        rec=[]
        start=time.monotonic()
        with mp.get_context('fork').Pool(int(workers)) as pool:
            for j,row in enumerate(pool.imap(run,lists[0]+lists[1],chunksize=4),1):
                rec.append(row)
                if j%100==0:print(j,sum(r[0]!=255 for r in rec),round(time.monotonic()-start,1),flush=True)
        Path('paths.xz').write_bytes(lzma.compress(b''.join(rec)))
    data=lzma.decompress(Path('paths.xz').read_bytes())
    chunk=size+1
    assert len(data)==chunk*sum(map(len,lists))
    j=0
    for name,g in zip(('small','min5'),lists):
        good=[];hist=collections.Counter();mins=[]
        for i,A in g:
            row=data[j*chunk:(j+1)*chunk];j+=1
            if row[0]==255:continue
            r=tab[row[0]];v=r.margin(r.slots(A),row[1:],A)
            assert v>0
            good.append(i);hist[row[0]]+=1;mins.append(v)
        print(name,'PASS path extras',len(good),'of',len(g),'minimum',min(mins,default=None),'rules',sorted(hist.items()),flush=True)
        print('additional indices',good,flush=True)
if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 0)
