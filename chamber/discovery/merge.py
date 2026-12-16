from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import *
def merge(name,out,k=2):
 data=json.load(open(name+'.json'))
 vals={}
 for i in range(k):
    vals.update(json.load(lzma.open(name+'_'+str(i)+'.xz')))
 data['squares']=[vals[str(i)] for i in range(len(vals))]
 with lzma.open(out,'wt') as f:json.dump(data,f,separators=(',',':'))
if __name__=='__main__':merge(sys.argv[1],sys.argv[2])
