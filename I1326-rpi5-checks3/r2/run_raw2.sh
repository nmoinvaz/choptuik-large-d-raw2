#!/bin/bash
# the seven rows that did not pass in raw.tsv, staged again; one line of raw2.tsv each
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/home/nathan/Source/out-checks3/stage; R=$S/choptuik-large-d-raw; R2=$S/choptuik-large-d-raw2; T=$S/tree
P=/home/nathan/Source/out-checks2/venv/bin/python
OUT=$S/raw2.tsv; : > $OUT
one(){ # tag cwd command...
  local tag=$1 d=$2; shift 2
  local t0=$(date +%s)
  (cd "$T/$d" && systemd-run --user --scope -q -p MemoryMax=2G -p MemorySwapMax=0 nice -n 19 timeout 900 "$@") > "$S/logs/$tag.log" 2>&1
  printf '%s\t%s\t%s\t%s\t%s\n' "$tag" "$?" "$(($(date +%s)-t0))" "$d" "$(tail -1 "$S/logs/$tag.log" | cut -c1-250)" >> $OUT
}
one raw_sources hp $P raw_sources.py check --raw=/home/nathan/Source/choptuik-large-d-raw --raw2=/home/nathan/Source/choptuik-large-d-raw2
one complex_amp_jac solver/inner_stokes $P complex_amp_jac.py check
one start_cover solver/proof $P start_cover_lemmas_M.py check --raw=$R
one thm_A solver/proof $P theorem_A_sets_M.py --selftest --M=5 --raw=$R
one mode_reaction solver/newmath $P mode_reaction.py check --states=$S/fin2/states
one mode_tones solver/newmath env HOME=$S/home $P mode_tones_finite.py check --states=$S/fin/states
one why_two solver/newmath $P why_two.py check --in=$R2/I1335-oldpuzzle-mm5/in --d5=$R2/I1332-horizon/st --mid=$R/I1231-macm3/inputs
echo "raw2 exit done $(date -u '+%Y-%m-%d %H:%M')" >> $OUT
