#!/bin/bash
# ctl.sh CMD...: run CMD in the worktree, log command, last 3 lines and exit code to $CTL_LOG (default ev/controls.txt)
cd /home/nathan/Worktrees/choptuik-large-d/i1326-lrev || exit 2
out=$("$@" 2>&1); rc=$?
{ echo "\$ $*"; echo "$out" | grep -v -i "warn" | tail -3; echo "exit $rc"; echo; } >> ${CTL_LOG:-/home/nathan/Source/out-lrev/ev/controls.txt}
echo "$out" | tail -12; echo "exit $rc"
