cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
for sd in "3 48.7989" "3 63.8031" "3 88.7629" "3 134.79" "3 234.315" "3 518.77" "3 2054.98" "2 63.9735" "2 96.8499" "2 167.939"; do set -- $sd
  a=$(ls $HOME/infincount/s$1_D$2_M25_J130_*.txt); b=$(ls $HOME/infincount/s$1_D$2_M33_J130_*.txt)
  $P spectrum $a --J=60 --M=21 --frac=0.8 --tag=S25 --out=$O/sol$1 > $O/logs/s$1_D$2_S25.log 2>&1
  $P spectrum $b --J=60 --M=21 --frac=0.8 --tag=S33 --out=$O/sol$1 > $O/logs/s$1_D$2_S33.log 2>&1
done
