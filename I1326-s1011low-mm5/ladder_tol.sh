#!/bin/sh
# the solver with a Newton stop of 1e-7 in place of the 1e-6 that series_low_a.py passes;
# stops the walk (its parent) when a point is over PT_MAX seconds or a solve over MEM_MAX bytes
O=/Users/nathan/Source/out-1326s1011
name=$(basename "$2" .part); point=${name%_M*}
stop() { echo "$(date -u '+%F %H:%M') $name: walk stopped, $1" >> "$O/stops.log"; kill $PPID; exit 1; }
start=${PTDIR:-$O/pt}/${PPID}_$point
[ -f "$start" ] || date +%s > "$start"
[ $(( $(date +%s) - $(cat "$start") )) -le ${PT_MAX:-3600} ] || stop "point over ${PT_MAX:-3600} s"
t0=$(date +%s)
/usr/bin/time -l -o "${MEMDIR:-$O/mem}/$name.time" ${BIN:-$O/ladder_dd} "$1" "$2" "$3" "$4" "$5" "$6" 1e-7
rc=$?
rss=$(awk '/maximum resident set size/{print $1}' "${MEMDIR:-$O/mem}/$name.time")
echo "$(date -u '+%F %H:%M') $name exit $rc $(( $(date +%s) - t0 )) s rss $rss" >> "${SOLVES:-$O/solves.log}"
[ "${rss:-0}" -le ${MEM_MAX:-10000000000} ] || stop "solve used $rss bytes"
exit $rc
