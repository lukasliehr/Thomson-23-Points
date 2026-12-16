"""Check replay against the archived cases, allowing faster passes that leave a subset."""
from census import *
if __name__=='__main__':
 root=Path(sys.argv[1])
 for a,b,n in bands:
    print('checking band',a,b,flush=True)
    full,_=recount(a,b,n,False)
    with lzma.open(root/f'band{a}.xz','rt') as f:raw=json.load(f)
    # census.py already validated the fresh stage counts and membership.
    out=set(g for d in raw for g in d['final'])
    if not out<=full:
        (root/f'band{a}.extra.g6').write_text(''.join(v+'\n' for v in sorted(out-full)))
        raise RuntimeError(f'{len(out-full)} additional unverified graphs from this build')
    print('PASS',len(out),'records, covered by recorded final keys',flush=True)
