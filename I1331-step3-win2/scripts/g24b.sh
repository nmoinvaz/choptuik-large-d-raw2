# the degree-24 symmetry passes of solution 2 on 8192 cells, and solution 1's smallest image at 1e-13 (the rounding
# control of the linearity test); three processes, one thread each
W=D:/choptuik-large-d-raw2/I1331-step3-win2
R1=D:/choptuik-large-d-raw2/I1331-control-win2
cp -n $W/s2/ctrlpw_8192.npz $W/s2/in_8192.npz $W/s2g/
for n in T scale; do bash run.sh run_gauge_${n}_8192 $W/s2g/gauge_$n.npz 8192 $W/s2 $W/s2g & done
bash run_a.sh lin_r0_1e-13_4096 $W/s1a/basis_r0.npz 4096 $R1 $W/s1a 1.0e-13 &
wait
echo "g24b done $(date -u '+%H:%M')"
