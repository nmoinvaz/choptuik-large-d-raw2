#!/bin/sh
R=/Users/nathan/Source/out-repro/run
export OPENBLAS_NUM_THREADS=2
sh $R/run.sh s3_N128_from224 3 128 --start=$R/s3_N224.npz --residual=dd --csv
sh $R/run.sh s3_N176_from224 3 176 --start=$R/s3_N224.npz --residual=dd --csv
sh $R/run.sh s3_N256_from224 3 256 --start=$R/s3_N224.npz --residual=dd --csv
