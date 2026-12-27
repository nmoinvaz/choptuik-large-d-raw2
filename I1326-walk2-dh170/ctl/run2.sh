#!/bin/bash
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
mkdir -p ctl/t6b && cd ctl/t6b
S=/home/nathan/Source/out-1326walk2/st
L=$S/x7_D12.7_M89_N5x36+74_1.3_0.0389_n1.npz,$S/x7_D13.2_M89_N4x36+71_1.3_0.0452_n1.npz,$S/x7_D13.7_M89_N4x36+67_1.3_0.0519_n1.npz,$S/x7_D14.25_M81_N4x36+64_1.3_0.0598_n1.npz,$S/x7_D15_M73_N3x32+64_1.3_0.0714_n1.npz,$S/x7_D16_M73_N3x32+64_1.3_0.0885_n1.npz
date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $L 12.2 89:5x36+78:1.3:auto --exact --it=20 --out=c7_t6b
echo "exit $?"; date -u '+end %F %T'
