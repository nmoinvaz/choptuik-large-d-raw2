#!/bin/bash
cd /home/nathan/Source/out-raymax/s2
wait-arriba proc --full "n4/pring3.sh" --timeout 120m
for D in 3.475 3.55 3.7; do ./pring_only.sh gauss $D 160; echo "gauss $D pring_only exit $?"; done
