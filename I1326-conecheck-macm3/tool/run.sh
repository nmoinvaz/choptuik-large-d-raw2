#!/bin/bash
# run.sh STAGE...: known control base:SOL:D check:SOL:D   (one solve at a time; a finished solve is not repeated)
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export PYTHONPATH=$HOME/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
PY=$HOME/Source/venv-1328s4/bin/python
C=$HOME/Worktrees/choptuik-large-d/conecheck/solver/inner_conv
O=$HOME/Source/out-conecheck
R=$O/r1; I=$O/in; L=$HOME/Source/out-1326low6/st; P=$HOME/Source/out-lowd28/st
TOOL=$(cd "$(dirname "$0")" && pwd)
mkdir -p $R/log $R/base $O/dir
caffeinate -is -w $$ &

# solution D M inner-pieces uend u0 cut stored start
rows() { cat <<ROWS
6 8.25 137 25+25+25+25+24+24+24+24 1.2 0.00683 0.7 7.595979264851 $L/r6_D8.25_M137_N25+*.npz
6 8.5 129 25+25+25+25+25+25+24+24 1.2 0.00816 0.7 7.293821082644 $L/r6_D8.5_M129_N25+*.npz
6 8.8 113 28+28+28+28+27+27 1.2 0.00994 0.7 6.965464551429 $L/r6_D8.8_M113_N28+*.npz
6 9.1 105 26+26+25+25+25+25 1.2 0.0119 0.7 6.669478851222 $L/r6_D9.1_M105_N26+*.npz
6 9.7 89 24+24+24+24+23 1.2 0.0165 0.7 6.157768183616 $L/r6_D9.7_M89_*.npz
6 10.5 81 25+25+24+24 1.2 0.0238 0.7 5.604912256082 $L/r6_D10.5_M81_*.npz
6 11 81 34+33+33 1.3 0.0291 0.4 5.316800078970 $L/r6_D11_M73_*.npz
4 5.62 109 28+28+28+28+28+27+27+27 1.2 0.00117 0.7 9.436286673533 $P/p4_D5.62_M109_*.npz
4 5.75 109 26+26+26+26+26+25+25+25 1.2 0.00148 0.7 9.123274702073 $P/p4_D5.75_M109_*.npz
4 6.6 81 25+25+25+25+24+24 1.2 0.00482 0.7 7.481069794262 $P/p4_D6.6_M81_N25+*.npz
4 7 81 30+30+30+30 1.3 0.00717 0.7 6.908310122774 $I/s4_D7_M81_N160_*.npz
4 7.5 73 28+28+28+28 1.3 0.0108 0.7 6.321292761727 $P/n4_D7.5_M73_*.npz
4 8 65 26+26+26+26 1.3 0.0153 0.7 5.843296296477 $P/t4_D8_M65_*.npz
4 8.5 65 30+30+30 1.3 0.0206 0.7 5.447632836344 $I/t4_D8.5_M65_*.npz
4 10 57 32+32 1.3 0.0413 0.7 4.588931518346 $I/t4_D10_M57_*.npz
4 12 57 28+28 1.3 0.0788 0.7 3.881116805972 $I/t4_D12_M57_*.npz
8 15.5 113 39+39+39 1.3 0.0642 0.4 4.382107916571 $I/x8_D15.5_M113_*.npz
8 16.2 105 39+39+39 1.3 0.0747 0.4 4.194853140445 $I/x8_D16.2_M105_*.npz
ROWS
}

