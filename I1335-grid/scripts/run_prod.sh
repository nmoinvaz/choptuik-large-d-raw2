#!/bin/zsh
# l = 2 and 3 at the production sizes; one case at a time (memory); rows go to $RAW
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
L=$HOME/outgridmodes/I1335-grid/logs; RAW=$HOME/outgridmodes/I1335-grid/mode_scalar_grid_raw.csv; P=solver/inner_conv/mode_scalar_grid.py; S=$HOME/ingrid
runc() { l=$1; f=$2; D=$3; Nx=$4; M=$5; B=$6; sh=$7; ( ulimit -v 6200000; nice -n 10 ~/venv/bin/python -I $P modes $l $S/$f --Nx=$Nx --M=$M --beta=$B --dNx=2 --dM=4 --shifts="$sh" --nev=20 --csv=$RAW ) > $L/modes_${l}_D$D.log 2>&1; echo "modes $l D $D (Nx $Nx M $M beta $B) exit $?" >> $L/exit.log; }
S2='0.5;-0.1+0.5j;-0.3+1.2j'; S3='-0.5;-1+0.5j;-1+1.2j'
runc 2 up_D10.0000.npz 10 20 16 0.2 "$S2"
runc 2 lift1231_D8.0000_M96.npz 8 20 20 0.2 "$S2"
runc 2 lift1231_D6.0000_M96.npz 6 24 24 0.1 "$S2"
runc 2 lift1231_D5.0000_M96.npz 5 26 28 0.1 "$S2"
runc 2 d4hm_D4.0000_M96.npz 4 30 36 0.1 "$S2"
runc 3 up_D10.0000.npz 10 20 16 0.2 "$S3"
runc 3 lift1231_D8.0000_M96.npz 8 20 20 0.2 "$S3"
runc 3 lift1231_D6.0000_M96.npz 6 24 24 0.1 "$S3"
runc 3 lift1231_D5.0000_M96.npz 5 26 28 0.1 "$S3"
runc 3 d4hm_D4.0000_M96.npz 4 30 36 0.1 "$S3"
