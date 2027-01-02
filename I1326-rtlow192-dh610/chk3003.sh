# D 3.003 twice at 128 points: again from the walk's own state, and from the 192-point state cut down
cd ~/Source/out-rt192; F=target/quick/rtshoot; export RAYON_NUM_THREADS=5
$F regrid s2_D3.003_M192.rts s2_D3.003_c128.rts --M=128
for s in s2_D3.003_M128 s2_D3.003_c128; do echo "== $s $(date -u +%H:%M)"; nice -n 10 $F newton $s.rts ${s}_again.rts --jac=f64 2>&1 | tail -n 2 | cut -c1-330; done; echo "chk3003 end"
