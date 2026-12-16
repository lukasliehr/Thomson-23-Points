#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
base=(README.md DISK.md GLOBAL.md DAY.md STRATEGY.md HULL.md REPLAY.md replay.log trial-replay.log check.sh geometry.py reduction.sh parallel.sh package-disk.sh
 anchored/{check.sh,README.md,proof,separation} structure/{*.py,*.md,*.sh,certs}
 faces/{README.md,check.sh,cap.cpp,checkcap.py,checkstar.py,w810.json,upper9.json,upper10.json,shared.json}
 candidate/{*.py,*.xz,*.json,reference.txt,README.md,check.sh}
 maps/{README.md,angle_check.py,obstruction.py,replay.sh,min5.g6,tight.json,fa22t.json,probe.py,census.py}
 references/study/{counts/ref,study/{graph.py,local.py,LOCAL.md},N23/{graph.json,reference.txt},inner/README.md,cross/README.md,geometry/README.md,degrees/README.md,separation/README.md,valence/README.md,zonal/{README.md,table.py},census/plantri58.tar.gz}
 census/{core.c,build.sh,run.sh,collect.py,degrees.csv,census.log}
 angles/{README.md,anglecheck.py,anon.json,peak.json,low.json,high.json,deg.json,replay_angles.py,d3}
 alternatives/{README.md,check.sh,verify.py,t520.json,f545.json,verified.log}
 distances/{*.md,*.sh,*.log,*.json,branch.cpp,path.cpp,strong.cpp,checkmix.py,checkring.py,opposite.py,scalars.py}
 endgame/{*.py,*.md,*.sh,*.log,*.json,candidate.xz} targets next)
extra=(poles/{*.py,README.md,pole.json,check.log,check.sh,seven,search}
 universal/{README.md,*.py,*.sh,face.cpp,r1.json,r2.json,r3.json,replay.log,uncovered.csv}
 chamber charges/{README.md,charges.py,pressure.py,first.json,first?.log,open-first.g6,extended/README.md} regular
 link/{README.md,verify.cpp,box.hpp,verify.py,caps.py,cap_trees.py,caps.csv,conditional.csv,conditional,ceilings,replay.sh}
 stage3/{README.md,bands.sh,bulk-replay.sh,capped.c,census.py,compare.py,charts.py,domain.py,ledger,logs,remaining,proofs/open-base.g6,proofs/relabel.json}
 rapid/{*.py,*.hpp,*.sh,second.xz,audit.cpp,README.md,logs,trees,simple.xz,simple.g6,partial,partial.log,replay.log}
 residual/{logs,prove.py} terminal families crown paired toward beyond continuation disk-audit/timed)
tar --exclude='__pycache__' --exclude='*.pyc' --exclude='*/ws' --exclude='*/send' --exclude='*/check.????????' --exclude='*/run.????????' --exclude='*/directed.so' --exclude='*/cuts.so' --exclude='*/scalar.so' --exclude='*/pivot.so' --exclude='*/check.so' --transform='s|^|N23-disk/|' -I 'gzip -1' -cf N23-disk.tar.gz "${base[@]}" "${extra[@]}"
tar --transform='s|^|N23-open/|' -cJf N23-open.tar.xz DISK.md families/{open,README.md,TIES.md,NEAR.md,SECOND.md,filter.py,logs/{coverage,chart,near,hinges,flip,ties,strata,quotient,filter}} terminal/{remaining.json,CANDIDATE.md,proof.log} candidate/{reference.txt,graph.json}
sha256sum N23-disk.tar.gz N23-open.tar.xz >N23-disk.sha256
