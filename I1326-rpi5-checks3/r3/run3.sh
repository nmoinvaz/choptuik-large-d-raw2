#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /home/nathan/Worktrees/choptuik-large-d/checks3 || exit 2
P=/home/nathan/Source/out-checks2/venv/bin/python
systemd-run --user --scope -q -p MemoryMax=2G -p MemorySwapMax=0 -p OOMPolicy=continue nice -n 19 $P check_commands.py run --trees=/home/nathan/Worktrees/choptuik-large-d/checks3-run --logs=/home/nathan/Source/out-checks3/r3 --python=$P
echo "run exit $? at $(date -u '+%Y-%m-%d %H:%M')"
