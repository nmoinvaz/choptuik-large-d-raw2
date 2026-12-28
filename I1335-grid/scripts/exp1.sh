#!/bin/zsh
cd ~/wgridmodes
for cfg in "20,12,0" "20,12,9" "20,12,12" "20,20,6" "24,12,6"; do
  Nx=${cfg%%,*}; r=${cfg#*,}; M=${r%%,*}; K=${r#*,}
  echo "== Nx $Nx M $M herm $K"
  ( ulimit -v 5500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation ~/ingrid/up_D10.0000.npz --Nx=$Nx --M=$M --herm=$K ) 2>&1 | grep -v Warn | head -1 | cut -c1-420
done
