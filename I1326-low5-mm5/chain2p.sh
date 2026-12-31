#!/bin/sh
# chain2p.sh THREADS NAME=D:FROM,FROM,...: predict D by 1/D from the states FROM, solve to noise 1e-19 in NAME/a, then from
# there to 1e-24 in NAME/, and record it in walk/M96 if it passes
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
common="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --pass=1e-6 --tol=1e-6 --full=1"
for job in "$@"; do
    dir=${job%%=*} rest=${job#*=}
    D=${rest%%:*} from=${rest#*:}
    mkdir "$dir" "$dir/a" || exit 2
    nice -n 10 ./rtl10 predict "$dir/a/start_$D.rts" $(echo "$from" | tr ',' ' ') --to="$D" --by=1/D > "$dir/a/predict.log" 2>&1 || exit 1
    a="$common --iter=20 --noise=1e-12,1e-15,1e-17,1e-19 --curve=1e-8"
    echo "./rtl10 newton $dir/a/start_$D.rts $dir/a/$D.rts $a" > "$dir/a/$D.cmd"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$dir/a/start_$D.rts" "$dir/a/$D.rts" $a > "$dir/a/$D.log" 2>&1
    code=$?
    echo "$dir D $D to 1e-19: exit $code $(date -u '+%H:%M')"
    [ $code -eq 0 ] || continue
    b="$common --iter=20 --noise=1e-19,1e-22,1e-24 --curve=1e-14"
    echo "./rtl10 newton $dir/start_$D.rts $dir/$D.rts $b" > "$dir/$D.cmd"
    cp "$dir/a/$D.rts" "$dir/start_$D.rts"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$dir/start_$D.rts" "$dir/$D.rts" $b > "$dir/$D.log" 2>&1
    echo "$dir D $D to 1e-24: exit $? $(date -u '+%H:%M')"
    /Users/nathan/Source/venv-1336dd/bin/python adopt2.py "$D" "$dir"
done
echo CHAIN DONE
