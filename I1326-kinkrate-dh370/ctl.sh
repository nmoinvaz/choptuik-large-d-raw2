#!/bin/bash
# ctl.sh CMD...: run, append command, last 3 lines and exit code to ev/controls.txt
cd /home/nathan/Source/out-kinkrate
out=$("$@" 2>&1); rc=$?
{ echo "\$ $(date -u '+%H:%M') $*" | sed 's#/home/nathan/Worktrees/choptuik-large-d/i1326-kinkrate/##g; s#/home/nathan/Source/venv-1326k/bin/##'; echo "$out" | tail -3; echo "exit $rc"; echo; } >> ev/controls.txt
echo "exit $rc"
