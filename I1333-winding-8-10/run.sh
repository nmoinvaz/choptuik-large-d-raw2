#!/bin/bash
# solutions 8 to 10 at infinite D: better states, then the test field's spectrum on two blocks and the multiplicity of the shift of phi (#1333, WINDING_MODES.md 3.3)
set -e; cd ~/Worktrees/choptuik-large-d/rv-wave; git fetch -q origin +merge/limit-curve:refs/remotes/origin/merge/limit-curve; git checkout -q origin/merge/limit-curve; git log --oneline -1 | cat; set +e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LADDER_EXE=$HOME/Worktrees/choptuik-large-d/rv-i1336/solver/inner_conv/ladder/target/release/ladder LADDER_THREADS=4 PYTHONUNBUFFERED=1
PY=$HOME/Source/venv-1336dd/bin/python; O=$HOME/Source/out-wind810; mkdir -p $O/st $O/mult; cd solver/inner_conv
for s in 8 9 10; do cp $O/law_states/n$s.txt $O/st/s${s}_Dinf_M25.txt
  nice -n 10 $PY ladder_low.py refine $O/st $s $O/st/s${s}_Dinf_M25.txt:41:180 > $O/ref$s.log 2>&1; echo "ref A $s rc $? $(date -u +%H:%M)"
  A=$(ls $O/st/s${s}_Dinf_M41_J180_*.txt); nice -n 10 $PY ladder_low.py refine $O/st $s $A:57:220 >> $O/ref$s.log 2>&1; echo "ref B $s rc $?"; grep -h refined $O/ref$s.log
  cp $(ls $O/st/s${s}_Dinf_M57_J220_*.txt) $O/n$s.txt
  $PY ../newmath/winding_pitchfork.py periods $O/n$s.txt --solution=$s | tail -1; done
[ "$1" = states ] && exit
run() { s=$1; J=$2; M=$3; o=$O/spec/s$s; mkdir -p $o; b=$(date +%s); nice -n 10 $PY mode_field.py spectrum $O/n$s.txt --J=$J --M=$M --out=$o --line=-4.1 --top=1.08 --procs=2 > $o/spectrum_J${J}_M$M.log 2>&1; echo "spectrum $s $J $M rc $? $(($(date +%s) - b)) s: $(tail -n 2 $o/spectrum_J${J}_M$M.log | tr '\n' ' ')"
  nice -n 10 $PY ../newmath/winding_pitchfork.py multiplicity $O/n$s.txt --J=$J --M=$M --list=$o/spectrum_J${J}_M$M.json --csv=$O/mult/mult_${s}_$J.csv > $O/mult/n${s}_J$J.log 2>&1; echo "multiplicity $s $J $M rc $?: $(tail -n 1 $O/mult/n${s}_J$J.log)"; }
export -f run; export O PY; printf '%s\n' "8 110 37" "8 130 41" "9 120 41" "9 140 45" "10 130 41" "10 150 47" | xargs -P 3 -L 1 bash -c 'run $0 $1 $2'
echo "all done $(date -u +%H:%M)"
