#!/bin/zsh
# a second node map and size at D = 10, 8, 5 (l = 2, even class)
cd ~/wgridmodes; export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
L=$HOME/outgridmodes/I1335-grid/logs; P=solver/inner_conv/mode_scalar_grid.py; S=$HOME/ingrid; SH='0.5;-0.1+0.5j;-0.3+1.2j'
rb() { f=$1; D=$2; Nx=$3; M=$4; B=$5; ( ulimit -v 5000000; nice -n 10 ~/venv/bin/python -I $P modes 2 $S/$f --Nx=$Nx --M=$M --beta=$B --dNx=2 --dM=4 --parity=even --shifts="$SH" --nev=20 --csv=$L/beta_check.csv ) > $L/modes_2_D${D}_beta${B}.log 2>&1; echo "modes 2 D $D beta $B (Nx $Nx M $M, even) exit $?" >> $L/exit.log; }
rb up_D10.0000.npz 10 22 20 0.4
rb lift1231_D8.0000_M96.npz 8 22 20 0.4
rb lift1231_D5.0000_M96.npz 5 24 28 0.2
