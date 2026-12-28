#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
st=$1; shift
for cfg in "$@"; do
  Nx=${cfg%%,*}; r=${cfg#*,}; M=${r%%,*}; K=${r#*,}
  echo "== $st Nx $Nx M $M herm $K"
  ( ulimit -v 5500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $st --Nx=$Nx --M=$M --herm=$K --beta=${BETA:-0} ) 2>&1 | grep -v Warn | head -1 | cut -c1-420
done
