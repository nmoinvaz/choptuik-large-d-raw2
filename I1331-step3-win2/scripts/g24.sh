# the two symmetry passes of solution 2 from shapes fitted to degree 24, one thread
W=D:/choptuik-large-d-raw2/I1331-step3-win2/s2g
C=D:/choptuik-large-d-raw2/I1331-step3-win2/s2
for n in T scale; do bash run.sh run_gauge_${n}_4096 $W/gauge_$n.npz 4096 $C $W; done
echo "g24 done $(date -u '+%H:%M')"
