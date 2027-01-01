#!/bin/sh
R=/Users/nathan/Source/out-repro/run
export OPENBLAS_NUM_THREADS=2
sh $R/run.sh s3_N152 3 152 --csv
sh $R/run.sh s3_N152_up 3 152 --shift=1.001 --csv
sh $R/run.sh s3_N152_dn 3 152 --shift=0.999 --csv
sh $R/run.sh s2_N104 2 104 --csv
sh $R/run.sh s2_N128 2 128 --csv
sh $R/run.sh s2_N152 2 152 --csv
sh $R/run.sh s3_N200 3 200 --csv
