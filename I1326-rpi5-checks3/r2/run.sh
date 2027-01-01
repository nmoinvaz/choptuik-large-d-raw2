#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd /home/nathan/Worktrees/choptuik-large-d/checks3 || exit 2
nice -n 19 /home/nathan/Source/out-checks2/venv/bin/python check_commands.py run --trees=/home/nathan/Worktrees/choptuik-large-d/checks3-run --logs=/home/nathan/Source/out-checks3/r2 --python=/home/nathan/Source/out-checks2/venv/bin/python
echo "run exit $? at $(date -u '+%Y-%m-%d %H:%M')"
