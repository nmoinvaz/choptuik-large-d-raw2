#!/bin/sh
if [ "$1" = newton ]; then
  echo "  and --full=1: the last noise stage always factors J exactly"
  exec /usr/bin/time -l /Users/nathan/Source/out-low4/rtl10 "$@" --full=1
fi
exec /Users/nathan/Source/out-low4/rtl10 "$@"
