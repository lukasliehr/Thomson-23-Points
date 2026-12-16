"""Recheck selected near-boundary records with a smaller adaptive slack. No coefficients change."""
from compare import *
check=ct.CDLL('./tight.so');ev=check.onbox
ev.argtypes=[ct.c_char_p,ct.c_void_p,ct.c_void_p,ct.c_void_p];ev.restype=ct.c_int
if __name__=='__main__':
 path=Path(__file__).resolve().parents[1]/'terminal/inner.xz'
 data=json.loads(lzma.decompress(path.read_bytes()))
 tasks=[z for *_,batch in schedule(data)for z in batch]
 for k in map(int,sys.argv[1:]):
    a,x=tasks[k];z=np.zeros(5)
    assert ev(line,a.ctypes.data,z.ctypes.data,x.ctypes.data) and z[0]>0
    print('PASS tight vector check',k,'excess',z[0],'boxes',int(z[2]+z[3]))
