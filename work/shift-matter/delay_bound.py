"""
delay_bound.py -- how much of the delay that its mass causes can the shift of a shell give back to light?

light_time.py answers this for the paper's shell (3.4 ns of 46.7 ns across 40 m). This script asks it for
every spherical design of the class of best_profile.py, part A: weak field, g_tx = -v S(r), pressures
neglected. It replaces a statement of the first version of light_time.py ("the delay across the shell is
at least twice 2GM/c^2"), which was wrong by a factor of two in the areal radius used here; the
independent check of note 19 found it.

Units G = c = 1; r is the areal radius of the paper's metric, ds^2 = -N^2 dt^2 + B dr^2 + r^2 dOmega^2
plus the shift.

Delay. A radial light ray has dt/dr = sqrt(B)/N = 1 + m(r)/r - Phi(r) in weak field, with m(r) the mass
inside r and Phi the potential, -Phi(r) = integral_r^infinity m/r'^2 dr'. Over the stretch (-L, L)
through the centre, with all the matter inside L, against the same stretch of flat space (2 L):

    D = 2 * integral_0^L (m/r - Phi) dr = 2 M + 4 * integral_0^L m(r)/r dr
      = integral over the mass of (2 + 4 ln(L/r)) dm.

A thin shell at R2 crossed between -R2 and R2 has D = 2M, one Schwarzschild radius of path; mass further
in adds to it. "Against flat space" depends on which radius measures the flat stretch: with the isotropic
radius the same thin shell has D = 4M. The areal radius is the one in which the shell has the
circumference 2 pi R2, and the one of light_time.py.

Gain. With g = -r S'(r) the one-way gain of light travelling along the shift is 2 v * integral of g dr.
The null energy condition with the pressures neglected, |q| <= rho/2, asks for a density of at least
(v / 8 pi) max(2 g / r^2, |g'| / r), that is dm >= (v/2) max(2 g, r |g'|) dr (best_profile.py). So

    gain / D  <=  2 * integral of g dr  /  integral of max(2 g, r |g'|) (1 + 2 ln(R2/r)) dr

for the stretch (-R2, R2), and the largest value over all g >= 0 between R1 and R2 is a linear programme.

Parts
  1. the delay formula against direct quadrature of the potential (uniform shell, thin shell), and against
     the exact light time through the released construction at compactness 1/100 and 1/3;
  2. the linear programme, for a range of R2/R1, with and without the weight 1 + 2 ln(R2/r);
  3. the same maximum a second way: the best member of a three-piece family, g rising as r^2 up to b,
     constant up to c, falling as 1/r^2 beyond (the pieces on which 2 g = r |g'| or g' = 0), found by a
     direct search over b and c. It is a design, so it can only be below or equal to the programme's value.

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\delay_bound.py
"""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog, minimize
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def delay_checks():
    print("1. the delay D = 2M + 4 * integral of m/r dr over (-L, L), against flat space")
    R1, R2, M = 10.0, 20.0, 1.0
    rho = M / (4 * np.pi / 3 * (R2 ** 3 - R1 ** 3))
    m = lambda r: 0.0 if r < R1 else (M if r > R2 else 4 * np.pi / 3 * rho * (r ** 3 - R1 ** 3))

    def phi(r):
        outer = quad(lambda s: 4 * np.pi * s * rho, max(r, R1), R2)[0] if r < R2 else 0.0
        return -(m(r) / r + outer)

    direct = 2 * quad(lambda r: m(r) / r - phi(r), 0, R2, points=[R1])[0]
    formula = 2 * M + 4 * quad(lambda r: m(r) / r, R1, R2)[0]
    print(f"   uniform shell, R2/R1 = 2, L = R2: potential integrated directly {direct:.6f} M; formula {formula:.6f} M "
          f"= {formula / 2:.4f} x (2M)")
    for c in (1e-2, 1e-4):
        print(f"   thin shell at R2, exact 2 R2 (1/sqrt(1 - 2M/R2) - 1) at 2M/R2 = {c:g}: {2 * (1 / np.sqrt(1 - c) - 1) / c:.6f} x (2M); "
              f"formula 1.000000 x (2M)")
    # the released construction: exact light time over (-L, L) against the weak-field formula with its own mass profile
    from circulation import profile
    for C in (1 / 100, 1 / 3):
        p = profile(C)
        r, N, B = p["r"], p["N"], p["B"]
        L = 30.0

        def upto(y, L):                                      # integral of y from 0 to L, y constant below the first node
            rr = np.append(r[r < L], L)
            return np.trapezoid(np.interp(rr, r, y), rr) + y[0] * r[0]

        exact = 2 * upto(np.sqrt(B) / N - 1.0, L)
        mass = r * (1.0 - 1.0 / B) / 2.0                     # m(r) from the radial metric, B = 1/(1 - 2m/r)
        ML = float(np.interp(L, r, mass))
        weak = 2 * ML + 4 * upto(mass / r, L)
        print(f"   the released construction at C = {C:.4f}, L = {L:.0f} m: exact delay {exact:.5f} m; weak-field formula with its own "
              f"m(r) {weak:.5f} m; ratio {exact / weak:.4f}")
    # the paper's point, exactly (p is the profile at C = 1/3): the numbers of light_time.py by a separate quadrature
    delay = 2 * upto(np.sqrt(B) / N - 1.0, 20.0)
    gain = 0.02 * 2 * (np.trapezoid(p["S"] / N ** 2, r) + p["S"][0] / N[0] ** 2 * r[0])
    flat = 0.02 * 2 * (np.trapezoid(p["S"], r) + p["S"][0] * r[0])
    print(f"   the paper's shell (C = 1/3, shift 0.02), exact: one-way gain {gain:.3f} m, delay between -20 and 20 m {delay:.3f} m, "
          f"ratio {gain / delay:.4f}")
    print(f"   strong field raises both: the gain by {gain / flat:.2f} (the weight 1/N^2), the delay by {exact / weak:.2f} against the "
          f"weak-field formula")


