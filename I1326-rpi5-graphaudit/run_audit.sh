#!/bin/sh
# run_audit.sh CHECKOUT GRAPHS_CLONE OUT.csv [more audit.py options]
m=$1; g=$2; o=$3; shift 3
exec python3 -I "$(dirname "$0")/audit.py" "$o" --main="$m" --graphs="$g" "$@"
