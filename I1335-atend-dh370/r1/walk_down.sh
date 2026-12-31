set -uo pipefail
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-atend
cd $O/r1 || exit 2
R="/usr/bin/time -v nice -n 10 $O/target/quick/rtshoot walk"
F="--kc=80 --ks=80"
$R w_dn $O/in/rts/D3.4675_3.4685.rts $O/in/rts/D3.4685_3.4685.rts --to=3.466 --step=0.0008 --max_step=0.0015 --min_step=0.00002 $F > w_dn_1.log 2> w_dn_1.time
echo done 3.466 $(date -u +%H:%M) >> chain.log
for t in 3.46268 3.4575 3.45; do
  $R w_dn --to=$t --step=0.0008 --max_step=0.0015 --min_step=0.00002 $F > w_dn_$t.log 2> w_dn_$t.time
  echo done $t $(date -u +%H:%M) >> chain.log
done
