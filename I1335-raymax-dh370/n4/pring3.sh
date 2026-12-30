#!/bin/bash
cd /home/nathan/Source/out-raymax/s2
for D in 3.5 3.6 3.8; do ./pring_only.sh gauss $D 160; echo "gauss $D pring_only exit $?"; done
