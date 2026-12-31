#!/bin/sh
# chain.sh THREADS NAME=D:FROM,FROM,...: predict D by 1/D from walk/M96, solve it in NAME/, record it if it passes
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
for job in "$@"; do
    dir=${job%%=*} rest=${job#*=}
    D=${rest%%:*} from=${rest#*:}
    mkdir "$dir" || exit 2
    case $from in */*) set -- $(echo "$from" | tr "," " ") ;; *) set -- $(echo "$from" | tr "," " " | sed "s|\([0-9.]*\)|walk/M96/\1.rts|g") ;; esac
    nice -n 10 ./rtl10 predict "$dir/start_$D.rts" "$@" --to="$D" --by=1/D > "$dir/predict.log" 2>&1 || exit 1
    opts="--kc=192 --ks=320 --weak=224 --iter=20 --noise=1e-12,1e-15,1e-17,1e-19,1e-22,1e-24 --tau_c=1e-9 --pass=1e-6 --tol=1e-6 --full=1 --curve=1e-8"
    echo "./rtl10 newton $dir/start_$D.rts $dir/$D.rts $opts" > "$dir/$D.cmd"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$dir/start_$D.rts" "$dir/$D.rts" $opts > "$dir/$D.log" 2>&1
    echo "$dir D $D newton exit $? $(date -u '+%H:%M')"
    /Users/nathan/Source/venv-1336dd/bin/python adopt2.py "$D" "$dir"
done
echo CHAIN DONE
