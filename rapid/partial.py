"""Preserve valid subboxes of unfinished trees. Certify every closed leaf before emitting a remaining region."""
from condense import *
d=Path('../jet')
def archive(i):
 origin='deg4' if i in (514,516,1846,1847) else 'deg7'
 fs=["reg5"] if i in (2493,4059,3821) else ["reg6"] if i in (530,4060,3822,2458) else ["reg2"] if i in (564,4061) else [origin]
 if (d/'logs'/str(i)).is_file():fs.append(str(i))
 fs += sorted(f.name for f in (d/'logs').glob('ext'+str(i)+'*'))
 data={}
 for f in fs:
    for s in (d/'logs'/f).read_text().splitlines():
        p=s.split()
        if len(p)<6 or p[0]!='trial' or p[1].split('_')[0]!=f'p{i}':continue
        seq=tuple(tuple(map(int,x.split('-')))for x in p[1].split('_')[1:])
        assert seq not in data
        data[seq]=p[1],int(p[2])
 assert () in data
 choices={a[:-1]:a[-1][0] for a in data if a}
 bits=[]
 def tree(seq,g):
    if seq not in data:return False
    file,ok=data[seq]
    if ok:
        if len(file)>255:file=file.split('_')[0]+'h'+hashlib.sha256(file.encode()).hexdigest()
        w=np.fromfile(d/'memo'/file,dtype='<i4')
        assert len(w)==4952
        bits.append((g,w));return None
    if seq not in choices:return False
    e=choices[seq]
    assert g[e,0]<576<g[e,1]
    sub=[]
    for q in [1,0]:
        box=g.copy();box[e,q]=576
        sub.append(tree(seq+((e,q,576),),box))
    return False if sub==[False,False] else [e,576,*sub]
 X=tree((),np.tile(np.array([319,828],dtype='<i4'),(63,1)))
 return X,bits
def run(ids,proc):
 dest=Path("partial");dest.mkdir(exist_ok=True)
 A=[];B={}
 for i in ids:
    t,v=archive(i)
    print(i,len(v),flush=True)
    A.extend((i,j,g,w)for j,(g,w)in enumerate(v))
    B[i]=(t,[None]*len(v))
 counts=Counter();elapsed=0.;n=0
 with mp.Pool(proc,initializer=init) as p:
    for i,j,prec,w,v,dt in p.imap_unordered(attempt,A):
        tree,entries=B[i];entries[j]=w
        counts[prec]+=1;n+=1;elapsed+=dt
        if n%100==0:print('checked',n,'of',len(A),round(elapsed,2),flush=True)
        if all(x is not None for x in entries):
            raw=np.stack(entries).view('u1').reshape(len(entries),-1,4).transpose(2,0,1).copy().tobytes()
            header=json.dumps([i,tree],separators=(',',':')).encode()+b'\n'
            (dest/f'{i}.xz').write_bytes(lzma.compress(header+raw,preset=2))
            del B[i]
 assert not B
 print('done',counts,round(elapsed,2),flush=True)
if __name__=='__main__':run(list(map(int,sys.argv[2:])),int(sys.argv[1]))
