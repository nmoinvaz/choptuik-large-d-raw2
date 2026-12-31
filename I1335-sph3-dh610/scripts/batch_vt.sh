#!/bin/bash
# vector and test rates on solution 3 at D 4.1 and 4.55, x_min 0.0025
. /home/nathan/Source/out-sph3b/scripts/env.sh
B=$S/r3/bg
for L in 2 3 4; do for T in vector test; do
  /home/nathan/Source/out-sph3b/scripts/run_vt.sh r3 $B/D4.1_nt2048/pol_4.1_nq2400.npz D4.1x0.0025 $T $L --xmin=0.0025
  /home/nathan/Source/out-sph3b/scripts/run_vt.sh r3 $B/D4.55/f96_4.55_nq2400.npz D4.55x0.0025 $T $L --xmin=0.0025
done; done
/home/nathan/Source/out-sph3b/scripts/run_vt.sh r3 $B/D4.1_nt2048/pol_4.1_nq2400.npz D4.1x0.0025 test 16 --xmin=0.0025
echo "exit 0" > $S/r3/v/batch_done.txt
