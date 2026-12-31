#!/bin/bash
# from solver/newmath of the worktree; R is the raw folder's r2
R=${R:-/home/nathan/Source/raw2-sph2/I1335-sph2-dh170/r2}
PY=/home/nathan/Source/venv-1326s5/bin/python
$PY nonspherical_second.py collect nonspherical_second_rows.csv \
 scalar:D3.93125:$R/s39/sc_l2_x0004.csv scalar:D3.93125:$R/s39/sc_l3_x0016_checks.csv scalar:D3.93125:$R/s39/sc_l4_x0016_checks.csv \
 scalar:D4.13125:$R/s2h/sc_l2_x0016_checks.csv scalar:D4.13125:$R/s2g/sc_l3_x0016_d020.csv scalar:D4.13125:$R/s2g/sc_l4_x0016_d020.csv \
 scalar:D4.53125:$R/s5/sc_D4.53_l2.csv scalar:D4.53125:$R/s5c/sc_D4.53_l3.csv scalar:D4.53125:$R/s5/sc_D4.53_l4.csv \
 scalar:D4.73125:$R/s5c/sc_D4.73_l2.csv scalar:D4.73125:$R/s5/sc_D4.73_l3.csv scalar:D4.73125:$R/s5/sc_D4.73_l4.csv \
 scalar:D4.93125:$R/s5c/sc_D4.93_l2.csv scalar:D4.93125:$R/s5/sc_D4.93_l3.csv scalar:D4.93125:$R/s5/sc_D4.93_l4.csv \
 scalar:D5.03125:$R/s5c/sc_D5.03_l2.csv scalar:D5.03125:$R/s5/sc_D5.03_l3.csv scalar:D5.03125:$R/s5/sc_D5.03_l4.csv \
 scalar:D5.43125:$R/s5/sc_D5.43_l2.csv scalar:D5.73125:$R/s5/sc_D5.73_l2.csv \
 scalar:D5.93125:$R/s5/sc_D5.93_l2.csv scalar:D5.93125:$R/s5/sc_D5.93_l3.csv scalar:D5.93125:$R/s5/sc_D5.93_l4.csv \
 vector:D4.13125:$R/s2/vec_D4.13_l2.csv vector:D4.13125:$R/s2/vec_D4.13_l3.csv vector:D4.13125:$R/s2/vec_D4.13_l4.csv \
 test:D4.13125:$R/s2/tes_D4.13_l2.csv test:D4.13125:$R/s2/tes_D4.13_l3.csv test:D4.13125:$R/s2/tes_D4.13_l4.csv \
 vector:D4.53125:$R/s_D4.531250000000008/vec_D4.53_l2.csv vector:D4.53125:$R/s_D4.531250000000008/vec_D4.53_l3.csv vector:D4.53125:$R/s_D4.531250000000008/vec_D4.53_l4.csv \
 test:D4.53125:$R/s_D4.531250000000008/tes_D4.53_l2.csv test:D4.53125:$R/s_D4.531250000000008/tes_D4.53_l3.csv test:D4.53125:$R/s_D4.531250000000008/tes_D4.53_l4.csv \
 vector:D4.73125:$R/s_D4.731250000000007/vec_D4.73_l2.csv vector:D4.73125:$R/s_D4.731250000000007/vec_D4.73_l3.csv \
 test:D4.73125:$R/s_D4.731250000000007/tes_D4.73_l2.csv test:D4.73125:$R/s_D4.731250000000007/tes_D4.73_l3.csv \
 vector:D5.03125:$R/s_D5.031250000000006/vec_D5.03_l2.csv vector:D5.03125:$R/s_D5.031250000000006/vec_D5.03_l3.csv vector:D5.03125:$R/s_D5.031250000000006/vec_D5.03_l4.csv \
 test:D5.03125:$R/s_D5.031250000000006/tes_D5.03_l2.csv test:D5.03125:$R/s_D5.031250000000006/tes_D5.03_l3.csv test:D5.03125:$R/s_D5.031250000000006/tes_D5.03_l4.csv \
 vector:D5.93125:$R/s_D5.931250000000003/vec_D5.93_l2.csv vector:D5.93125:$R/s_D5.931250000000003/vec_D5.93_l3.csv vector:D5.93125:$R/s_D5.931250000000003/vec_D5.93_l4.csv \
 test:D5.93125:$R/s_D5.931250000000003/tes_D5.93_l2.csv test:D5.93125:$R/s_D5.931250000000003/tes_D5.93_l3.csv test:D5.93125:$R/s_D5.931250000000003/tes_D5.93_l4.csv || exit 1
$PY nonspherical_second.py verdict nonspherical_second_rows.csv --out=nonspherical_second_verdict.csv || exit 1
$PY nonspherical_second.py collect nonspherical_second_ladder.csv \
 scalar:D4.13125_x0.01:$R/s2/sc_D4.13_l2.csv scalar:D4.13125_x0.004:$R/s2g/sc_l2_x004_d020.csv scalar:D4.13125_x0.0016:$R/s2h/sc_l2_x0016_checks.csv \
 scalar:D4.13125_x0.01:$R/s2/sc_D4.13_l3.csv scalar:D4.13125_x0.0016:$R/s2g/sc_l3_x0016_d020.csv \
 scalar:D4.13125_x0.01:$R/s2/sc_D4.13_l4.csv scalar:D4.13125_x0.0016:$R/s2g/sc_l4_x0016_d020.csv \
 scalar:D3.93125_x0.0016:$R/s39/sc_l2_x0016.csv scalar:D3.93125_x0.0008:$R/s39/sc_l2_x0008.csv scalar:D3.93125_x0.0004:$R/s39/sc_l2_x0004.csv \
 scalar:D3.93125_x0.0016:$R/s39/sc_l3_x0016.csv scalar:D3.93125_x0.0008:$R/s39/sc_l3_x0008.csv scalar:D3.93125_x0.0004:$R/s39/sc_l3_x0004.csv
