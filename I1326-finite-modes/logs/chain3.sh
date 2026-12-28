cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
$P batch $HOME/infincount $O --solutions=5 --JA=80 --MA=29 --JB=100 --MB=21 --noC >> $HOME/outfincount/batch5.log 2>&1
$P batch $HOME/infincount $O --solutions=4 --JA=80 --MA=25 --JB=100 --MB=21 --noC >> $HOME/outfincount/batch4.log 2>&1
