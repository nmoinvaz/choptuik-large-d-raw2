#!/bin/bash
# copy_raw.sh: copy this task's raw output into its folder of the second raw-data repository (npz of the cited runs gzipped)
S=/home/nathan/Source/out-cutpick
D=/home/nathan/Source/choptuik-large-d-raw2-p1331/I1331-cutpick-dh370
mkdir -p $D
for r in r47 r48 r49 r50 r51_stopped_J120 r52 r53 r54 r55 r56 r57 r58 r59 r60 r61 r62 r63 r64 r65 r66 r67 r68 r69; do
  [ -d $S/$r ] || continue
  mkdir -p $D/$r
  (cd $S/$r && find . -type f \( -name '*.log' -o -name '*.txt' -o -name '*.json' -o -name '*.md' \) -exec cp --parents {} $D/$r/ \;)
done
for f in r52/s2_b_lo r52/s2_b_hi r53/s1_c_lo r53/s1_c_hi r55/s2_c_lo r55/s2_c_hi r55/s2_a_lo r55/s2_a_hi; do
  gzip -c $S/$f.npz > $D/$f.npz.gz
done
for f in $S/r62/*.npz; do gzip -c $f > $D/r62/$(basename $f).gz; done
cp $S/forecast.md $D/forecast.md
mkdir -p $D/scripts && cp $S/scripts/*.sh $S/scripts/*.py $D/scripts/ 2>/dev/null
cp $S/REPORT.md $D/REPORT.md 2>/dev/null
for f in $S/r64/*.npz; do gzip -c $f > $D/r64/$(basename $f).gz; done
for f in $S/r65/*.npz $S/r69/*.npz; do [ -f "$f" ] && { mkdir -p $D/$(basename $(dirname $f)); gzip -c $f > $D/$(basename $(dirname $f))/$(basename $f).gz; }; done
