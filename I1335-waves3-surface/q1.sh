#!/bin/sh
O=C:/Users/nathan/Source/out-waves3; S=C:/Users/nathan/Source/out-waves2-big/bg/s3p/s3_D4.1_nq2400.npz
sh $O/job.sh spec_s3_D41_l16_nt3200 spectrum $S 16 --out=$O/s1/spectrum_nt3200.csv --degrees=192 --nt=3200
sh $O/job.sh spec_s3_D41_l16_k8_N192 spectrum $S 16 --out=$O/s1/spectrum_k8.csv --degrees=192 --kappa=8
