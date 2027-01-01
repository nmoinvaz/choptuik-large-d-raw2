#!/bin/sh
R=/Users/nathan/Source/out-repro/run
export OPENBLAS_NUM_THREADS=2
sh $R/run.sh s3_N224 3 224 --csv
sh $R/run.sh s3_N224_up 3 224 --shift=1.001 --csv
sh $R/run.sh s3_N224_dn 3 224 --shift=0.999 --csv
