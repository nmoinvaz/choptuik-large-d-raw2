#!/bin/bash
exec /home/nathan/Source/out-raymax/nc/null_collapse_raymax2 "$@" --dspawn ${DSPAWN:-0.05}
