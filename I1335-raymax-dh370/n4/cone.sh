#!/bin/bash
# raymax4 with a start window: RLO, RSPAN (start radii s*RLO .. s*RLO*RSPAN), PSILO (aims PSILO*pi .. pi), KEXIT, DSPAWN
exec /home/nathan/Source/out-raymax/nc/null_collapse_raymax4 "$@" --rlo ${RLO:-0.1} --rspan ${RSPAN:-30} --psilo ${PSILO:-0} --kexit ${KEXIT:-30} --dspawn ${DSPAWN:-0.25}
