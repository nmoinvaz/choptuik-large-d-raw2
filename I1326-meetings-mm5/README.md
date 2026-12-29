# I1326-meetings-mm5: growth rates of solutions 5 to 11 near the D where their two lowest meet

Machines: macmini-m5-pro and dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326.

`spec_s<k>_D<D>_J<J>_M<M>.json` are spectra by `solver/inner_conv/mode_finite_dd.py spectrum` in double-double: `list` holds the rates [re, im], `known` how far the exact rates 0 and 1 come out, `meta` the state's D, omega and the block (J, M). A run whose exact rates miss by more than 0.008 is too coarse and is not used. `forecast.md` has the forecasts written before runs and their readings.

`solver/newmath/dots_move.py table --spectra=<this folder>` reads 16 of them.
