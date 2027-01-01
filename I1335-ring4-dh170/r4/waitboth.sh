#!/bin/bash
cd /home/nathan/Source/out-ring4/r4
wait-arriba log -p '^SOLVED|^NOT SOLVED|Traceback|rtshoot: ' --timeout 4h w392/M128/3.92.log > wait392.out 2>&1 &
wait-arriba log -p '^SOLVED|^NOT SOLVED|Traceback|rtshoot: ' --timeout 4h w394/M128/3.94.log > wait394.out 2>&1 &
wait
echo both-ended > waitboth.done
