set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-ringend
cd /home/nathan/Source/out-ringstay/r1 || exit 2
/usr/bin/time -v nice -n 10 $O/target/release/rtshoot walk w_3.4685 $O/r1/walk_fine/D3.4675.rts $O/in/D3.46689453125.rts --to=3.4685 --step=0.001 --max_step=0.001 --min_step=0.0003 --kc=80 --ks=80 > w_3.4685.log 2> w_3.4685.time
echo done $(date -u +%H:%M) >> chain.log
