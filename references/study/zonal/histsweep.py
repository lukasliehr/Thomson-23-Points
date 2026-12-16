"""Full N18 (.37) histogram survivor pass. Each input record is retained or certified."""
from census_test import *
import hashlib
N=18; TH=37; BLOCK=4096
HI=Path('hist')
SRCROOT=Path(os.environ.get('INPUTDIR','../census'))
def boxes(n,th):
    assert (n,th)==(N,TH)
    a=Q('.37');b=Q('.744')
    # 0..2 are contacts by common-neighbor count 0,1,2+.
    types=[(Q('.60'),b),(Q('.45'),b),(a,b),(Q(-1),Q('-.18'))]
    for m in range(1,7):
        types.append((2*m*a*a/(1+(m-1)*b)-1,Q('.25') if m==1 else Q('.36')))
    types.extend((lo,a) for lo,hi in types[5:10])
    return types
import census_test
census_test.domains=boxes
def decode(raw,d):
    assert len(raw)%28==0
    data=np.frombuffer(raw,'u1').reshape(-1,28)
    assert np.all(data[:,0]==81) and np.all(data[:,27]==10)
    bits=data[:,1:27]-63
    assert np.all(bits<64) and np.all((bits[:,-1]&7)==0)
    pairs=np.unpackbits(bits[:,:,None],axis=2)[:,:,2:].reshape(len(data),-1)[:,:153]
    a=np.zeros((len(data),18,18),'u1')
    a[:,*np.tril_indices(18,-1)]=pairs
    a+=a.transpose(0,2,1)
    deg=a.sum(axis=1)
    assert np.all(deg>=4) and np.all(deg<=6)
    assert np.all(deg.sum(axis=1)==2*(48-d))
    m=a@a
    assert np.all((m<=2)|(a==0))
    assert np.all((m*a).sum(axis=(1,2))==6*(32-2*d))
    q=a*(m<=1)
    possible=(q@q)>=2
    slots=np.where(a>0,m,3+m+5*possible)
    return slots[:,*np.triu_indices(18,1)].astype('u1',copy=False).copy(order='C')

def setup():
    for d in (5,6):tables(N,TH,d)
def name(family,d):
    return f'18-{family}{d}'
def jobs(family,d):
    f=SRCROOT/(name(family,d)+'.g6')
    size=f.stat().st_size
    assert size%28==0
    for i in range(0,size,28*BLOCK):yield f,d,i
def work(args):
    f,d,pos=args
    start=time.monotonic()
    with f.open('rb') as r:
        r.seek(pos)
        raw=r.read(28*BLOCK)
    ids=decode(raw,d)
    keys=raw.splitlines()
    assert len(keys)==len(ids)
    hist=[0,0,0]
    worst=Q(1)
    path=HI/f'{f.stem}-{pos//(28*BLOCK):05d}'
    ranks0=[(k,*tables(N,TH,k)) for k in (5,6)]
    vals=[np.empty((sum(row[-1]),18)) for row in ranks0]
    with gzip.open(str(path)+'.gz','wb',compresslevel=1) as certs, open(str(path)+'.left','wb') as left:
        for i,key in enumerate(keys):
            slot=ids[i]
            for (k,v,fast,types,ranks),V in zip(ranks0,vals):
                g=types[slot]
                score=fast(g.ctypes.data,V.ctypes.data,115,135,90,.024,1)
                if score<=0:continue
                q=np.rint(V*32768)
                if not(np.all(q<32768) and np.all(q>=-32768)):continue
                buf=q.astype('<i2').tobytes()
                b=v(buf,slot.tobytes())
                if b>U0[N]:
                    hist[k-5]+=1
                    worst=min(worst,b-U0[N])
                    certs.write(bytes([k])+buf)
                    break
            else:
                hist[2]+=1
                left.write(key+b'\n')
                certs.write(b'\x00')
    return f.stem,len(keys),hist,worst,time.monotonic()-start
def run(workers):
    HI.mkdir(exist_ok=True)
    setup()
    begin=time.monotonic()
    print('input total degree5 extra6 open worst_margin cpu_s elapsed_s sha256',flush=True)
    with mp.Pool(workers) as pool:
        for d in range(6):
            for family in ['hist','extra-hist']:
                fn=SRCROOT/(name(family,d)+'.g6')
                hist=np.zeros(3,dtype=int);worst=Q(1);cpu=0.;seen=0
                todo=list(jobs(family,d))
                for i,(tag,n,h,w,t) in enumerate(pool.imap_unordered(work,todo)):
                    assert tag==fn.stem and n==sum(h)
                    hist+=h;worst=min(worst,w);cpu+=t;seen+=n
                    if i%20==19:
                        print('progress',tag,seen,*hist,round(time.monotonic()-begin,1),flush=True)
                assert seen*28==fn.stat().st_size
                print(fn.stem,seen,*hist,f'{float(worst):.8g}',f'{cpu:.2f}',f'{time.monotonic()-begin:.1f}',hashlib.sha256(fn.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__': run(int(sys.argv[1]))
