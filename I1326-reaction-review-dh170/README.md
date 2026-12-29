# I1326-reaction-review-dh170: review runs of the metric's reaction on solution 2's lowest pair

Machine: dh170. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Runs of `solver/newmath/mode_reaction.py` (notes/MODE_REACTION.md). `done.log` has every run's return code.

- `check`, `rates` pass; `mom`, `nog`, `sign`, `noeps` are the controls that must fail.
- `lop17`, `full17`, `h4`, `h8`, `fine17`: the pair on the larger block (70, 17). `full17`, `h4` and `h8` jump to another root on the way; `fine17` was stopped after it showed where.
- `dir17`, `dir13`, `mid17`: the roots found directly from chosen starts, on (70, 17) and (60, 13).
- `lop18`, `lop28`, `only`, `only2`, `only28`, `pzf1`: terms switched off, block (60, 13); their rows are in `mode_reaction_pairs.csv`.
