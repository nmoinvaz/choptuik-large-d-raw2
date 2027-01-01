#!/bin/bash
cd ~/Worktrees/choptuik-large-d/lcert/solver/rt
PY=/home/nathan/Source/venv-exb/bin/python
O=/home/nathan/Source/out-lcert/r4
for v in "l280_per10 280" "l280_per20 280" "l280_per40 280" "l280_per80 280" "l280_ics25 280" "l280_rho1e-6 280" "l140_per10 140"; do
  set -- $v
  echo "== $1"; $PY l_cert.py table $O/$1.jsonl --groups $2 | grep -E '^(rho|largest|4 S|the product|K2)'
done
echo "== l280 at S = 5.199e5 per 40, L by group (worst 5)"; $PY l_cert.py table $O/l280_per40.jsonl | sort -t, -k2 -g -r | sed -n 1,5p
echo "== L(274) per 40"; $PY l_cert.py table $O/l280_per40.jsonl | grep '^274,'
echo "== L for groups 0 100 200 279"; $PY l_cert.py table $O/l280_per40.jsonl | grep -E '^(0|100|200|279),'
echo "== rho 3.162e-6"; grep -c 'ok False' $O/l280_per40_rho3e-6.log
echo "== sensitivity to the factor on the float 1/chi profile, per 10, groups 274 and 261 (group, L, r2/2rec, ok)"
for s in 0 1 2.5 3 5 10; do echo "ics $s: $(jq -r '[.group, (.L|tostring), (.ratio|tostring), (.ok|tostring)] | join(" ")' $O/c_ics_$s.jsonl | tr '\n' ';')"; done
echo "== L(274) and L(261) by step count"
for t in l280_per10 l280_per20 l280_per40 l280_per80; do echo "$t: $(jq -r 'select(.group==274 or .group==261) | "\(.group) \(.L)"' $O/$t.jsonl | tr '\n' ';')"; done
echo "== timings (seconds per group, mean, and max)"
for t in l280_per10 l280_per20 l280_per40 l280_per80 l140_per10; do echo "$t: $(jq -s '[.[].secs] | "mean \(add/length) max \(max)"' $O/$t.jsonl)"; done
