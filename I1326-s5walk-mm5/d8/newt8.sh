#!/bin/bash
# newt8.sh: Newton in 40 harmonics at D 8 from the prediction and from it moved by +0.003, the verdict, then both builds.
cd /Users/nathan/Source/out-s5walk || exit 2
bash newt.sh d8/start_8 e1 8 40
bash newt.sh d8/moved_8 e2 8 40
/Users/nathan/Source/venv-1336dd/bin/python verdict.py e1 e2
echo "VERDICT exit $?"
bash mm/build.sh > mm/build.log 2>&1
echo "D8 AND BUILD DONE"
