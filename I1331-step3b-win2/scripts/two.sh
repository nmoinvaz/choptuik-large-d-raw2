# usage: bash two.sh  (solution 2 at D 12: each mode alone on 4096 and 8192 cells, 4096 at 10x the amplitude, and the two
# controls on both grids; eps = 3e-8 / |F|)
B=D:/choptuik-1331control-out/step3b
R=D:/choptuik-1331control-out/step3/run_a.sh
C=$B/s2
for spec in m1:4.14e-9 m2:1.53e-9 m3:5.07e-10; do
  k=${spec%:*}; e=${spec#*:}
  bash $R ${k}_4096 $C/shape_$k.npz 4096 $C $C $e &
  bash $R ${k}_8192 $C/shape_$k.npz 8192 $C $C $e &
  bash $R ${k}10_4096 $C/shape_$k.npz 4096 $C $C ${e%e*}e$(( ${e#*e} + 1 )) &
done
for k in rate sign; do
  bash $R ${k}_4096 $C/shape_$k.npz 4096 $C $C 1.53e-9 &
done
wait
tail -n 1 $C/m*_4096.log $C/m*_8192.log $C/rate_4096.log $C/sign_4096.log | cut -c1-200
