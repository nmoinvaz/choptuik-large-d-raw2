#!/bin/bash
cd ~/outhorizwave
~/venv/bin/python mklist.py $1 | sed 's/^s/p/' | xargs -P $2 -L 1 ./launch_fg.sh
