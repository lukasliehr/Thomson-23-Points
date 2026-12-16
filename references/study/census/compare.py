"""Match histogram strata of the direct combined scan and the disjoint scans."""
import csv
from collections import Counter
import glob

def summed(paths):
    out=Counter()
    for path in paths:
        with open(path) as f:
            it=csv.reader(f)
            assert next(it)==['d','n4','edge44_mask','max_nont4','max_nont5','max_nont6','adjacent_2_at5','excluded','count']
            for row in it:
                out[tuple(map(int,row[:-1]))]+=int(row[-1])
    return out

assert __debug__
a=summed(glob.glob('histogram18-?.csv')+['histogram_extra.csv'])
b=summed(glob.glob('all18-?.csv'))
assert a==b
print('Matched',len(a),'full histogram cells accounting for',sum(a.values()),'graphs')
