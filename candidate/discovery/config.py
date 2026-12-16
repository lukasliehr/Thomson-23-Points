"""Gram boxes enclosing N23 candidate."""
from pathlib import Path
import os,json,itertools
from fractions import Fraction as Q
case=Path(__file__).resolve().parents[1]
meta=json.loads((case/'graph.json').read_text())
group=meta['automorphisms']
pairs=list(itertools.combinations(range(23),2))
orbit={tuple(e):k for k,o in enumerate(meta['pair_orbits']) for e in o['entries']}
