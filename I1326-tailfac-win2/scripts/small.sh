#!/bin/sh
cd C:/Users/nathan/Source/out-tailfac
for w in 7.962646 9.996 5.8409 11.4376 13.5909 15.45; do
  sh chain.sh r6 $w 300 13 0.025,0.05,0.075,0.1,0.15,0.2,0.25 0
done
