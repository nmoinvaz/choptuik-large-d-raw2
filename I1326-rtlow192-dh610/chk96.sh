cd ~/Source/out-rt192; F=target/quick/rtshoot; export RAYON_NUM_THREADS=4
for d in 6.03125 6.43125; do for m in 64 96; do echo "== $d M $m"; $F regrid s2_D${d}_M48.rts s2_D${d}_g$m.rts --M=$m > /dev/null && nice -n 10 $F newton s2_D${d}_g$m.rts s2_D${d}_M$m.rts --jac=f64 2>&1 | tail -n 2 | cut -c1-240; done; done; echo "chk96 end"
