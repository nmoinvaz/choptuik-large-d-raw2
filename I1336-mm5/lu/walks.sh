#!/bin/bash
# the winding counts of acceptance 4, one run after another, each on 4 worker processes
O=/Users/nathan/Source/out-1336/lu
P=/Users/nathan/Source/venv-1326k/bin/python
NEW=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv
OLD=$O/old_tree/solver/inner_conv
export PYTHONPATH=/Users/nathan/Source/out-1336/md-hclu-site
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1
mkdir -p "$O/res" "$O/logs"

walk() {                                                  # walk NAME CODE CENTER args...
  name=$1 code=$2 center=$3; shift 3
  (cd "$code" && /usr/bin/time -l nice -n 10 gtimeout 10800 $P mode_walk_dd.py "$O/centers/$center.json" --procs=4 "$@") > "$O/logs/$name.log" 2> "$O/logs/$name.time"
  rc=$?
  echo "exit=$rc $name $(date -u '+%H:%M:%S') $(awk '/ real /{printf "wall %.0f", $1} /maximum resident/{printf " rss %.0f MB", $1/1048576}' "$O/logs/$name.time") | $(tail -n 2 "$O/logs/$name.log" | tr '\n' ' ')"
}

S3="--J=30 --M=15 --right=1.2"
walk s3_claim2  $NEW s3 $S3 --claim=2 --out="$O/res/s3"
walk s3_claim3  $NEW s3 $S3 --claim=3 --out="$O/res/s3"
for m in scale coarse fill pivot; do
  walk s3_$m $NEW s3 $S3 --claim=2 --mutate=$m --out="$O/res/s3"
done

walk s2_new_claim5 $NEW s2 --J=60 --M=31 --claim=5 --out="$O/res/s2_new"
walk s2_old_claim5 $OLD s2 --J=60 --M=31 --claim=5 --out="$O/res/s2_old"

B="--J=96 --M=31"
walk s4_claim2 $NEW l4 $B --right=1.2 --claim=2 --out="$O/res/s4"
walk s4_claim9 $NEW l4 $B --claim=9 --out="$O/res/s4" --reuse="$O/res/s4/walk_J96_M31_re-0.1to1.2_left.jsonl"
echo "done=1"
