#!/bin/bash
# the missing-input rows, with their files staged beside a throwaway tree; one line of raw.tsv each
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
S=/home/nathan/Source/out-checks3/stage; R=$S/choptuik-large-d-raw; R2=$S/choptuik-large-d-raw2; T=$S/tree
P=/home/nathan/Source/out-checks2/venv/bin/python
OUT=$S/raw.tsv; : > $OUT
one(){ # tag cwd command...
  local tag=$1 d=$2; shift 2
  local t0=$(date +%s)
  (cd "$T/$d" && ulimit -v 2000000 && nice -n 19 timeout 900 "$@") > "$S/logs/$tag.log" 2>&1
  printf '%s\t%s\t%s\t%s\t%s\n' "$tag" "$?" "$(($(date +%s)-t0))" "$d" "$(tail -1 "$S/logs/$tag.log" | cut -c1-250)" >> $OUT
}
one raw_sources hp $P raw_sources.py check --raw=/home/nathan/Source/choptuik-large-d-raw
one join2 solver/factored_s env HOME=$S/home $P join2_band.py --selftest
one far_inverse solver/inner_conv $P -c "import sys; sys.path[:0]=['.']; import far_inverse as f; sys.exit(1 if f.check(None, states='$R/I89-low-dh370/states/') else 0)"
one far_weighted solver/inner_conv $P far_weighted.py check --state=$R/I89-low-dh370/states/u_13_90_100.npz
one far_weighted_whole solver/inner_conv env I89_STATES=$R/I89-low-dh370/states I89_STATE=$R/I89-low-dh370/states/u_13_90_100.npz $P far_weighted_whole.py check
one mode_finite_dd solver/inner_conv env HOME=$S/home $P mode_finite_dd.py check
one nk_second solver/inner_conv $P nk_box_second_table.py --parts=$R/I361-361d200/centre_hi.json.gz:$R/I361-361d200/box3:3 --start=21/5000 --out=data/nk_box_second_wide.csv --check
one complex_amp_jac solver/inner_stokes $P complex_amp_jac.py check
one part2 solver/lowd_law env LOWD_TABLE=$R/I1200-sprite/results/delta_table.csv $P part2.py selftest
one mode_reaction solver/newmath $P mode_reaction.py check --states=$S/fin/states
one mode_tones solver/newmath $P mode_tones_finite.py check --states=$S/fin/states_inf
one why_two solver/newmath $P why_two.py check --in=$R2/I1335-oldpuzzle-mm5/in --d5=$R2/I1332-horizon/st --mid=$R/I1231-macm3/inputs
one b3_chain solver/proof $P b3_chain_check.py check --raw=$R
one j1_h2 solver/proof $P j1_h2_M3.py check --raw=$R
one j1_h2_M1 solver/proof $P j1_h2_M3.py check --M=1 --raw=$R
one j1_h2_M3 solver/proof $P j1_h2_M3.py check --M=3 --raw=$R
one j1_h2_path solver/proof $P j1_h2_path_M3.py check --raw=$R
one start_cover solver/proof $P start_cover_lemmas_M.py check --raw=$R
one thm_A solver/proof $P theorem_A_sets_M.py --selftest --M=5 --raw=$R
echo "raw exit done $(date -u '+%Y-%m-%d %H:%M')" >> $OUT
