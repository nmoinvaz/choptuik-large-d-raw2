cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
run() { f=$(ls $HOME/infincount/$2); ( ulimit -v 5500000; $P spectrum $f --J=$3 --M=$4 --frac=0.85 --tag=L$3x$4 --walk=0.25 --out=$O/sol$1 > $O/logs/s$1_$5_L$3x$4.log 2>&1 ); }
run 4 s4_D90.2901_M33_J170_a0.07.txt 100 21 D90.2901
run 4 s4_D90.2901_M33_J170_a0.07.txt 100 25 D90.2901
run 5 s5_D104.602_M41_J170_a0.065.txt 100 21 D104.602
run 5 s5_D104.602_M41_J170_a0.065.txt 120 21 D104.602
