import sys, math, numpy as np
from scipy.integrate import solve_ivp
def cpk(n, rate, top=40.0):
    def f(_, Y):
        q1, q2, _ = Y
        y = rate*(q1+q2) - q1*q2
        b, c = (rate-q1)/(q2-q1), y + n/2 - 1
        return [b*(n/2*q2 + c*q1), -(1-b)*(n/2*q1 + c*q2), -b]
    x = 1e-9
    sol = solve_ivp(f, (2*x, 900.0 if rate > 1 else 8.0), [rate*x, -rate*x, math.log(x)], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
    t = np.r_[np.geomspace(sol.t[0], 0.05, 3000), np.linspace(0.05, sol.t[-1], 20000)]
    Y = sol.sol(t); y = rate*(Y[0]+Y[1]) - Y[0]*Y[1]; C = y/(n-1+y)
    k = int(C.argmax()); return C[k], Y[2][k]+math.log(rate), C[-1], sol.t[-1]
if __name__ == "__main__":
  for D in (3.5, 4.0, 5.0, 6.0):
      n = D-2; s = math.sqrt(n+1)
      print("D", D, "1/n", 1/n, "s", s)
      for k in (1.01, 1.2, 1.4, 1.6, s, 2.0, 2.5, 3.0, 4.0, 4.5, 5.0, 6.0):
          try:
              a, lx, c_end, te = cpk(n, k)
              print(f"  kappa {k:.4f} Cmax {a:.5f} at ln(r/T)~{lx:.3f} C_end {c_end:.5f} (t_end {te:.1f})")
          except Exception as ex:
              print("  kappa", k, "fail", ex)
