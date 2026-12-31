# I1326-core-mm5: logs for what fixes the core of the higher echoing solutions

macmini-m5-pro, https://github.com/nmoinvaz/choptuik-large-d/issues/1326

No new states were made. The inputs are the states of `I1326-quiet-mm5`, `I1326-low4-mm5`, `I1326-s4low-win2`,
`I1326-low5-mm5` (commit 704dd028) and `I1326-lowd-mm5` of the first raw repository (commit c88f06e8e).

- `exact.log`, `ends.log`, `planted.log`, `rate.log`, `core.log`, `turns.log`, `sides.log`, `mutations.log`: every
  command of `solver/newmath/reversal_core.py` and its planted faults, at commit 955c43581 of branch wip/i1326-core.
  The commands are in section 6 of notes/REVERSAL_CORE.md there.
- `forecast.md`: the forecasts and their scores.
- `rate_dump.py`, `rates.npz`: F over one half echo of each state, on 4001 points.
  `python3 rate_dump.py <code checkout> <states folder>`.
- `orbit_guess.py`, `orbit_guess.log`: a guess for F with no fitted number, which fails at D 4 and below.
  `python3 orbit_guess.py <code checkout>/solver/newmath/reversal_chain.csv`.
