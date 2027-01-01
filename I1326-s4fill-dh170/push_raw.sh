#!/bin/bash
# push_raw.sh MSG: copy the solved states, logs and scripts of out-s4fill into the raw folder and push it (from the push worktree)
set -e
O=/home/nathan/Source/out-s4fill
R=/home/nathan/Source/choptuik-large-d-raw2-s4fill
F=$R/I1326-s4fill-dh170
for sol in 3 4 5; do
  [ -d $O/st/$sol ] || continue
  mkdir -p $F/s$sol
  for f in $O/st/$sol/*.rts; do
    b=$(basename $f .rts); case $b in pre_*) continue;; esac
    cp $f $F/s$sol/$b.rts; cp $O/st/$sol/$b.log $F/s$sol/$b.log
    [ -f $O/st/$sol/pre_$b.log ] && cp $O/st/$sol/pre_$b.log $F/s$sol/pre_$b.log
  done
  for d in $O/st/$sol/void_r*; do [ -d $d ] && { mkdir -p $F/void/s$sol; cp -r $d $F/void/s$sol/; }; done
done
[ -d $O/ctl ] && { mkdir -p $F/ctl; cp -r $O/ctl/. $F/ctl/; }
cp $O/forecast.md $O/drive.py $O/scan_start.py $O/queue.py $O/push_raw.sh $O/REPORT.md $O/relations_note.txt $F/ 2>/dev/null || true
for sol in 3 4 5; do [ -d $O/st/$sol/attempts ] && { mkdir -p $F/s$sol/attempts; cp -r $O/st/$sol/attempts/. $F/s$sol/attempts/; }; done
mkdir -p $F/logs; cp $O/logs/*.out $O/logs/queue_*.log $F/logs/ 2>/dev/null || true
for sol in 3 4 5; do for f in $O/st/$sol/*.rts.new; do [ -f $f ] && cp $f $F/s$sol/attempts/ 2>/dev/null; done; done
cp $O/logs/*.sh $F/logs/ 2>/dev/null || true
cp $O/fc/fc.txt $F/fc/ 2>/dev/null || true
cd $R
python3 make_index.py >/dev/null 2>&1
git add I1326-s4fill-dh170 INDEX.md
git commit -qm "I1326-s4fill-dh170: $1" || { echo nothing to commit; exit 0; }
git pull -q --rebase
git push -q origin HEAD:main
git log -1 --format='%h %s'
