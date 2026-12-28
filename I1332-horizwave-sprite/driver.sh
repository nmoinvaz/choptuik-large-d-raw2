#!/bin/bash
# usage: driver.sh LISTFILE NPROC   (lines from mklist.py)
cd ~/outhorizwave
~/venv/bin/python mklist.py $1 | xargs -P $2 -L 1 ./launch_fg.sh
