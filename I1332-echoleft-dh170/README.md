# I1332-echoleft-dh170: A/B replays of the horizon wave and the logs of the fit of a rule for the wave left at the inner horizon

Machine: dh170-fedora.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332

Holds the rows and logs of `solver/cauchy/horizon_rule.py replay` (`horizon_wave.py run D:M:SOL --groups=split --mb=M`, one case
at a time, 2 processes of 1 thread). Commands and results are in notes/HORIZON_RULE.md of the branch wip/i1332-echoleft.

- `runs/`: logs and rows of the valid replays (Mb = M).
- `replays_mb8_INVALID/`: eight replays made with Mb = 8. They are invalid (A + B differs from the run by far more than 1e-3);
  kept only as a record. Do not use them.
- `forecast.md`: the forecasts and their scores, written before the runs.
- `check_mutations.log`: each `horizon_rule.py check --mutate=NAME` and its exit code.
