"""Pay the remaining anonymous face margin everywhere."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import anglecheck
data=json.loads(Path(__file__).resolve().parents[1].joinpath("peak.json").read_text())
assert data["degrees"]==[0]
data["floors"][0]+=20_000_000
anglecheck.proof(data,0)
print("PASS additional face gain 0.000020")
