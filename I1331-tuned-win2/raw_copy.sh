# usage: bash raw_copy.sh  (copies the outputs into the raw folder; the reports stay out)
set -eu
O=/d/choptuik-1331control-out/tuned
R=/d/choptuik-large-d-raw2/I1331-tuned-win2
cp $O/*.sh $O/*.py $O/*.csv $R/
for f in $O/*.txt; do case $(basename $f) in report*) ;; *) cp $f $R/ ;; esac; done
cp $O/*.log $R/
for d in mend x0pick timing; do mkdir -p $R/$d; cp -r $O/$d/. $R/$d/; done
for d in s2_K1024_a_E0 s2_K1024_a_E0_stopped; do mkdir -p $R/bis/$d; cp -r $O/bis/$d/. $R/bis/$d/; done
cp $O/bis/*.log $R/bis/
cp /d/choptuik-1331control-out/forecast.md $R/
sed -i "s/\bt5's/the coordinator's/g; s/\bt5\b/the coordinator/g" $R/forecast.md
cp $O/bis/s2_K1024_a_E1e-5/analysis.json $R/bis/s2_K1024_a_E1e-5/
for d in s1_K512_a_cfl0.15 s2_K1024_a_E1e-5_cfl0.15 s2_K1024_a_E1e-5_cfl0.1; do
  if [ -d $O/bis/$d ]; then mkdir -p $R/bis/$d; cp -r $O/bis/$d/. $R/bis/$d/; fi
done
sed -i "s/\bt5's/the coordinator's/g; s/\bt5\b/the coordinator/g" $R/forecast.md
