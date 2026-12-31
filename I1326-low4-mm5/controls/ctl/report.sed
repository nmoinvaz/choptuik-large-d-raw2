s/^| `py L4\/solver\/rt\/rt_low.py table s4walk .*$/| `py L4\/solver\/rt\/rt_low.py table s4walk --series=hp\/data\/points_log_s4.csv --skip=4.597826,4.249412 --write=hp\/data\/points_rt_fourth.csv` | 0 | 18 points count, 0 fail |/
s/^| the same with `--mutate=jump` .*$/| the same with `--mutate=jump` | 1 | 9 points count, 9 fail |/
s/^| the same with `--mutate=check`, `end`, `constraint` .*$/| the same with `--mutate=check`, `end`, `constraint` | 1 each | 17, 16, 17 points count; 1, 2, 1 fail |/
s/(chain.sh, second.sh)/(chain.sh, second.sh, chain4.sh)/
