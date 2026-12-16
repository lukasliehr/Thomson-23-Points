from pathlib import Path
import numpy as np,json
import sys
a=np.load('share6_10.npz')
F=a['F'];H=a['H']
F[0]-=float(sys.argv[1])
H[0]+=.0000003
def out(v):return np.rint(v*10**12).astype('int64').tolist()
Path('../faces/shared.json').write_text(json.dumps(dict(F=out(F),H=out(H))))
