"""Re-evaluate a numerical proposal under a changed lower hull-edge cutoff."""
from compact import *
def narrow(path,lo,out):
    d=json.loads(Path(path+'.json').read_text())
    C=Chart(d['index']);C.grid(4,4);m=C.A@C.A
    cap=min(.53,max(.501,1.032-lo)) if lo>.501 else .53
    for p,o in enumerate(C.pairs):
        i,j=o[0];count=m[i,j]
        C.bound[p]=(lo,B0) if p in C.hinge else ((2*count*lo*lo/(1+(count-1)*B0)-1 if count else -1),[.808+cap-1,min(.515,cap),cap][count])
    z={k:np.asarray(d[k],float)/1.e12 for k in ['Z','Q','lam','beta']}
    z['lo']=lo
    b,floors=inspect(C,z,False,fine=True)
    d.update(tight=1,lo=str(lo),floors=np.floor(np.array(floors)*1.e9).astype(np.int64).tolist())
    Path(out+'.json').write_text(json.dumps(d,separators=(',',':'))+'\n')
if __name__=='__main__':narrow(sys.argv[1],float(sys.argv[2]),sys.argv[3])
