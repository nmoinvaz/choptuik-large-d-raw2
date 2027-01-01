# Forecasts (low count), written 2027-01-01 before the walk; the D = 4 rates and the solves at D 3.5, 3.4, 3.3 existed

Result:
1. At every D solved: one growing mode (one real rate above the light cone's, and no complex rate with positive real part). The
   cone's own rate and the rate 0 (twice) are no modes.
2. |1/rate - gamma of hp/data/gamma_all.csv| < 1e-6 at every D of that table.
3. D = 4 gives 2.674077670 (seen) and D = 3.5 gives 3.1018771.
4. The walk reaches D = 3.01; whether it reaches D = 3.001 with 20 pieces is open.

Time: walk to D = 3.01 about 20 minutes on 3 threads, rates of about 50 states about 60 minutes on 2.
Memory: 100 MB per process, at most 5 processes.
