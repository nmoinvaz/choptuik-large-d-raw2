#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
for cfg in "24,16,9" "24,16,12" "28,16,9" "28,24,12" "24,24,12"; do
  Nx=${cfg%%,*}; r=${cfg#*,}; M=${r%%,*}; K=${r#*,}
  echo "== Nx $Nx M $M herm $K"
  ( ulimit -v 5500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation ~/ingrid/up_D10.0000.npz --Nx=$Nx --M=$M --herm=$K ) 2>&1 | grep -v Warn | head -1 | cut -c1-420
done
