"""WORK IN PROGRESS, unchecked, not published as a finding (started 22 December 2026, 15:50).

A family of metrics that would join the paper's wall and cabin to the photon-rocket exterior of note 22,
in retarded coordinates (u, r, theta, phi) that move with the shell, theta counted from the acceleration:

  ds^2 = -F du^2 - 2 E du dr - 2 eps A r^2 sin(theta) du dtheta + r^2 dtheta^2 + r^2 sin^2(theta) dphi^2,
  F = E^2 (1 - 2 mu/r) + 2 eps A E r cos(theta) - eps^2 A^2 r^2 sin^2(theta),

with E(r), A(r) and mu(r, u). Outside the matter E = 1, A = a, mu = m(u): Kinnersley's solution.
In the cabin E = N0, mu = 0, A = constant. eps counts the order in the acceleration.

This script only tests the family symbolically:
  1. cabin: all Riemann components vanish (the cabin is flat for any constant A);
  2. eps = 0, mu = mu(r): the static shell (mixed Einstein tensor diagonal);
  3. the Einstein tensor at first order in eps, for general E(r), A(r), mu(r, u).

Run:  .venv/Scripts/python work/rocket-wall/family_sympy.py
"""
import sympy as sp

u, r, th, ph, eps = sp.symbols("u r theta phi epsilon", real=True)
X = (u, r, th, ph)


def geometry(E, A, mu):
    F = E**2 * (1 - 2 * mu / r) + 2 * eps * A * E * r * sp.cos(th) - eps**2 * A**2 * r**2 * sp.sin(th) ** 2
    g = sp.zeros(4, 4)
    g[0, 0] = -F
    g[0, 1] = g[1, 0] = -E
    g[0, 2] = g[2, 0] = -eps * A * r**2 * sp.sin(th)
    g[2, 2] = r**2
    g[3, 3] = r**2 * sp.sin(th) ** 2
    gi = g.inv().applyfunc(sp.simplify)
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, c], X[b]) + sp.diff(g[d, b], X[c]) - sp.diff(g[b, c], X[d]))
                             for d in range(4)) / 2) for c in range(4)] for b in range(4)] for a in range(4)]

    def riem(a, b, c, d):  # R^a_bcd
        return sp.simplify(sp.diff(Gam[a][b][d], X[c]) - sp.diff(Gam[a][b][c], X[d])
                           + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(4)))

    return g, gi, riem


def einstein_mixed(g, gi, riem):
    ric = sp.Matrix(4, 4, lambda b, d: sp.simplify(sum(riem(a, b, a, d) for a in range(4))))
    R = sp.simplify(sum(gi[b, d] * ric[b, d] for b in range(4) for d in range(4)))
    G = ric - g * R / 2
    return (gi * G).applyfunc(sp.simplify)


def main():
    N0, Ac = sp.symbols("N0 A_c", positive=True)
    g, gi, riem = geometry(N0, Ac, sp.Integer(0))
    flat = all(riem(a, b, c, d) == 0 for a in range(4) for b in range(4) for c in range(4) for d in range(c + 1, 4))
    print("1. cabin (E = N0, mu = 0, A = constant): all 96 Riemann components vanish:", flat)

    E = sp.Function("E")(r)
    A = sp.Function("A")(r)
    mu = sp.Function("mu")(r, u)
    g, gi, riem = geometry(E, A, mu)
    Gm = einstein_mixed(g, gi, riem)
    G0 = Gm.subs(eps, 0).applyfunc(sp.simplify)
    G1 = Gm.applyfunc(lambda e: sp.simplify(sp.diff(e, eps).subs(eps, 0)))
    names = "u r theta phi".split()
    print("2. order zero, mixed Einstein tensor G^a_b (row a, column b), non-zero components:")
    for a in range(4):
        for b in range(4):
            if G0[a, b] != 0:
                print(f"   G0^{names[a]}_{names[b]} = {G0[a, b]}")
    print("3. first order in eps, mixed Einstein tensor, non-zero components:")
    for a in range(4):
        for b in range(4):
            if G1[a, b] != 0:
                print(f"   G1^{names[a]}_{names[b]} = {G1[a, b]}")


if __name__ == "__main__":
    main()
