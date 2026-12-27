# I361-multiplicity: logs of mode_multiplicity.py at D 1000 and 2002, with its five controls

Machine: an x86-64 Linux cloud machine; `rerun/` on an arm64 Mac.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

`run_*.log` are the passing runs and `mut_*.log` the controls, which must exit 1. `rerun/` repeats D 1000 and all five controls on the
second machine and holds the two states. The proof is `proof/A_all_modes_multiplicity.md` in the main repository.
