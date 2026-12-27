#!/bin/bash
# the four stored solves of the time and memory bar
O=/Users/nathan/Source/out-1336
S=$O/states
$O/acc.sh s3_D16 $S/s3_16.txt 14 cpp_dd dd
$O/acc.sh s7_D24 $S/s7_D24.txt 22 cpp_dd dd
$O/acc.sh s4_D12 $S/s4_D12_M57_J800.in 10 cpp_dd dd
$O/acc.sh s6_inf $S/s6_inf.txt 0 cpp_fx od
echo "done=1"
