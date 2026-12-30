# I1335-scalarw-review-dh370: second run of the scalar-type waves' checks and rates

Machine: dh370-fedora (Linux, 12 threads)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

solver/newmath/scalar_waves.py run again from the study's states (I1335-scalarw-win2/in/states and I1332-horizon/st). rc.txt: each part with its exit code and
its number of FAIL lines. Exit 1 is asked of truths_ends, truths_gauge, plot_rate, eqs_chat, eqs_coupling, eqs_nodamp, mms_chat, bg_norm, flat_chat, flat_angular, plant_eps0 and
plant_chat. csv/: the rates; every kept rate equals the study's table in all printed digits. l2_D3.95_noflip and l2_D3.95_coupling are controls: no mode is kept there. bg.txt lists
the background samples, which light_rays.py sample makes again in minutes. 46 parts were started and 46 ended (the script's last line says 49, a miscount).
