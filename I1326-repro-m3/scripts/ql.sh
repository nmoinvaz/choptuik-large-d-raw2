#!/bin/sh
export OPENBLAS_NUM_THREADS=2
sh /Users/nathan/Source/out-repro/run/run.sh s3_N128_nocuts 3 128 --csv
sh /Users/nathan/Source/out-repro/run/run.sh s3_N176_nocuts 3 176 --csv
