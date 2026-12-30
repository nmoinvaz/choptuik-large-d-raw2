#!/bin/sh
cd /Users/nathan/Source/out-low4
./ctl/ctl.sh scaled6 --scale=1.000001
./ctl/ctl.sh scaled6_ref --scale=1.000001 --mutate=ref
