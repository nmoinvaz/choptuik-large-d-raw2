# I1326-lowpair-mm5: the slowest test-field pair at solutions 11 to 30, D = infinity

Machine: Mac mini M5 Pro (arm64 macOS). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

## What is here

- `runs/`: one JSON a solve (`low_pair.py solve`), with every root, both radial scalings, the block and the state's
  sha256. Records with `"ok": false` are the first second blocks of solutions 15 to 17, cut 16 powers below the state:
  their exact root 0 is off and the tables leave them out.
- `count/`: the winding counts at solution 23, block J 210, M 33: the root list (`roots_*.json`), and for each of the two
  walks, on lines 0.003 and -0.02, its points (`walk_*.jsonl`) and its summary.
- `count_control/`: the same walk against the list with one root taken out, which has to fail.
- `pilot/`, `pilot2/`, `r1/`: early runs, with Newton's method, that the tables do not use.
- `log/`: the logs. `forecast.md`: what was forecast before each run, and how it came out. `run.py`, `extra.py`: the
  drivers of the solves.

## Code

Branch `wip/i1326-lowpair`, `solver/newmath/low_pair.py`. The walk is `solver/inner_conv/mode_field_dd.py walk`. Python
with multidouble 10.8.0.

## Input states

From choptuik-large-d-raw at commit 0e1d924ac:

| solutions | file |
|---|---|
| 11 | `I1326-law-mm5/law_states.tar.xz`, `t3/n11_M41.txt` |
| 12 to 17 | `I1326-law2states-mm5/up_states.tgz` |
| 18 to 24 | `I1326-law2-mm5/states/n18_24.tar.xz` |
| 25 to 30 | `I1326-law2-mm5/states/n25_30.tar.xz` |

## Commands

    low_pair.py solve STATE --solution=K --J=J --M=M --start=RATE,SWING --cache=DIR --out=runs
    low_pair.py roots up/n23_M57.txt --J=210 --M=33 --start=starts/forecast_23.csv --line=-0.1 --out=count
    mode_field_dd.py walk up/n23_M57.txt --J=210 --M=33 --list=count/roots_J210_M33.json --line=0.003 --out=count
    mode_field_dd.py walk up/n23_M57.txt --J=210 --M=33 --list=count/roots_J210_M33.json --line=-0.02 --out=count
    # control: the same walk against the list without its first root, exit 1
    mode_field_dd.py walk up/n23_M57.txt --J=210 --M=33 --list=count_control/roots_dropped_J210_M33.json --line=0.003 --out=count_control
