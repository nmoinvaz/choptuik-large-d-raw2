# copies the run outputs into the raw folder; sampled backgrounds (over 90 MB) and the rtshoot binary stay out
O=C:/Users/nathan/Source/out-waves3
R=C:/Users/nathan/Worktrees/choptuik-large-d-raw2/I1335-waves3-surface/I1335-waves3-surface
for d in logs done p1 rw join s1 res2 sens skipped; do [ -d $O/$d ] || continue; mkdir -p $R/$d && cp -r $O/$d/. $R/$d/; done
mkdir -p $R/s2 $R/s3
cp $O/s2new/*.rts $O/s2new/*.log $R/s2/ && cp $O/s3polish/*.rts $O/s3polish/*.log $R/s3/
cp $O/forecast.md $O/*.sh $R/
