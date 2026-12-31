#!/bin/sh
# chain3.sh THREADS NAME=D:FROM,FROM,...: predict D by 1/D from the states FROM, solve to noise 1e-19 in NAME/a, then from there
# at 1e-24 in NAME/, and record it in walk/M96 if it passes. With one FROM it is a state at D already and only the second solve runs.
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
common="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1"
for job in "$@"; do
    dir=${job%%=*} rest=${job#*=}
    D=${rest%%:*} from=${rest#*:}
    mkdir "$dir" "$dir/a" || exit 2
    case $from in
    *,*)
        nice -n 10 ./rtl10 predict "$dir/a/start_$D.rts" $(echo "$from" | tr ',' ' ') --to="$D" --by=1/D > "$dir/a/predict.log" 2>&1 || exit 1
        a="$common --iter=12 --noise=1e-12,1e-15,1e-17,1e-19 --curve=1e-8 --fast=1"
        echo "./rtl10 newton $dir/a/start_$D.rts $dir/a/$D.rts $a" > "$dir/a/$D.cmd"
        nice -n 10 /usr/bin/time -l ./rtl10 newton "$dir/a/start_$D.rts" "$dir/a/$D.rts" $a > "$dir/a/$D.log" 2>&1
        code=$?
        echo "$dir D $D to 1e-19: exit $code $(date -u '+%H:%M')"
        [ $code -eq 0 ] || continue
        cp "$dir/a/$D.rts" "$dir/start_$D.rts" ;;
    *)
        cp "$from" "$dir/start_$D.rts" ;;
    esac
    b="$common --iter=6 --noise=1e-24 --curve=1e-14"
    echo "./rtl10 newton $dir/start_$D.rts $dir/$D.rts $b" > "$dir/$D.cmd"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$dir/start_$D.rts" "$dir/$D.rts" $b > "$dir/$D.log" 2>&1
    echo "$dir D $D at 1e-24: exit $? $(date -u '+%H:%M')"
    /Users/nathan/Source/venv-1336dd/bin/python adopt2.py "$D" "$dir"
done
echo CHAIN DONE
