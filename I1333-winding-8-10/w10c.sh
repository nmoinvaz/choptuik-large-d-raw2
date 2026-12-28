#!/bin/bash
# solution 10 at a third block: at (130, 41) its nearest opposite-parity rate is not resolved, so (150, 47) has no second block beside it
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1; PY=$HOME/Source/venv-1336dd/bin/python; O=$HOME/Source/out-wind810; cd $HOME/Worktrees/choptuik-large-d/rv-wave || exit 1; o=$O/spec/s10; mkdir -p $o
nice -n 10 $PY solver/inner_conv/mode_field.py spectrum $O/n10.txt --J=165 --M=51 --out=$o --line=-4.1 --top=1.08 --procs=2 > $o/spectrum_J165_M51.log 2>&1; echo "spectrum 10 165 51 rc $? $(date -u +%H:%M)" > $O/end165
nice -n 10 $PY solver/newmath/winding_pitchfork.py multiplicity $O/n10.txt --J=165 --M=51 --list=$o/spectrum_J165_M51.json --csv=$O/mult/mult_10_165.csv > $O/mult/n10_J165.log 2>&1; echo "multiplicity 10 165 51 rc $? $(date -u +%H:%M)" >> $O/end165; echo end > $O/endall165