def programme(ratio, n=1500, weight=True):
    """Largest 2 * int g dr subject to int max(2g, r|g'|) w dr + (jumps at R1 and R2) = 1, with R2 = 1."""
    u = np.linspace(-np.log(ratio), 0.0, n + 1)
    r = np.exp(u)
    rm, dr = np.sqrt(r[:-1] * r[1:]), np.diff(r)
    w = 1 + 2 * np.log(1 / rm) if weight else np.ones(n)
    wn = 1 + 2 * np.log(1 / r) if weight else np.ones(n + 1)
    nv = (n + 1) + n                                          # g at the nodes, cost c of each cell
    rows, cols, vals = [], [], []
    k = 0
    for i in range(n):
        for a, b in (((i, w[i] * dr[i]), (i + 1, w[i] * dr[i])),          # c_i >= integral of 2 g w over the cell
                     ((i + 1, rm[i] * w[i]), (i, -rm[i] * w[i])),          # c_i >= +(g_{i+1} - g_i) r w
                     ((i, rm[i] * w[i]), (i + 1, -rm[i] * w[i]))):         # c_i >= -(g_{i+1} - g_i) r w
            rows += [k, k, k]
            cols += [a[0], b[0], n + 1 + i]
            vals += [a[1], b[1], -1.0]
            k += 1
    A_ub = coo_matrix((vals, (rows, cols)), shape=(k, nv)).tocsr()
    a_eq = np.zeros(nv)
    a_eq[n + 1:] = 1.0
    a_eq[0], a_eq[n] = r[0] * wn[0], r[n] * wn[n]             # the jump from zero at R1 and back to zero at R2
    obj = np.zeros(nv)
    obj[:n] += dr
    obj[1:n + 1] += dr                                        # 2 * trapezoid of g
    lp = linprog(-obj, A_ub=A_ub, b_ub=np.zeros(k), A_eq=a_eq[None, :], b_eq=[1.0], bounds=(0, None), method="highs")
    assert lp.status == 0, lp.message
    return -lp.fun


def family(ratio):
    """Best gain / D in the family g = (r/b)^2 up to b, 1 up to c, (c/r)^2 beyond, R1 = 1/ratio, R2 = 1."""
    R1 = 1.0 / ratio
    w = lambda r: 1 + 2 * np.log(1 / r)

    def value(par):
        b, c = np.clip(par[0], R1, 1.0), np.clip(par[1], R1, 1.0)
        if c < b:
            b = c
        g = lambda r: (r / b) ** 2 if r < b else (1.0 if r <= c else (c / r) ** 2)
        pts = sorted({b, c} - {R1, 1.0})
        gain = 2 * quad(g, R1, 1.0, points=pts or None, limit=200)[0]
        cost = quad(lambda r: 2 * g(r) * w(r), R1, 1.0, points=pts or None, limit=200)[0]
        cost += R1 * w(R1) * g(R1) + 1.0 * g(1.0)            # the two jumps
        return gain / cost

    best = (0.0, None)
    grid = np.exp(np.linspace(np.log(R1), 0.0, 25))
    for b in grid:
        for c in grid:
            if c >= b:
                val = value((b, c))
                if val > best[0]:
                    best = (val, (b, c))
    res = minimize(lambda par: -value(par), best[1], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=4000))
    b, c = sorted(np.clip(res.x, R1, 1.0))
    return -res.fun, b, c


def main():
    delay_checks()
    print("2. linear programme over all g >= 0 between R1 and R2 (1500 cells, logarithmic in r)")
    print("3. the three-piece family, best b and c (in units of R2)")
    print("   R2/R1 | gain / (2M), programme | gain / D, programme | gain / D, family | b/R2 (the value hardly depends on c)")
    for ratio in (1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0, 1000.0):
        fam, b, c = family(ratio)
        print(f"   {ratio:6.1f} | {programme(ratio, weight=False):.4f} | {programme(ratio):.4f} | {fam:.4f} | {b:.3f}", flush=True)
    print("   resolution of the programme at R2/R1 = 100 (500, 1000, 2000, 3000 cells): "
          + ", ".join(f"{programme(100.0, n=k):.5f}" for k in (500, 1000, 2000, 3000)))
    print("   so for every design of this class in weak field: the one-way gain is below 2GM/c^2, and below 0.41 of the delay that")
    print("   the mass causes between -R2 and R2 (0.32 at R2/R1 = 2). Not shown for strong field, where both are larger (part 1).")


if __name__ == "__main__":
    main()
