# I1326-phasecurve-m3: inputs and logs of the odd and even phase curves

macbook-air-m3, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`in/` holds what the run read: the table of lags (`round45.csv`, made by `lags.py` and `round45.py`) and the flow states.
`logs/` holds the run, the comparison and its ten controls (each `compare.NAME.log` exits 1), the scratch test with the
metric held fixed (`frozen.py`), the failures of `growth_low_d.py path` on D 7, and the forecasts with their scores.

From the code repository's root (branch wip/i1326-phasecurve), at most three processes of one thread:

    python3 solver/newmath/phase_curves.py run ../choptuik-large-d-raw2/I1326-phasecurve-m3/in/round45.csv \
        ../choptuik-large-d-raw2/I1326-phasecurve-m3/in/st
    python3 solver/newmath/phase_curves.py compare
    python3 solver/newmath/growth_low_d.py path ../choptuik-large-d-raw2/I1326-phasecurve-m3/in/st/s5_7_G3.txt 5
