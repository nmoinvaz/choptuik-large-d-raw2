#!/bin/sh
export OPENBLAS_NUM_THREADS=3
sh /Users/nathan/Source/out-repro/run/run.sh s4_N288_cuts 4 288 --cuts=1e-2,1e-4,1e-6,1e-8 --ddcuts=1e-9 --csv
