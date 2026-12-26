#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
O=~/outfarcertrev/runs
nice -n 10 ~/venv/bin/python far_weighted_cert.py check > $O/check_none.log 2>&1; echo "none exit $?" >> $O/exits.txt
for m in tail twos lip sqrt2 hash diag eps outside; do
  nice -n 10 ~/venv/bin/python far_weighted_cert.py check --mutate=$m > $O/check_$m.log 2>&1; echo "$m exit $?" >> $O/exits.txt
done
echo done >> $O/exits.txt
