#!/bin/bash
# after the main batch: solution 8 again with the strip's edge at 1.05 omega; the first run had roots beside the edge at 1.08
$HOME/.local/bin/wait-arriba file --interval 60s --timeout 10h $HOME/Source/out-wind810/end || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1; PY=$HOME/Source/venv-1336dd/bin/python; O=$HOME/Source/out-wind810; cd $HOME/Worktrees/choptuik-large-d/rv-wave/solver/inner_conv || exit 1; o=$O/spec105/s8; mkdir -p $o
nice -n 10 $PY mode_field.py spectrum $O/n8.txt --J=130 --M=41 --out=$o --line=-4.1 --top=1.05 --procs=2 > $o/spectrum_J130_M41.log 2>&1; echo "spectrum 8 130 41 top 1.05 rc $? $(date -u +%H:%M)" > $O/end105
