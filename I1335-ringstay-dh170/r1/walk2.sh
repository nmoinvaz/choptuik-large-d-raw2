set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-ringend
cd /home/nathan/Source/out-ringstay/r1 || exit 2
/usr/bin/time -v nice -n 10 $O/target/release/rtshoot walk w_up $O/r1/walk_a/D3.475.rts $O/r1/walk_a/D3.4675.rts --to=3.49 --step=0.0075 --max_step=0.0075 --min_step=0.002 --kc=80 --ks=80 > w_up.log 2> w_up.time
echo done2 $(date -u +%H:%M) >> chain.log
