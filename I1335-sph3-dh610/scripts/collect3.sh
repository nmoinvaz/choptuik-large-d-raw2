#!/bin/bash
# the rows, verdict and ladder tables of solution 3 (R3 = raw r3, RD = raw dh170 folder)
. /home/nathan/Source/out-sph3b/scripts/env.sh
R3=$S/r3; RD=$S/in/sph3; cd $W
OUT=${1:-$S/tables}; mkdir -p $OUT
$PY nonspherical_second.py collect $OUT/nonspherical_third_rows.csv \
  scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l2.csv scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l3.csv scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l4.csv \
  scalar:D4.55_x0.0008:$R3/s/sc_D4.55x0008_l2.csv scalar:D4.55_x0.0016:$RD/r2/s/sc_D4.55_l3.csv scalar:D4.55_x0.0008:$R3/s/sc_D4.55x0008_l4.csv \
  scalar:D5_x0.0016:$R3/s/sc_D5_l2.csv scalar:D5_x0.0016:$RD/r2/s/sc_D5_l3.csv scalar:D5_x0.0016:$RD/r2/s/sc_D5_l4.csv \
  scalar:D6_x0.0016:$RD/r2/s/sc_D6_l2.csv scalar:D6_x0.0016:$R3/s/sc_D6_l3.csv scalar:D6_x0.0016:$R3/s/sc_D6_l4.csv \
  vector:D4.1_x0.0025:$R3/v/vec_D4.1x0.0025b_l2.csv vector:D4.1_x0.0025:$R3/v/vec_D4.1x0.0025_l3.csv vector:D4.1_x0.0025:$R3/v/vec_D4.1x0.0025nmap400_l4.csv \
  test:D4.1_x0.0025:$R3/v/tes_D4.1x0.0025_l2.csv test:D4.1_x0.0025:$R3/v/tes_D4.1x0.0025_l3.csv test:D4.1_x0.0025:$R3/v/tes_D4.1x0.0025nmap400_l4.csv \
  test:D4.1_x0.0025:$R3/v/tes_D4.1x0.0025_l16.csv \
  test:D4.1_x0.0025:$R3/v/tes_D4.1x0.0025diss100_l32.csv test:D4.22_x0.0025:$R3/v/tes_D4.22x0.0025diss100nmap400_l4.csv test:D4.22_x0.0025:$R3/v/tes_D4.22x0.0025diss100nmap800_l8.csv test:D4.22_x0.0025:$R3/v/tes_D4.22x0.0025diss100nmap1600_l16.csv \
  vector:D4.55_x0.0025:$R3/v/vec_D4.55x0.0025_l2.csv vector:D4.55_x0.0025:$R3/v/vec_D4.55x0.0025_l3.csv vector:D4.55_x0.0025:$R3/v/vec_D4.55x0.0025diss100_l4.csv \
  test:D4.55_x0.0025:$R3/v/tes_D4.55x0.0025_l2.csv test:D4.55_x0.0025:$R3/v/tes_D4.55x0.0025_l3.csv test:D4.55_x0.0025:$R3/v/tes_D4.55x0.0025diss100_l4.csv || exit 1
$PY nonspherical_second.py verdict $OUT/nonspherical_third_rows.csv --out=$OUT/nonspherical_third_verdict.csv || exit 1
$PY nonspherical_second.py collect $OUT/nonspherical_third_ladder.csv \
  scalar:D4.1_x0.0016:$RD/r2/s/sc_D4.1nt1536_l2.csv scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l2.csv scalar:D4.1_x0.0005B28:$R3/s/sc_D4.1nt2048x0005B28_l2.csv \
  scalar:D4.1_x0.0016:$RD/r2/s/sc_D4.1nt1536_l3.csv scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l3.csv \
  scalar:D4.1_x0.0016:$RD/r2/s/sc_D4.1nt1536_l4.csv scalar:D4.1_x0.0005:$R3/s/sc_D4.1nt2048x0005_l4.csv scalar:D4.1_x0.0005B28:$R3/s/sc_D4.1nt2048x0005B28_l4.csv \
  scalar:D4.13125_x0.0016B28:$R3/s/sc_S2D4.13B28_l2.csv scalar:D4.13125_x0.0016B28:$R3/s/sc_S2D4.13B28_l4.csv \
  scalar:D4.55_x0.0016:$RD/r2/s/sc_D4.55_l2.csv scalar:D4.55_x0.0008:$R3/s/sc_D4.55x0008_l2.csv \
  scalar:D4.55_x0.0016:$RD/r2/s/sc_D4.55_l4.csv scalar:D4.55_x0.0008:$R3/s/sc_D4.55x0008_l4.csv
