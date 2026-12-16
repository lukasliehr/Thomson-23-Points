"""Pack only complete upper trees using the scored roots for this level."""
from export import *
def write(L):
    R=[];W=[];F=633-L
    stops=[L]+[s for s in (150,420)if s>L]
    for k in range(39,48):
        for a,b in zip(stops,stops[1:]):
            p=Path(f"trees/d{F}_{k}_{a}_{b}")
            t,w,c,h=extract(p)
            assert not c and not h,(p,h[:2])
            W.extend(w);R.append([k,a,b,t])
    raw=json.dumps(dict(level=L,rows=R,n=len(W)),separators=(',',':')).encode()+b'\n'
    raw+=np.frombuffer(b''.join(W),'u1').reshape(-1,4).T.copy().tobytes()
    print(L,len(R),len(W),flush=True)
    Path(f"high{L}.xz").write_bytes(lzma.compress(raw,preset=3))
if __name__=="__main__":write(int(sys.argv[1]))
