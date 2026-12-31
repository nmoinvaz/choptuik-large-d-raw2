# I1326-s4fill-dh170: the gaps between the solved states of solutions 3, 4 and 5 from D 5.5 to 9, shooting solver of RT's equations

Machine dh170-fedora (4 threads, one per core, nice 10, 96 harmonics). https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-s4fill of choptuik-large-d (solver/rt/shoot built with `cargo build --profile quick --features all-sizes`, solver/rt/log_to_rt.py,
solver/newmath/rest_wave_states.py).

- `fc/`: `fc.py` and its output `fc.txt`, the period forecast by the polynomial in ln(D - 2) through the six nearest stored values.
- `in/`: the log-grid states of solution 4 (D 5.62 to 8.5) and the starts `log_to_rt.py` made of them, with the converter's logs.
- `s4/`, `s5/`, `s3/`: the solved states `<D>.rts` and their logs `<D>.log` (the start the solve began from is `pre_<D>.rts`, from `rtshoot predict`).
- `ctl/`: the controls: a start scaled by 1.05 and a start from the wrong D (each must end without SOLVED).
- `drive.py`, `logs/`: the driver of one point and the launch scripts, `forecast.md`: the forecasts written before the runs, with their scores.
