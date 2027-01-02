# I1326-modeall-m3: states solved at two held shapes, for the action to the center's singular point

Machine: macbook-air-m3 (arm64 macOS), 2027-01-02.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Solver: `solver/inner_conv/ladder` of the code repository, `ladder IN OUT 0 1 1 14 1e-30` with `LADDER_NUM=big` (320 bits),
then for the first shape one step in octo-double, `ladder IN OUT 0 1 1 3 1e-15` with `LADDER_NUM=od`.
Names are omega_l, l = ln(2 omega / artanh k).

- `in_*`: float64 seeds at the held shape. `out_*`: solved at 320 bits. `od_10.00_5.519`: after the octo-double step.
- `log_*`: the solver's logs. `held_action.log`: `sing_action.py held` on these and on solutions 28 and 36
  (`notes/ACTION_TO_CENTER.md`). The series of the held states is noise from about term 125.
