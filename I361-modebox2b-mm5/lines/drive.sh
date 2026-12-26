#!/bin/bash
# drive.sh PYTHON PROCS FIELDS J RE FROM TO R M2 NAME: one mode-count line with the driver, in the folder of this script
cd "$(dirname "$0")" || exit 1; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
P=$1 N=$2 F=$3 J=$4 RE=$5 A=$6 B=$7 R=$8 M2=$9; shift 9; NAME=$1
echo "start $NAME $(date -u +%H:%M)" >> drive.rc
"$P" -u mode_drive.py $F $J 31 --re=$RE --from=$A --to=$B --r=$R --rmax=0.13 --M2=$M2 --dm=26 --procs=$N --out=$NAME >> $NAME.drive.log 2>&1
echo "line $NAME rc $? $(date -u +%H:%M)" >> drive.rc
