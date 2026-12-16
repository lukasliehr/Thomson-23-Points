"""Conditional Delaunay degree-three restrictions for the 23-point sublevel."""
from pathlib import Path
import sys
import delaunay_geometry
from verify_degree import Valence,Q
if not __debug__: raise RuntimeError('Assertions must be enabled')
base=Path(__file__).resolve().parent
levels=delaunay_geometry.check()
assert levels[-1]==(810,560) and (795,522) in levels
w=Valence(base/'certs/vorH.json',(Q(811,1000),Q(565,1000),Q(795,1000)))
w.prove(Path(sys.argv[1]).resolve())
print('PASS Delaunay degree 3 implies .766 < M < .795, t_B < .522, .358 < t_AA < .521')
# The first witness gives t_B < .522, enough for this second pass.
# Switch the Python tensor degree and its C++ counterpart together.
from functools import partial
import check
check.dlim=28
check.tensor=partial(check.tensor,degree=28)
assert (793,517) in levels
w=Valence(base/'certs/vorJ28.json',(Q(810,1000),Q(540,1000),Q(793,1000)))
w.prove(Path(sys.argv[2]).resolve())
print('PASS Delaunay degree 3 implies .766 < M < .793, t_B < .517, .358 < t_AA < .516')
