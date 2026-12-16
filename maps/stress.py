"""Extra finite-grid diagnostics. Only the exact checker supplies an exclusion."""
from fans import testfan
for idx,grids in [(130,[(11,47),(16,70)]),(486,[(12,55),(17,80)]),(1049,[(12,55),(17,80)])]:
    for ne,nn in grids:
        testfan('broad',ne,nn,6,1,idx)
