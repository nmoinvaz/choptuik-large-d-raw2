#!/bin/bash
# publish.sh MESSAGE: copy the outputs into the raw-data worktree, commit and push.
set -eu
out=/Users/nathan/Source/out-s5walk
raw=/Users/nathan/Worktrees/choptuik-large-d-raw2/s5walk
dst=$raw/I1326-s5walk-mm5
mkdir -p "$dst/probe"
cp "$out/in/raw_README.md" "$dst/README.md"
cp "$out/forecast.md" "$out"/*.sh "$out"/*.py "$dst/"
cp "$out"/probe/*.py "$out"/probe/*.txt "$dst/probe/"
for d in exact fast meet r2 r3 down down2 walk walk/M128 walk/nodes128 walk/M192 walk/nodes192 nodes m192 controls; do
    [ -d "$out/$d" ] || continue
    mkdir -p "$dst/$d"
    for f in "$out/$d"/*.rts "$out/$d"/*.log "$out/$d"/*.jsonl "$out/$d"/*.out "$out/$d"/*.txt; do
        [ -f "$f" ] && cp "$f" "$dst/$d/"
    done
done
cd "$raw"
python3 make_index.py
git add I1326-s5walk-mm5 INDEX.md
git commit -q -m "I1326-s5walk-mm5: $1"
git pull --rebase -q
git push -q origin HEAD:main
git log --oneline -1
