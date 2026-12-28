cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
ulimit -v 5500000
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
sh $HOME/outfincount/chain4.sh
for D in 55.0142 191.7 740.242 2934.83; do $P batch $HOME/infincount $O --solutions=4 --JA=100 --MA=21 --JB=100 --MB=25 --noC --walkA=0.25 --only=$D >> $HOME/outfincount/batch4.log 2>&1; done
for D in 55.1767 256.97 556.343 2174.46; do $P batch $HOME/infincount $O --solutions=5 --JA=100 --MA=21 --JB=100 --MB=25 --noC --walkA=0.25 --only=$D >> $HOME/outfincount/batch5.log 2>&1; done
