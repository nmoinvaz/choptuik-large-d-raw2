#!/bin/sh
export OPENBLAS_NUM_THREADS=6
sh /Users/nathan/Source/out-repro/run/run.sh s4_N256_refine 4 256 --start=/Users/nathan/Source/out-repro/run/s4_N256_stage8.npz --residual=dd --refine=24 --procs=6 --csv
