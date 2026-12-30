# r1: pilot, D 4 solution 1 at M 16, D 8 solution 2 at M 24, D 3.5 solution 1 at M 24
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
B=rtshoot
$B regrid solver/rt/shoot/tests/d4_M32.rts r1/s1_D4_M16.rts --M=16; $B newton r1/s1_D4_M16.rts r1/s1_D4_M16n.rts
nice -n 10 $B modes r1/s1_D4_M16n.rts --box=1.1,2.5,-0.05,0.55
nice -n 10 $B modes r1/s1_D4_M16n.rts --box=0.05,1.1,-0.05,0.55
$B regrid I1328-modes-dh170/st/s2_D8_48.rts r1/s2_D8_M24.rts --M=24; $B newton r1/s2_D8_M24.rts r1/s2_D8_M24n.rts
nice -n 10 $B modes r1/s2_D8_M24n.rts --box=0.04,2.5,-0.05,0.55
$B regrid lowDmac15_D3.5000_M160_o96.rts r1/s1_D3.5_M24.rts --M=24; $B newton r1/s1_D3.5_M24.rts r1/s1_D3.5_M24n.rts
nice -n 10 $B modes r1/s1_D3.5_M24n.rts --box=1.1,2.5,-0.05,0.55
nice -n 10 $B modes r1/s1_D3.5_M24n.rts --box=0.05,1.1,-0.05,0.55
