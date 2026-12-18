"""
best_profile.py -- how much shift could a better-designed shell of this kind carry?

The paper (section 5.2 and conclusion) says that its shift is "very conservative" and that optimising the
radial profiles of density, pressure and shift could reduce the required mass "by orders of magnitude".
This script answers the question inside the paper's own class of designs: a spherical shell with a cavity
of radius R1 and outer radius R2, and a shift g_0x = -v S(r).

Tool: the exact first-order law for the energy flux that a shift requires (circulation.py, checked there
against the 3D solver). The flux is linear in S, and the null energy condition rho + p_n - 2 q.n >= 0 is
linear in the flux, so "the largest shift that a given shell can carry" is a linear programme in S(r).

Part A  weak field, density free:  the least mass that can carry a shift v through a cavity R1, over all
        density profiles and all shift profiles. In weak field the pressures are negligible next to the
        energy density, the condition is |q| <= rho / 2, and with g = -r S'
            2 G M / c^2  >=  v * integral of max( 2 g, r |g'| ) dr,      integral of g / r dr = 1.
        A linear programme in g. For thin and moderately thick shells the optimum is a two-piece power law,
        whose closed form is printed next to the numerical answer.
Part B  the paper's own shell (density, pressures, lapse from work/shell/replicate_profiles.py) at four
        compactnesses, shift profile free: the largest v, and the profile that reaches it. S is a cubic
        B-spline (twice continuously differentiable, so the 3D check in local_solver.py sees exactly the
        function optimised here), equal to 1 below r_lo and 0 above r_hi. Two intervals: 10 to 20 m (the
        paper's rule, section 4.1: the transition lies between R1 and R2) and 8.5 to 21.5 m (about where
        the paper's own smoothed profile varies).

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\best_profile.py
Writes best_profile_strict.csv and best_profile_wide.csv (spline coefficients) next to this file.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from circulation import ceiling, profile  # noqa: E402

R1, R2 = 10.0, 20.0
INTERVALS = {"strict": (R1, R2), "wide": (8.5, 21.5)}
N_KNOT = 120


# ---------------------------------------------------------------- part A: weak field, density free
def weak_field_minimum(ratio, n=4000):
    """min over g >= 0 of integral max(2 g, r |g'|) dr with integral g / r dr = 1; R1 = 1, R2 = ratio.

    g lives on the nodes of a uniform grid and is zero outside the shell, so a jump at either face is paid
    for (a jump of g at radius r costs r times the jump: a thin current sheet with its own layer of mass).
    Variables: g_0..g_n, one cost variable per interval (>= 2 g h and >= r |difference|), two face costs.
    """
    r = np.linspace(1.0, ratio, n + 1)
    h = r[1] - r[0]
    rm = 0.5 * (r[1:] + r[:-1])
    nv = (n + 1) + n
    cost = np.concatenate([np.zeros(n + 1), np.ones(n)])
    cost[0], cost[n] = r[0], r[n]                                   # the two face jumps, g_0 and g_n >= 0
    rows, cols, vals = [], [], []
    k = 0
    for i in range(n):
        rows += [k, k, k]; cols += [i, i + 1, n + 1 + i]; vals += [h, h, -1.0]; k += 1          # 2 g h <= m
        for sgn in (1.0, -1.0):                                                                  # r |dg| <= m
            rows += [k, k, k]; cols += [i, i + 1, n + 1 + i]; vals += [-sgn * rm[i], sgn * rm[i], -1.0]; k += 1
    A = coo_matrix((vals, (rows, cols)), shape=(k, nv)).tocsr()
    w = np.full(n + 1, h)
    w[0] = w[n] = h / 2
    Aeq = np.zeros((1, nv))
    Aeq[0, :n + 1] = w / r
    res = linprog(cost, A_ub=A, b_ub=np.zeros(k), A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * nv, method="highs")
    return res.fun, r, res.x[:n + 1]


def two_piece(ratio):
    """g = A r^2 up to r = u, then A u^4 / r^2: J(u) = (1/3 + 8 u^3 / 3 - u^4 / ratio) / (u^2 - 1/2 - u^4 / (2 ratio^2)), minimised over u."""
    u = np.linspace(1.0, ratio, 200001)
    J = (1 / 3 + 8 * u ** 3 / 3 - u ** 4 / ratio) / (u ** 2 - 0.5 - u ** 4 / (2 * ratio ** 2))
    i = int(np.argmin(J))
    return J[i], u[i]


# ---------------------------------------------------------------- part B: the paper's shell, S free
def knots(r_lo, r_hi, n_k=N_KNOT):
    dk = (r_hi - r_lo) / n_k
    return r_lo + dk * np.arange(-3, n_k + 4)                 # n_k + 3 cubic basis functions


def shift_function(r_lo, r_hi, coef):
    """S(r): 1 below r_lo, the spline between, 0 above r_hi. The first and last three coefficients are 1 and 0,
    which makes value, slope and curvature continuous at both ends."""
    spl = BSpline(knots(r_lo, r_hi, len(coef) - 3), np.asarray(coef, float), 3, extrapolate=False)

    def S(r):
        r = np.asarray(r, float)
        out = np.where(r < r_lo, 1.0, 0.0)
        m = (r >= r_lo) & (r <= r_hi)
        out[m] = spl(r[m])
        return out

    return S


def best_shift_for(p, r_lo, r_hi, n_k=N_KNOT, per_knot=6, n_th=5, n_al=16):
    """Largest v (first order) and the spline coefficients of its S(r), for the static shell p."""
    t = knots(r_lo, r_hi, n_k)
    nb = n_k + 3
    x = np.linspace(r_lo, r_hi, n_k * per_knot + 1)
    basis = BSpline(t, np.eye(nb), 3, extrapolate=False)
    S0, S1, S2 = basis(x), basis.derivative(1)(x), basis.derivative(2)(x)
    cN, cB = CubicSpline(p["r"], p["N"]), CubicSpline(p["r"], p["B"])
    N, N1, N2, B, B1 = cN(x)[:, None], cN(x, 1)[:, None], cN(x, 2)[:, None], cB(x)[:, None], cB(x, 1)[:, None]
    r = x[:, None]
    s1 = S1 / N ** 2 - 2 * S0 * N1 / N ** 3                                        # d(S/N^2)/dr
    s2 = S2 / N ** 2 - 4 * S1 * N1 / N ** 3 - 2 * S0 * N2 / N ** 3 + 6 * S0 * N1 ** 2 / N ** 4
    F = r * N ** 3 / np.sqrt(B)
    F1 = N ** 3 / np.sqrt(B) + 3 * r * N ** 2 * N1 / np.sqrt(B) - r * N ** 3 * B1 / (2 * B ** 1.5)
    Ar = -N * s1 / (8 * np.pi * np.sqrt(B) * r)                                    # q_r / (v cos theta)
    At = (F1 * s1 + F * s2) / (16 * np.pi * N ** 2 * np.sqrt(B) * r)               # q_theta / (v sin theta)
    it = lambda key: np.interp(x, p["r"], p[key])
    rho, pr, pt = it("rho"), it("pr"), it("pt")
    blocks, tcol = [], []
    for th in np.linspace(0, np.pi / 2, n_th):
        for al in np.linspace(0, 2 * np.pi, n_al, endpoint=False):
            blocks.append(2 * (np.cos(th) * np.cos(al) * Ar + np.sin(th) * np.sin(al) * At))
            tcol.append(rho + pr * np.cos(al) ** 2 + pt * np.sin(al) ** 2)
    A = np.hstack([np.vstack(blocks), -np.concatenate(tcol)[:, None]])
    scale = np.abs(A[:, :-1]).max()
    A[:, :-1] /= scale
    A[:, -1] /= p["rho0"]
    cost = np.zeros(nb + 1)
    cost[-1] = 1.0
    bounds = [(1.0, 1.0)] * 3 + [(None, None)] * (nb - 6) + [(0.0, 0.0)] * 3 + [(0, None)]
    res = linprog(cost, A_ub=A, b_ub=np.zeros(A.shape[0]), bounds=bounds, method="highs")
    coef = res.x[:-1]
    v_lp = p["rho0"] / (res.x[-1] * scale)                     # rows read 2 (flux/v) <= (1/v) (rho + p_n)
    # the same first-order ceiling, re-read with dense directions on the fine radial grid (no collocation)
    q = dict(p)
    q["S"] = shift_function(r_lo, r_hi, coef)(p["r"])
    return v_lp, ceiling(q)[0], coef


def load_best(tag):
    """(r_lo, r_hi), compactnesses, first-order ceilings v/C, coefficient columns: as written by main()."""
    path = HERE / f"best_profile_{tag}.csv"
    with open(path, encoding="utf-8") as fh:
        head = [fh.readline() for _ in range(4)]
    r_lo, r_hi = (float(t) for t in head[0].strip().split(",")[1:3])
    comp = [float(t) for t in head[1].strip().split(",")[1:]]
    pred = [float(t) for t in head[2].strip().split(",")[1:]]
    coef = np.loadtxt(path, delimiter=",", skiprows=4, ndmin=2)[:, 1:]
    return (r_lo, r_hi), comp, pred, coef


def main():
    print("A. weak field, density and shift profile both free (spherical class)")
    print("   R2/R1 | min of 2GM/(c^2 v R1): linear programme | two-piece closed form | largest v/C, C = 2GM/(c^2 R2)")
    for ratio in (1.2, 1.5, 2.0, 3.0, 5.0, 20.0):
        J, rc, g = weak_field_minimum(ratio)
        print(f"   {ratio:5.1f} | {J:.4f} | {two_piece(ratio)[0]:.4f} | {ratio / J:.4f}")
    J, rc, g = weak_field_minimum(2.0)
    i = int(np.argmax(g * rc ** 2))
    print(f"   shape of the optimum at R2/R1 = 2: g rises as r^2 up to r = {rc[i]:.3f} R1 and falls as 1/r^2 beyond; "
          f"two-piece closed form {two_piece(2.0)[0]:.4f} at {two_piece(2.0)[1]:.3f} R1")
    for n in (1000, 2000, 4000):
        print(f"   convergence at R2/R1 = 2 and 20, n = {n}: {weak_field_minimum(2.0, n)[0]:.5f}, {weak_field_minimum(20.0, n)[0]:.5f}")

    print("B. the paper's own shell, shift profile free (exact first-order flux, null energy condition)")
    print("   compactness | paper's profile v/C | best spline, 10 to 20 m: v/C (programme, dense re-read), gain | best spline, 8.5 to 21.5 m: the same")
    comps, res = [], {tag: [] for tag in INTERVALS}
    for fac in (1 / 3, 1 / 10, 1 / 30, 1 / 100):
        p = profile(fac)
        v0 = ceiling(p)[0]
        comps.append(p["C"])
        line = f"   {p['C']:.4f} | {v0 / p['C']:.4f}"
        for tag, (lo, hi) in INTERVALS.items():
            v_lp, v_dense, coef = best_shift_for(p, lo, hi)
            res[tag].append((v_dense / p["C"], coef))
            line += f" | {v_lp / p['C']:.4f}, {v_dense / p['C']:.4f}, {v_dense / v0:.2f}"
        print(line, flush=True)
    for tag, (lo, hi) in INTERVALS.items():
        out = HERE / f"best_profile_{tag}.csv"
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(f"interval_m,{lo},{hi},cubic B-spline with uniform knots; see best_profile.shift_function\n")
            f.write("compactness," + ",".join(f"{c:.6f}" for c in comps) + "\n")
            f.write("first_order_ceiling_v_over_C," + ",".join(f"{v:.5f}" for v, _ in res[tag]) + "\n")
            f.write("coefficient_index," + ",".join(f"coef_C{c:.4f}" for c in comps) + "\n")
            for i in range(len(res[tag][0][1])):
                f.write(f"{i}," + ",".join(f"{coef[i]:.10f}" for _, coef in res[tag]) + "\n")
        print("written:", out.name)


if __name__ == "__main__":
    main()
