"""
table1_rows.py -- the three reference rows of the paper's Table 1, under two readings of its light-ray test.

Fuchs et al. 2024, Table 1 (l. 272 to 291 of our text of the paper), "for v_warp = 0.04 c":
    Alcubierre       R = 15 m                          8.0 ns
    Van Den Broeck   R1 = 10 m, R2 = 15 m, alpha = 0.1 9.1 ns
    Modified Time    R = 15 m, A = 2                   6.7 ns
and the footnote: "Reference warp metrics are converted to a comoving frame using a Galilean
transformation to their coordinates." The test code is not in the public repository, and the table gives
no wall thickness. This script asks which reading of "the difference in transit time between the two
directions" gives the three printed numbers. It was written after the independent check of note 19, which
found that the reading that fits the Alcubierre row does not fit both of the others.

For a stationary metric the times of the two light rays along the axis differ by
2 * integral of g_tx / (-g_tt) dx, exactly. Two readings:

  A  the components of each metric in its original form, with the shift inside the bubble (v f) and none
     outside, taken as a stationary metric:
        Alcubierre       g_tx = -v f,          g_tt = -(1 - v^2 f^2)
        Van Den Broeck   g_tx = -B^2 v f,      g_tt = -(1 - B^2 v^2 f^2),   B = 1 + alpha f1
        Modified Time    g_tx = -v f,          g_tt = -(a^2 - v^2 f^2),     a = (1 - f) + f / A
  B  the comoving forms as coded in WarpFactory (repos/WarpFactory, commit 03b10cb of 23 May 2024;
     Metrics/Alcubierre/metricGet_AlcubierreComoving.m, Metrics/VanDenBroeck/metricGet_VanDenBroeckComoving.m,
     Metrics/ModifiedTime/metricGet_ModifiedTimeComoving.m), with the shift v (1 - f): none inside, v outside,
        Alcubierre       g_tx = v (1 - f),     g_tt = -(1 - v^2 (1 - f)^2)
        Van Den Broeck   g_tx = B^2 v (1 - f), g_tt = -(1 - B^2 v^2 f^2)
        Modified Time    g_tx = v (1 - f),     g_tt = -(a^2 - v^2 f^2)
     and a closed loop through the centre and back far outside, 2 * integral of (w - w at infinity) dx with
     w = g_tx / (-g_tt).

The shape function is WarpFactory's (Metrics/utils/shapeFunction_Alcubierre.m),
f = (tanh(s (R + r)) + tanh(s (R - r))) / (2 tanh(R s)); the wall parameter s is not given in the paper and
is scanned.

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\table1_rows.py
"""
import numpy as np

C_M_PER_NS = 0.299792458
V = 0.04
PRINTED = {"Alcubierre": 8.0, "Van Den Broeck": 9.1, "Modified Time": 6.7}


def shape(r, R, s):
    return (np.tanh(s * (R + r)) + np.tanh(s * (R - r))) / (2 * np.tanh(R * s))


def rows(s, x):
    r = np.abs(x)
    integral = lambda y: float(np.trapezoid(y, x))
    loop = lambda w: abs(2 * integral(w - w[0])) / C_M_PER_NS
    f = shape(r, 15.0, s)
    out = {}
    out["Alcubierre"] = (2 * integral(V * f / (1 - V ** 2 * f ** 2)) / C_M_PER_NS,
                         loop(V * (1 - f) / (1 - V ** 2 * (1 - f) ** 2)))
    B = 1 + 0.1 * shape(r, 10.0, s)
    out["Van Den Broeck"] = (2 * integral(B ** 2 * V * f / (1 - B ** 2 * V ** 2 * f ** 2)) / C_M_PER_NS,
                             loop(B ** 2 * V * (1 - f) / (1 - B ** 2 * V ** 2 * f ** 2)))
    a = (1 - f) + f / 2.0
    out["Modified Time"] = (2 * integral(V * f / (a ** 2 - V ** 2 * f ** 2)) / C_M_PER_NS,
                            loop(V * (1 - f) / (a ** 2 - V ** 2 * f ** 2)))
    return out


def main():
    x = np.linspace(-200.0, 200.0, 800001)
    walls = (0.25, 1 / 3, 0.5, 1.0, 2.0, 5.0, 20.0)
    table = {s: rows(s, x) for s in walls}
    print("difference between the two directions at 0.04 c, in ns; reading A | reading B")
    print("   wall parameter s [1/m] | Alcubierre | Van Den Broeck | Modified Time")
    for s in walls:
        t = table[s]
        print(f"   {s:6.3f} | " + " | ".join(f"{t[k][0]:7.3f} {t[k][1]:7.3f}" for k in PRINTED))
    print("   printed in the paper   | " + " | ".join(f"{v:7.1f}        " for v in PRINTED.values()))
    print("range over the wall parameter, against the printed value")
    for k, printed in PRINTED.items():
        A = [table[s][k][0] for s in walls]
        B = [table[s][k][1] for s in walls]
        print(f"   {k:15s} printed {printed:.1f} | A: {min(A):.2f} to {max(A):.2f} | B: {min(B):.2f} to {max(B):.2f}")
    sharp = 2 * V * 30.0 / C_M_PER_NS
    print(f"sharp wall, unit lapse: 2 v * 2 R / c = {sharp:.3f} ns; Van Den Broeck in reading A, sharp walls: "
          f"{2 * V * (20.0 * 1.21 + 10.0) / C_M_PER_NS:.3f} ns")
    print("Modified Time in reading A with the lapse A inside instead of 1/A: "
          + ", ".join(f"{2 * float(np.trapezoid(V * shape(np.abs(x), 15.0, s) / (((1 - shape(np.abs(x), 15.0, s)) + 2.0 * shape(np.abs(x), 15.0, s)) ** 2 - V ** 2 * shape(np.abs(x), 15.0, s) ** 2), x)) / C_M_PER_NS:.2f}" for s in (0.25, 1.0, 20.0))
          + " ns at s = 0.25, 1, 20")


if __name__ == "__main__":
    main()
