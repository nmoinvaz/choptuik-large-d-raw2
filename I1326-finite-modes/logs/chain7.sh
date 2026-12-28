cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
ulimit -v 5500000
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
for D in 104.602 256.97 556.343 2174.46 300 55.1767; do $P batch $HOME/infincount $O --solutions=5 --JA=100 --MA=21 --JB=120 --MB=21 --fracB=0.85 --bigJ --noC --walkA=0.25,0.125 --only=$D >> $HOME/outfincount/batch5.log 2>&1; done
