#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/home/nathan/Source/out-checks2/venv/bin/python
T=/home/nathan/Worktrees/choptuik-large-d/checks3-run
S=/home/nathan/Source/out-checks3/stage
OUT=/home/nathan/Source/out-checks3/r4/verify.tsv
: > "$OUT"
one() { # cwd, script and arguments
  local dir=$1; shift
  local log=/home/nathan/Source/out-checks3/r4/verify.log
  (cd "$T/$dir" && timeout 900 nice -n 19 $P "$@") > "$log" 2>&1
  local rc=$?
  printf '%s\t%s\t%s\t%s\n' "$dir" "$*" "$rc" "$( { [ $rc != 0 ] && grep -m1 "FAIL\|fail\|: caught\|6 of 7" "$log" || grep -v "^ *$" "$log" | tail -1; } | tr "\t" " ")" >> "$OUT"
}
for m in "" --mutate=nudge; do one solver/proof b7_M3.py check --M=3 --adj=b7_M3_adj_M3_0.00855.json --box=b7_M3_box_M3.json $m; done
one solver/proof b7_M3.py check --M=3 --adj=b7_M3_adj_M3_rowswap.json --box=b7_M3_box_M3.json
one solver/proof route3_late.py --check $S/r3late/tables_K13_J800.json 0.3
for m in "" --mutate=absent; do one . hp/parts_quoted.py --selftest $m; done
for m in "" --mutate=drop; do one solver/matter plot_one_strength.py --check $m; done
for m in "" --mutate=drop; do one lean/review gen_react.py --check $m; done
for m in "" --mutate=digit; do one solver series_digits.py --check $m; done
for m in "" --mutate=widen; do one . hp/i1153/m_wall.py score --selftest $m; done
for m in "" --mutate=kappa; do one solver/inner_conv far_inverse.py check --states=$S/choptuik-large-d-raw/I89-low-dh370/states/ $m; done
A=solver/matter
for m in "" --mutate=cut; do one . $A/axi_converge.py - $A/data/axi_converge.csv --check --stored $m; done
for m in "" --mutate=sign --mutate=delta; do one . $A/axi_rates.py fit $A/data/axi_eps0.01_profile.csv $A/data/axi_eps0.01_rates.csv --check $m; done
for m in "" --mutate=swap --mutate=round; do one . $A/axi_thresholds.py table $A/data/axi_families_extrema.csv $A/data/axi_families_thresholds.csv --check $m; done
one . $A/axi_compare.py $A/data/axi_eps0.01_envelope.csv eps0.01_per60 0.01 $A/data/axi_compare.svg --check
git -C "$T" status --short | head -5 > /home/nathan/Source/out-checks3/r4/verify_status.txt
