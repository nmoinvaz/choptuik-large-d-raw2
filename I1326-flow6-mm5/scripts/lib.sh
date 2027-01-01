# grids of the runs; sourced
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/Users/nathan/Source/out-flow6
P=$O/bin/flow_period
G1="n0=20 nn=24 nf=18 k=50"; G2="n0=26 nn=30 nf=22 k=60"; G3="n0=28 nn=36 nf=26 k=64 pieces=24"
# run THREADS flow_period-args...
run() { local th=$1; shift; RAYON_NUM_THREADS=$th nice -n 10 "$P" "$@"; }
