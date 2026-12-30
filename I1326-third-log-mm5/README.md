# I1326-third-log-mm5: solution 3 from D 5.4 down to 4.4 on the logarithmic radius

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`run.sh` starts solver/inner_conv/log_chain.py (choptuik-large-d) from the stored state at D 5.4. `st/w_points.jsonl` holds the
points from D 5.2 to 4.5; hp/data/points_log_s3.csv is made from it. `walk.log` ends at D 4.4, which is not solved. From D 4.5
down the program warns that the last coefficients at the light cone exceed the weakest singular value.
