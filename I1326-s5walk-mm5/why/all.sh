#!/bin/bash
# the D 6 runs in order of priority
W=/Users/nathan/Source/out-s5walk/why
bash $W/run.sh secant_fast $W/start_secant.rts fast
bash $W/run.sh mu_fast $W/start_mu.rts fast
bash $W/run.sh stored_exact /Users/nathan/Source/out-s5walk/mm/run/start_6.rts exact
bash $W/run.sh secant_exact $W/start_secant.rts exact
bash $W/run.sh secant_fast_prior4 $W/start_secant.rts fast 1e-4
bash $W/run.sh mu_fast_prior4 $W/start_mu.rts fast 1e-4
bash $W/run.sh stored_fast_prior4 /Users/nathan/Source/out-s5walk/mm/run/start_6.rts fast 1e-4
echo ALL DONE
