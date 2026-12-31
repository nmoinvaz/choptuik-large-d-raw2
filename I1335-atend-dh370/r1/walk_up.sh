set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-atend
cd $O/r1 || exit 2
/usr/bin/time -v nice -n 10 $O/target/quick/rtshoot walk w_up47 $O/in/rts/D3.4675_3.4685.rts $O/in/rts/D3.4685_3.4685.rts --to=3.47 --step=0.0005 --max_step=0.0015 --min_step=0.00002 --kc=80 --ks=80 > w_up47.log 2> w_up47.time
echo done 3.47 $(date -u +%H:%M) >> chain.log
