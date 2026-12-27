#!/bin/zsh
cd ~/wlogrev
S=solver/inner_conv/review_log_colloc.py
P="nice -n 10 $HOME/venv/bin/python -I $S"
I=$HOME/inlog
run() { out=$(eval "$@" 2>&1); rc=$?; echo "[$rc] $*"; echo "$out" | tail -${TAILN:-1} | cut -c1-200; }
(ulimit -v 4500000
run $P eqs
run $P eqs --mutate=e
run $P eqs --mutate=hprime
TAILN=7 run $P resid $I/*.npz --out=/tmp/resid_check.csv
cmp /tmp/resid_check.csv solver/inner_conv/data/review_log_colloc_resid.csv && echo "resid csv identical to the tracked one"
for m in tau hprime rho dim harm period e1 y2u; do run $P resid $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz --mutate=$m --tol=1e-9; done
TAILN=2 run $P faults $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz
run $P constraint $I/*.npz
run $P constraint $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz --mutate=k
run $P center $I/n4_D7.5_M73_N148_1.3_0.0108_n1.npz $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz
run $P center $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz --mutate=dim
TAILN=3 run $P ends $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz
TAILN=3 run $P ends $I/t4_D8.5_M65_N116_1.3_0.0206_n1.npz --mutate=flip
TAILN=3 run $P ends $I/b12_D12_M57_N76_1.3_0.08_1.npz
TAILN=4 run $P tails $I/n4_D7.5_M73_N148_1.3_0.0108_n1.npz --p=9.12
)
