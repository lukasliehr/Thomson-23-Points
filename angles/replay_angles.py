"""Each job proves one complete closed family of face boxes."""
import json,sys,multiprocessing as mp
from pathlib import Path
import anglecheck
def job(pair):
    name,index=pair
    anglecheck.proof(json.loads(Path(name).read_text()),index)
    return 1
if __name__=='__main__':
    tasks=[(name,i) for name in sys.argv[2:] for i in range(len(json.loads(Path(name).read_text())['floors']))]
    with mp.get_context('fork').Pool(int(sys.argv[1])) as pool:
        count=sum(pool.imap(job,tasks))
    print('PASS all',count,'face tests in',sys.argv[2:],flush=True)
