#!/bin/sh
export OPENBLAS_NUM_THREADS=2
sh /Users/nathan/Source/out-repro/run/run.sh s3_N224_dn_cuts 3 224 --shift=0.999 --cuts=1e-2,1e-4,1e-6,1e-8 --csv
