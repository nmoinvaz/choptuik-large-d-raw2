cd ~/Source/out-farcertfix/inner_conv; P=~/Source/venv-1326n/bin/python; export OPENBLAS_NUM_THREADS=2
one() { c=$1; J=$2; nice -n 10 $P far_weighted_cert.py all --center=../$c --fields=../f$J.pkl --Kdir=.. --out=../new$J.json --nocompare=1 > ../new$J.log 2>&1; echo "all $J rc $?"; }
one c70_57_70_100.npz 70 & one c90_73_90_100.npz 90 & wait; date -u +%H:%M:%S
