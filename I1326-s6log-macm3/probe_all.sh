#!/bin/zsh
# the five cases, one after another
cd "${0:A:h}" || exit 1
s4=/Users/nathan/Source/out-1326s4low/states/s4_D12_M41_J600.txt
s5=$1/s5_D10_M65_J3230.txt
s6a=/Users/nathan/Source/out-1326six/states/s6_D12_M65_J2090_a0.075.txt
s6b=/Users/nathan/Source/out-1326six/states/s6_D11_M73_J2930_a0.075.txt
./probe.sh probe_s4_D12_N48 s4_D12_N48 $s4 12 41 48 3.881116833604 --newton=8
./probe.sh probe_s4_D12_N64 s4_D12_N64 $s4 12 41 64 3.881116833604 --svd --newton=8
./probe.sh probe_s5_D10_N64 s5_D10_N64 $s5 10 41 64 5.263023135955 --newton=8
./probe.sh probe_s6_D12_N64 s6_D12_N64 $s6a 12 41 64 4.839178841659 --svd --damped
./probe.sh probe_s6_D11_N64 s6_D11_N64 $s6b 11 41 64 5.316800077994 --damped
