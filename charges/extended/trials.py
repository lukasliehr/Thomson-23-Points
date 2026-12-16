from cert import *
keys=(B0/'next/queues/order23-through-six.g6').read_bytes().splitlines()
for name in sys.argv[1:]:
 d=np.load(name+'.npz')
 for n in [24,32]:
  line,w=cert(dict(x=d['x'],line=d['line']),n=n)
  assert len(w)==4763 and line==keys[int(name[1:])]
  ok,v=check(line,w)
  print(name,n,ok,v,flush=True)
  if ok:
   Path(name+'.bin').write_bytes(w.tobytes());break
  if v[1]<0:break
