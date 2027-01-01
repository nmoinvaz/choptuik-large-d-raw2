#!/bin/bash
# publish.sh MESSAGE: copy the outputs into the raw-data worktree, commit and push.
set -eu
out=/Users/nathan/Source/out-s5walk
raw=/Users/nathan/Worktrees/choptuik-large-d-raw2/s5walk
dst=$raw/I1326-s5walk-mm5
mkdir -p "$dst/probe"
cp "$out/in/raw_README.md" "$dst/README.md"
cp "$out/forecast.md" "$out"/*.sh "$out"/*.py "$dst/"
cp "$out"/probe/*.py "$out"/probe/*.sh "$dst/probe/"
for f in "$out"/*.out "$out"/*.txt "$out"/probe/*.txt; do
    [ -f "$f" ] && cp "$f" "$dst/"
done
for d in exact fast meet r2 r3 down down2 down3 down4 down4/void53 down5 m64 m96 test575 exact2 down6 down7 t535 t535b t535c t535d pool poolc2 svals newt starts d8 mm/run mm/run_mixed mm/run_noprior mm/try why mm/run/nofast walk/M128 walk/nodes128 walk/M192 walk/nodes192 nodes m192 controls; do
    [ -d "$out/$d" ] || continue
    mkdir -p "$dst/$d"
    for f in "$out/$d"/*.rts "$out/$d"/*.log "$out/$d"/*.jsonl "$out/$d"/*.out "$out/$d"/*.txt; do
        [ -f "$f" ] && cp "$f" "$dst/$d/"
    done
done
# the build copies and target folders of mm stay out
for d in mm why mm/run/nofast mm/run/fast mm/run/exact mm/run/rtl10 mm/run_mixed/fast mm/run_mixed/exact mm/run_noprior/fast; do
    [ -d "$out/$d" ] || continue
    mkdir -p "$dst/$d"
    for f in "$out/$d"/*.sh "$out/$d"/*.py "$out/$d"/*.diff "$out/$d"/*.log "$out/$d"/*.out "$out/$d"/*.rts "$out/$d"/*.resid "$out/$d"/*.svals "$out/$d"/*.time "$out/$d"/*.txt; do
        [ -f "$f" ] && cp "$f" "$dst/$d/"
    done
done
cp "$out"/d8/*.sh "$dst/d8/"
cd "$raw"
python3 make_index.py
git add I1326-s5walk-mm5 INDEX.md
git commit -q -m "I1326-s5walk-mm5: $1"
git pull --rebase -q
git push -q origin HEAD:main
git log --oneline -1
