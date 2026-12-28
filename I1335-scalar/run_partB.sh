#!/bin/zsh
cd REPO/solver/inner_conv
O=$HOME/outscalar
run() { name=$1; shift; ( ulimit -v 5000000; nice -n 10 python3 mode_scalar.py "$@" > $O/$name.log 2>&1 ); echo "$name exit $? : mode_scalar.py $*" >> $O/partB_exit.log }
rm -f $O/partB_exit.log
run B_translation_10000_M21 translation 10000 --solution=second --states=$O/states2b --J=46 --M=21
run B_translation_10000_M25 translation 10000 --solution=second --states=$O/states3 --J=46 --M=25
run B_translation_2002_M21 translation 2002 --solution=second --states=$O/states2b --J=46 --M=21
run B_modes_3_10000 modes 3 10000 --solution=second --states=$O/states2b --csv=$O/B_3_10000.csv
run B_modes_4_10000 modes 4 10000 --solution=second --states=$O/states2b --csv=$O/B_4_10000.csv
run B_modes_2_2002 modes 2 2002 --solution=second --states=$O/states2b --csv=$O/B_2_2002.csv
run B_translation_10000_M29 translation 10000 --solution=second --states=$O/states3b --J=46 --M=29
