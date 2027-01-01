#!/bin/bash
# fm.sh TAG STATE N0ALT NNALT: modes of STATE and of its n0 and nn variants, then false_spectrum.py (count 2)
B=$HOME/Worktrees/choptuik-large-d/aim2p/solver/newmath/flow_cascade/target/release/flow_cascade
F=$HOME/Worktrees/choptuik-large-d/aim2p/solver/newmath/false_spectrum.py
P=/home/nathan/Source/venv-1236/bin/python
tag=$1; st=$2; n0=$3; nn=$4
mkdir -p walk/fm_$tag
[ -f walk/fm_$tag/a.txt.fr ] || $B solve $st walk/fm_$tag/a.txt n0=$n0 > walk/fm_$tag/a.log 2>&1 || exit 1
[ -f walk/fm_$tag/b.txt.fr ] || $B solve $st walk/fm_$tag/b.txt nn=$nn > walk/fm_$tag/b.log 2>&1 || exit 1
cp $st walk/fm_$tag/s.txt; cp $st.fr walk/fm_$tag/s.txt.fr
for x in s a b; do $B modes walk/fm_$tag/$x.txt walk/fm_$tag/$x.mono > walk/fm_$tag/$x.mlog 2>&1 || exit 1; done
$P $F walk/fm_$tag/s.mono walk/fm_$tag/a.mono walk/fm_$tag/b.mono --count=2 --csv=fm/walk_$tag.csv | tee fm/walk_$tag.txt
echo rc ${PIPESTATUS[0]}
