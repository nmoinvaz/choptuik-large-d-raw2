#!/bin/bash
# the raw files the missing-input rows read, fetched by object id and written beside a throwaway tree
S=/home/nathan/Source/out-checks3/stage
get(){ # clone dest paths...
  local c=$1 d=$2; shift 2
  git -C "$c" ls-tree -r origin/main -- "$@" > "$S/list.txt" || return 1
  awk '{print $3}' "$S/list.txt" | timeout 900 git -C "$c" -c fetch.negotiationAlgorithm=noop fetch -q origin --no-tags --no-write-fetch-head --recurse-submodules=no --filter=blob:none --stdin || return 1
  while IFS=$'\t' read -r meta path; do
    set -- $meta; mkdir -p "$d/$(dirname "$path")"; git -C "$c" show "$3" > "$d/$path" || return 1
  done < "$S/list.txt"
  echo "$(wc -l < "$S/list.txt") files from $c"
}
get /home/nathan/Source/choptuik-large-d-raw $S/choptuik-large-d-raw INDEX.md \
  I1098-mac-a/ladder_records/D300 I89-low-dh370/states I1326-ninth-mm5/newton/nodes/s3b/s3_D24.4812_M33_J160_a0.08.txt \
  I361-361d200/centre_hi.json.gz I361-361d200/box3 I363-r12-sprite/R5K4 I1200-sprite/results/delta_table.csv \
  I1326-ninth-mm5/newton/nodes/s2 I364-b7m3-cx-sprite I364-b7m3-rev-sprite I364-j1-sprite I364-j1close3-sprite \
  I364-jarc-sprite I364-sprite I38-macm3/lemma6b1_runs_M5_cert I360-win2/m7_cert015/cover/lemma6b1_runs_M7_cert015 \
  I1231-macm3/inputs/lowDv_D3.7500_M80.npz
echo "stage exit $?"
