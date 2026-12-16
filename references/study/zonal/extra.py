from pilot import *
jobs=[]
for d in [5,6,7,8,10]:
    for n,edits in [(16,['other',.47254,'base']),(17,[.30902,.25688,.56576,'base']),(18,[.45582,.20341,'base'])]:
        for edit in edits:
            jobs.append((n,*PARAMS[n],edit,None,0,d,19,5))
run(jobs,6)
