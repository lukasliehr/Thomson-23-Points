"""Rigorous N23 marked pair exclusion, adapted from the crossing bound."""
import json, sys
from pathlib import Path
import general as ck
from general import Q, test_box
from verify import display

def check(path, executable):
    target = Q(20393019067, 10**8)
    data = json.loads(Path(path).read_text())
    a, b = [Q(t,10000) for t in data["pair"]]
    print('Pair bound',a,b,'target',target,flush=True)
    assert 0 < a < b < 1 and data['mu']==0
    ck.BOX = {"D": (a,b), "X": (Q(-1),b), "Y": (Q(-1),b)}
    ck.PAIRS = {"D": 1, "X": 42, "Y": 210}
    ck.COUNTS = {"DXX": 21, "XXY": 420, "YYY": 1330}
    ck.MARK = {"A": "D", "B": "X"}
    ck.MARKED_ORDER = data['M']
    assert 1 <= ck.MARKED_ORDER <= 12
    if "segments" in data:
        from split import Split
        obj=Split(path)
    else: obj = ck.Four(path)
    bound = sum(ck.COUNTS[t]*v for t, v in obj.C.items())
    bound -= sum(2*z[0][0]+21*z[1][1] for z in obj.Z)
    print("Raw",display(bound),flush=True)
    for t,count in ck.COUNTS.items():
        loss,nodes=obj.segment_cost(t,executable) if "segments" in data else test_box(t,*obj.polynomial(t),executable)
        bound-=count*loss
        print(t,'nodes',nodes,'loss',display(count*loss),flush=True)
    print('Bound',display(bound),'margin',display(bound-target),flush=True)
    assert bound>target
    print('PASS pair excluded, margin in units of 1e-9 >=',int((bound-target)*10**9))

if __name__=='__main__':
    check(sys.argv[1],Path(sys.argv[2]).resolve())
