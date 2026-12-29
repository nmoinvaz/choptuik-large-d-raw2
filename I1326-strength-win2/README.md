# I1326-strength-win2: the slope of the first pair at D = infinity by term, and finite-D runs with reaction terms off

Machine: desktop-pc (x86-64 Windows, float64, one thread per process, below normal priority), 2026-12-29.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-strength` of choptuik-large-d (`solver/newmath/pull_strength.py`, note `notes/PULL_STRENGTH.md`);
`mode_reaction.py` from branch `wip/i1326-reaction`.

States read, not copied here: `I1326-slopeproof-sprite/states/` (choptuik-large-d-raw2), `I1326-law-mm5/law_states.tar.xz`
and `I1326-ninth-mm5/newton/nodes/` (choptuik-large-d-raw).

- `terms_*.csv`, `terms_*.log`: `pull_strength.py slope STATE... --J= --M= --csv=` at D = infinity, one file per run.
- `sw_*.csv`, `sw_*.log`: `pull_strength.py switch SOL D STATE --reaction=DIR ...` at finite D.
- `check_*.log`: `pull_strength.py check` and its mutations.
- `scripts/`: the queue scripts, with the paths of this machine.
- `forecast.md`: each long run, written before it, and its score.
