cd ~/wfincount
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
O=$HOME/outfincount/I1326-finite-modes; P="nice -n 10 $HOME/venv/bin/python solver/inner_conv/mode_finite.py"
( ulimit -v 5500000; $P continue $HOME/infincount/s3_D63.8031_M33_J130_a0.08.txt --J=60 --steps=63 --out=$O/states > $HOME/outfincount/cont63.log 2>&1 )
S=$O/states/s3_D63_M33_J60_a0.08.txt
$P spectrum $S --J=60 --M=33 --frac=0.85 --tag=A --walk=0.25,0.125 --out=$O/sol3 > $O/logs/s3_D63_A.log 2>&1
$P spectrum $S --J=60 --M=29 --frac=0.7 --tag=B --walk=0.25 --out=$O/sol3 > $O/logs/s3_D63_B.log 2>&1
( ulimit -v 5500000; $P continue $HOME/infincount/s2_D50_M33_J130_a0.08.txt --J=60 --steps=55 --out=$O/states > $HOME/outfincount/cont55.log 2>&1 )
S=$O/states/s2_D55_M33_J60_a0.08.txt
$P spectrum $S --J=60 --M=33 --frac=0.85 --tag=A --walk=0.25,0.125 --out=$O/sol2 > $O/logs/s2_D55_A.log 2>&1
$P spectrum $S --J=60 --M=29 --frac=0.7 --tag=B --walk=0.25 --out=$O/sol2 > $O/logs/s2_D55_B.log 2>&1
