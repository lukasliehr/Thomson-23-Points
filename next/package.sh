#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
common=(README.md DAY.md STRATEGY.md HULL.md REPLAY.md replay.log trial-replay.log check.sh geometry.py
 anchored/{check.sh,README.md,proof,separation} structure/{*.py,*.md,*.sh,certs}
 faces/{README.md,check.sh,cap.cpp,checkcap.py,checkstar.py,w810.json,upper9.json,upper10.json,shared.json}
 candidate/{*.py,*.xz,*.json,reference.txt,README.md,check.sh}
 maps/{README.md,angle_check.py,obstruction.py,replay.sh,min5.g6,tight.json,fa22t.json}
 references/study/{counts/ref,study/{graph.py,local.py,LOCAL.md},N23/{graph.json,reference.txt},inner/README.md,cross/README.md,geometry/README.md,degrees/README.md,separation/README.md,valence/README.md,zonal/{README.md,table.py},census/plantri58.tar.gz}
 census/{core.c,build.sh,run.sh,collect.py,degrees.csv,census.log}
 angles/{README.md,anglecheck.py,anon.json,peak.json,low.json,high.json,deg.json,replay_angles.py,d3}
 alternatives/{README.md,check.sh,verify.py,t520.json,f545.json,verified.log}
 distances/{*.md,*.sh,*.log,*.json,branch.cpp,path.cpp,strong.cpp,checkmix.py,checkring.py,opposite.py,scalars.py}
 endgame/{*.py,*.md,*.sh,*.log,*.json,candidate.xz} targets next)
tar --exclude='__pycache__' --exclude='*.pyc' --exclude='next/ws' --exclude='next/send' --transform='s|^|N23-progress/|' -cJf N23-progress.tar.xz "${common[@]}"
full=(README.md DAY.md STRATEGY.md HULL.md REPLAY.md replay.log trial-replay.log check.sh geometry.py replay-all.sh
 anchored structure faces candidate maps experiments targets census angles alternatives distances endgame next
 references/study/{counts/ref,study/{graph.py,local.py,LOCAL.md},N23,inner/README.md,cross/README.md,geometry/README.md,degrees/README.md,separation/README.md,valence/README.md,zonal/{README.md,fast16.cpp,minimum16.cpp,table.py},census/plantri58.tar.gz})
tar --exclude='__pycache__' --exclude='*.pyc' --exclude='next/ws' --exclude='next/send' --exclude='angles/exploration' --exclude='experiments/preliminary' --transform='s|^|N23-lab/|' -cJf N23-lab.tar.xz "${full[@]}"
sha256sum N23-progress.tar.xz N23-lab.tar.xz > N23-progress.sha256
