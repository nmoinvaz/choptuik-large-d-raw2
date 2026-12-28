# Two-machine test of far_box_job.py (#89 step 3): the mm5 leg

One small node (D 100, e 1/98, J 8, M 5, 2 threads, about 200 s on dh610) is run on dh610 and on mm5. The two node files are compared and merged.

On mm5, with a checkout of branch `wip/i89-far-box` at REPO and the raw-data clone at RAW (folder `I89-farbox-dh610/xtest/` holds `in/` and the scripts):

    WD=~/xtest-i89; mkdir -p $WD && rsync -a RAW/I89-farbox-dh610/xtest/in $WD/
    RAW/I89-farbox-dh610/xtest/xtest_run.sh REPO $WD mm5 PYTHON          # PYTHON: python 3.14 with numpy, scipy, python-flint 0.9.0
    # then, on any machine with both node files:
    REPO=REPO PYTHON RAW/I89-farbox-dh610/xtest/xtest_compare.py out/node_dh610.json out/node_mm5.json

xtest_run.sh writes `$WD/out/node_mm5.json`, `run_mm5.log` and `time_mm5.log`. The compare prints versions, the constants of both, and the merge verdicts. `--tamper` is the control (exit 1).
