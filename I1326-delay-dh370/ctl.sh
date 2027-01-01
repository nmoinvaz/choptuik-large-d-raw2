#!/bin/bash
# ctl.sh CMD...: run CMD in the worktree, log command, last 3 lines and exit code to ev/controls.txt
cd /home/nathan/Worktrees/choptuik-large-d/i1326-delay || exit 2
out=$("$@" 2>&1); rc=$?
{ echo "\$ $*"; echo "$out" | grep -v -i "warn" | tail -3; echo "exit $rc"; echo; } >> /home/nathan/Source/out-delay/ev/controls.txt
echo "$out" | tail -12; echo "exit $rc"
