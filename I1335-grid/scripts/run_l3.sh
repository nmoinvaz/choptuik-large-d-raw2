#!/bin/zsh
# l = 3 with the rows of every physical eigenvalue (--all), and a second node map at D = 6 for l = 2; one at a time
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
L=$HOME/outgridmodes/I1335-grid/logs; RAW=$HOME/outgridmodes/I1335-grid/mode_scalar_grid_raw3.csv; P=solver/inner_conv/mode_scalar_grid.py; S=$HOME/ingrid
runc() { l=$1; f=$2; D=$3; Nx=$4; M=$5; B=$6; sh=$7; tag=$8; ( ulimit -v 6000000; nice -n 10 ~/venv/bin/python -I $P modes $l $S/$f --Nx=$Nx --M=$M --beta=$B --dNx=2 --dM=4 --shifts="$sh" --nev=20 --all=1 --show=5 --stab=1e-2 --csv=$RAW ) > $L/modes_${l}_D${D}${tag}.log 2>&1; echo "modes $l D $D$tag (Nx $Nx M $M beta $B) exit $?" >> $L/exit.log; }
S3='-0.5;-1+0.5j;-1+1.2j'
runc 3 up_D10.0000.npz 10 20 16 0.2 "$S3" _all
runc 3 lift1231_D8.0000_M96.npz 8 20 20 0.2 "$S3" _all
runc 3 lift1231_D6.0000_M96.npz 6 24 24 0.1 "$S3" _all
runc 3 lift1231_D5.0000_M96.npz 5 26 28 0.1 "$S3" _all
( ulimit -v 6000000; nice -n 10 ~/venv/bin/python -I $P modes 2 $S/lift1231_D6.0000_M96.npz --Nx=20 --M=20 --beta=0.3 --dNx=2 --dM=4 --shifts='0.5;-0.1+0.5j' --nev=20 --stab=2e-3 --csv=$L/beta03_D6.csv ) > $L/modes_2_D6_beta03.log 2>&1; echo "modes 2 D 6 beta 0.3 (Nx 20 M 20) exit $?" >> $L/exit.log
