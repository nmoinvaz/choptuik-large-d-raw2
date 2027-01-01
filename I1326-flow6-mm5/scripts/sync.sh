#!/bin/bash
# sync.sh MESSAGE: copy the run's files into the raw folder, commit and push
set -e
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
O=/Users/nathan/Source/out-flow6; R=$HOME/Worktrees/choptuik-large-d-raw2/flow6; D=$R/I1326-flow6-mm5
mkdir -p $D/walk $D/logs $D/sol $D/scripts $D/pilot/r1
cp $O/walk/*.log $O/walk/*.txt $O/walk/points.csv $D/walk/
cp $O/logs/*.log $D/logs/; cp $O/sol/s6_*.txt $D/sol/
cp $O/walk.py $O/accept.sh $O/lib.sh $O/coef.py $O/forecast.py $O/sync.sh $O/accept_low.sh $O/g3_5.sh $O/table.sh $D/scripts/
mkdir -p $D/diag $D/pilot $D/mem; cp $O/diag/*.sh $O/diag/*.log $D/diag/; cp $O/floor_*.log $O/pilot_*.log $D/pilot/; cp $O/mem_*.txt $D/mem/
mkdir -p $D/s4 $D/s4flow $D/ident $D/table_logs $D/void_D5_G1
cp $O/s4/logs/*.log $O/s4/sol/*.txt $D/s4/
cp -R /Users/nathan/Source/out-s4flow/. $D/s4flow/
cp $O/ident/probe.py $O/ident/ident.out $D/ident/
cp $O/merged/logs/*.log $D/table_logs/; cp $O/void_D5_G1/*.log $D/void_D5_G1/
cp $O/s4merge.sh $O/d5_moved.sh $O/accept_4.sh $D/scripts/
cp $O/forecast.md $O/*.out $D/; cp $O/r1/* $D/pilot/r1/
cd $R; python3 make_index.py >/dev/null
git add I1326-flow6-mm5 INDEX.md; git commit -qm "I1326-flow6-mm5: $1"; git pull -q --rebase origin main; git push -q origin HEAD:main
git rev-parse --short HEAD
