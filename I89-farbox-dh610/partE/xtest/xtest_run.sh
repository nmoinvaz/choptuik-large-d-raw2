#!/bin/bash
# xtest_run.sh REPO WORKDIR LABEL PYTHON: the small node on this machine (inputs in WORKDIR/in), then its time
set -e
repo=$1; wd=$2; label=$3; py=$4
mkdir -p "$wd/out"
"$py" "$(dirname "$0")/xtest_spec.py" "$wd" "$label"
/usr/bin/time -v nice -n 5 "$py" "$repo/solver/inner_conv/far_box_job.py" run --spec="$wd/spec_$label.json" --out="$wd/out/node_$label.json" --tmp="$wd/out/tmp_$label" > "$wd/out/run_$label.log" 2> "$wd/out/time_$label.log"
echo "run $label rc $?" >> "$wd/out/run_$label.log"
