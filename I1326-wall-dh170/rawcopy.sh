#!/bin/bash
# copies the run files of /home/nathan/Source/out-wall into the raw-data folder of the wall task
set -e
R=/home/nathan/Worktrees/choptuik-large-d-raw2/wall/I1326-wall-dh170
S=/home/nathan/Source/out-wall
mkdir -p "$R"
# every log, table and note; the states of the walks that reached the most; no .pre files, input copies or builds
rsync -a --prune-empty-dirs \
  --exclude='in*/' --exclude='*.pre' --exclude='prog_drop/' --exclude='t0/' --exclude='midcount_rates.csv' --exclude='README_raw.md' \
  --include='*/' --include='*.log' --include='*.out' --include='*.err' --include='*.csv' --include='*.md' --include='*.py' \
  --include='*.sh' --include='*.jsonl' --include='*.patch' \
  --include='walkA/**/*.txt' --include='walkF/**/*.txt' --include='walkG/**/*.txt' --include='walkH/**/*.txt' --include='walkI/**/*.txt' \
  --exclude='*' "$S"/ "$R"/
mkdir -p "$R"/oldwalls
du -sh "$R"
