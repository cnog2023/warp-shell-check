"""Le's elastic shell at rising compactness: how far does the benchmark material carry it?

Reuses, unmodified and at run time, the constitutive law and the structure equations of warpax's
example 11 (repos/warpax/examples/11_elastic_shell.py, MIT, An T. Le): the part of that file above
`def elastic` is executed in memory with the relaxed energy density m0 multiplied by a factor. The
bulk and shear moduli stay at m0/5 and m0/10 as in the benchmark, so the material is the same and
only the strength of gravity changes (lengths are fixed at 10 and 20, G = c = 1).
The shooting on the inner tangential stretch is ours: same equations, a wider bracket, and none of
the benchmark's assertions (small strain, causality, dominant energy condition), which are reported
as numbers instead.

Usage (repository root):  .venv\\Scripts\\python work\\elastic\\elastic_compactness_scan.py
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "repos" / "warpax" / "examples" / "11_elastic_shell.py"
SCRATCH = ROOT / "work" / "elastic" / "_le_copy" / "examples" / "11_elastic_shell.py"


def load(factor):
    src = SRC.read_text(encoding="utf-8")
    head = src[: src.index("def elastic(")]
    assert "m0 = 1e-6" in head
    head = head.replace("m0 = 1e-6", f"m0 = {1e-6 * factor!r}")
    ns = {"__file__": str(SCRATCH), "__name__": "le_head"}
    exec(compile(head, str(SRC), "exec"), ns)
    return ns


def solve(ns, tol=1e-10, step=0.05):
    rhs, initial, cons, m0 = ns["rhs"], ns["initial"], ns["constitutive"], ns["m0"]

    def integrate(b0, dense=False):
        return solve_ivp(rhs, (10, 20), initial(b0), rtol=tol, atol=tol * 1e-3, dense_output=dense, max_step=step)

    def outer(b0):
        try:
            sol = integrate(b0)
        except (ValueError, FloatingPointError):
            return np.nan
        if not sol.success:
            return np.nan
        rad, _, nr, _ = sol.y[:, -1]
        return cons(nr, 20 / rad)[1] / m0

    grid = np.linspace(0.99, 1.60, 62)
    vals = [outer(x) for x in grid]
    root = None
    for x0, x1, v0, v1 in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
        if np.isfinite(v0) and np.isfinite(v1) and v0 * v1 < 0:
            root = brentq(outer, x0, x1, xtol=1e-13)
            break
    if root is None:
        return None
    sol = integrate(root, True)
    R = np.linspace(10, 20, 2001)
    rad, m, nr, phi = sol.sol(R)
    nt = R / rad
    rho, pr, pt, pa, _ = cons(nr, nt)
    M, bface = m[-1], rad[-1]
    C = 2 * M / bface
    cr2 = nr * pa / (rho + pr)
    return dict(C=C, max2m=float(np.max(2 * m / rad)), a=rad[0], b=bface, M=M, inner_nt=root,
                nr=(nr.min(), nr.max()), nt=(nt.min(), nt.max()),
                lapse=float(np.exp(phi[0] - phi[-1] + 0.5 * np.log(1 - 2 * M / bface))),
                peak=float(pt.max() / rho.max()), dec=float(np.min(rho - np.maximum(abs(pr), abs(pt))) / rho.max()),
                cr2=(float(cr2.min()), float(cr2.max())), traction=float(pr[-1] / m0))


def main():
    print("factor on m0 | compactness 2M/b | max 2m/r | faces a, b | inner n_t | n_r range | cavity lapse | "
          "peak p_t/peak rho | same / compactness | DEC margin / peak rho | radial sound speed^2 range")
    for f in (1, 3, 10, 30, 60, 100, 150, 200, 300):
        try:
            o = solve(load(f))
        except Exception as e:  # report and go on: this is an exploration, not a benchmark
            print(f"{f} | failed: {type(e).__name__}: {e}")
            continue
        if o is None:
            print(f"{f} | no equilibrium found with inner tangential stretch between 0.99 and 1.60")
            continue
        print(f"{f} | {o['C']:.4e} | {o['max2m']:.4e} | {o['a']:.4f}, {o['b']:.4f} | {o['inner_nt']:.5f} | "
              f"{o['nr'][0]:.4f} to {o['nr'][1]:.4f} | {o['lapse']:.5f} | {o['peak']:.4e} | {o['peak'] / o['C']:.3f} | "
              f"{o['dec']:.3f} | {o['cr2'][0]:.3f} to {o['cr2'][1]:.3f}")


if __name__ == "__main__":
    main()
