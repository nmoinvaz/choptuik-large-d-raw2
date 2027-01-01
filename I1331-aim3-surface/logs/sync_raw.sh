#!/bin/bash
# sync_raw.sh: copy this task's outputs into its folder of choptuik-large-d-raw2's worktree (the DDFlow caches stay behind)
set -e
cd /c/Users/nathan/Source/out-aim3
D=/c/Users/nathan/Worktrees/choptuik-large-d-raw2/I1331-aim3-surface/I1331-aim3-surface
mkdir -p "$D/refs" "$D/cone" "$D/known" "$D/scan" "$D/void" "$D/runs" "$D/runs_f64" "$D/runs_f64_m12" "$D/logs"
cp refs/*.npz refs/*.log "$D/refs/"
cp cone/*.txt cone/*.npz "$D/cone/"
cp -r known/. "$D/known/"; rm -rf "$D/known/cache"
cp scan/*.csv "$D/scan/"
for r in r1 r1_f64 r2_f64 r3 r3_f64; do [ -d $r ] && cp -r $r "$D/void/" && rm -rf "$D/void/$r/cache"; done
cp -r c1/. "$D/runs/"; rm -rf "$D/runs/cache"
cp -r c1_f64/. "$D/runs_f64/"
cp -r c2_f64/. "$D/runs_f64_m12/"
cp forecast.md VOID.txt *.py *.sh *_driver.log "$D/logs/"
mv "$D/logs/forecast.md" "$D/forecast.md"
