#!/bin/sh
# the solver with its peak memory in the log
exec /usr/bin/time -l /Users/nathan/Source/out-low5/rtl10 "$@"