# job TAG OUT D SPEC START IT: one process, its log in r1/log/TAG.log, its record appended to r1/OUT.jsonl
job() {
    local tag=$1 out=$2 D=$3 spec=$4 start=$5 it=$6 log=$R/log/$1.log
    if grep -q '^rc 0$' $log 2>/dev/null; then echo "$tag done before"; return 0; fi
    echo "$(date -u '+%F %T') $tag $D $spec from $(basename $start)"
    (ulimit -t 43200; exec /usr/bin/time -l nice -n 10 $PY -u $C/log_chain.py solve "$start" $D "$spec" --exact --it=$it --show --out=$R/$out --dir=$O/dir) > $log 2>&1 < /dev/null
    local rc=$?; echo "rc $rc" >> $log
    echo "$(date -u '+%F %T') $tag rc $rc: $(grep -o '^D .*Delta [0-9.]*.*' $log | tail -1 | cut -c1-200)"
    return $rc
}
# state TAG: the state that the solve with this tag saved
state() { local s; s=$(grep -o '^D [^ ]* M [0-9]* N [0-9+]* uend [^ ]* u0 [^ ]* bend [a-z0-9]*' $R/log/$1.log | tail -1 | awk '{print "_D"$2"_M"$4"_N"$6"_"$8"_"$10"_"$12".npz"}'); echo $R/${1%%_*}$s; }
ratio_high() { grep -o '[0-9.e+-]* of that value' $R/log/$1.log | tail -1 | awk '{exit !($1 >= 1)}'; }
sum_up() { echo "$1" | awk -F+ '{printf "%d", ($1)}'; }
grow() { echo "$1" | awk -F+ -v OFS=+ '{for (i = 1; i <= NF; i++) $i = int($i * 1.1 + 0.999); print}'; }

# the known case and its control: D 8, M 161, pieces inside as in the other machine's runs, cut 0.4
K=29+29+29+28+28+28+27+27+27
known() { job known_84 known 8 161:$K+84:1.2:0.00563:n1:0.4 $L/r6_D8_M161_N26+*.npz 12 && $PY $TOOL/gate.py $R/known.jsonl 8 161 84 7.927955356294 within; }
control() { job control_60 control 8 161:$K+60:1.2:0.00563:n1:0.4 $L/l8_D8_M161_*.npz 8; $PY $TOOL/gate.py $R/control.jsonl 8 161 60 7.927955356294 differs; }

# unsettled TAG: the last step of this solve is not below 1e-10
unsettled() { grep -o 'last [0-9.e+-]*,' $R/log/$1.log | tail -1 | awk '{gsub(",", "", $2); exit !($2 + 0 >= 1e-10)}'; }

# base SOL:D: the row at the stored M with 90 points at the cone, more while the tail ratio is not below 1
base() {
    rows | awk -v k=${1%:*} -v d=${1#*:} '$1 == k && $2 == d' | while read -r k D M inner ue u0 cut stored start; do
        local cone=90 tag=s${k}_D${D}_base from
        job $tag s$k $D $M:$inner+$cone:$ue:$u0:n1:$cut $(ls $start | head -1) 6 || continue
        if unsettled $tag; then from=$(state $tag); tag=${tag}again; job $tag s$k $D $M:$inner+$cone:$ue:$u0:n1:$cut $from 6 || continue; fi
        while ratio_high $tag && [ $cone -lt 122 ]; do
            from=$(state $tag); cone=$((cone + 16)); tag=s${k}_D${D}_base$cone
            job $tag s$k $D $M:$inner+$cone:$ue:$u0:n1:$cut $from 6 || break
        done
        echo "$k $D $M $inner $cone $ue $u0 $cut $stored $(state $tag) $tag" > $R/base/${k}_$D
    done
}
# check SOL:D: from the base state, M + 8, and 10 % more points in the pieces inside
check() {
    local f=$R/base/${1%:*}_${1#*:}
    [ -f $f ] || return 0
    read -r k D M inner cone ue u0 cut stored from tag < $f
    job s${k}_D${D}_mstep s$k $D $((M + 8)):$inner+$cone:$ue:$u0:n1:$cut $from 3
    job s${k}_D${D}_nstep s$k $D $M:$(grow $inner)+$cone:$ue:$u0:n1:$cut $from 3
}

for stage in "$@"; do
    case $stage in
        known) known || { echo "known case failed: stopped"; echo "END known rc 1"; exit 1; } ;;
        control) control || { echo "control did not fire: stopped"; echo "END control rc 1"; exit 1; } ;;
        base:*) base ${stage#base:} ;;
        check:*) check ${stage#check:} ;;
    esac
    echo "END $stage rc 0"
done
echo "END all"
