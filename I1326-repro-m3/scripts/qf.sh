#!/bin/sh
export OPENBLAS_NUM_THREADS=1
for n in 128 176; do sh /Users/nathan/Source/out-repro/run/run.sh s3_N${n}_cuts 3 $n --cuts=1e-2,1e-4,1e-6,1e-8 --residual=dd --csv; done
