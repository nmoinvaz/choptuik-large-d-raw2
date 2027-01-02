# chk192.sh STATE...: solve each stored state again at 192 points
cd ~/Source/out-rt192; F=target/quick/rtshoot; export RAYON_NUM_THREADS=5
while [ ! -x $F ]; do wait-arriba log --existing --pattern "build done|error" --interval 10s --timeout 60m build.log > /dev/null || exit 1; break; done
for s in "$@"; do b=${s%_M128.rts}; echo "== $b $(date -u +%H:%M)"
  nice -n 10 $F regrid $s ${b}_g192.rts --M=192 && /usr/bin/time -f "%e s wall, %M kB" nice -n 10 $F newton ${b}_g192.rts ${b}_M192.rts --jac=f64 2>&1; echo "rc $?"; done
echo "checks end"
