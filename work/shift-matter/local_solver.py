"""
local_solver.py -- the stress-energy of a shell with any shift profile, computed on this machine.

Second implementation for everything in this folder that is not one of the exported WarpFactory cases.
The metric of the paper's construction,

    g_tt = -N(r)^2,   g_ij = delta_ij + (B(r) - 1) x_i x_j / r^2,   g_tx = -v S(r),

is written as a JAX function of the coordinates, with N, B and S as cubic splines through the 1D
profiles (work/shell/replicate_profiles.py for N and B; any S). warpax 1.5.1 differentiates it exactly
(geometry.compute_curvature_chain: no finite differences) and decides the four energy conditions over
all observers (energy_conditions.certify_point_lmi, the S-lemma test of work/matrix/exact_conditions.py).

Modes
  validate   the paper's own profiles at exported shifts, compared point by point with WarpFactory's
             slices (work/matrix/run-fine): coordinate components of T^{mu nu}, and the worst margins.
  ceiling    the largest shift at which all four conditions hold on the central plane, by bisection,
             for the paper's S and for the optimised S of best_profile.py (best_profile_strict.csv, best_profile_wide.csv).

Usage (repository root):
  .venv\\Scripts\\python work\\shift-matter\\local_solver.py validate
  .venv\\Scripts\\python work\\shift-matter\\local_solver.py ceiling
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "matrix"))
from circulation import FACTORS, load_slice, profile  # noqa: E402
from exact_conditions import wf_eulerian_matrix  # noqa: E402
from warpax.energy_conditions import certify_point_lmi  # noqa: E402
from warpax.geometry.geometry import compute_curvature_chain  # noqa: E402

TAU = 1e-4                    # margin, in units of rho0, below which a condition counts as violated (as in work/matrix)
CONDS = ("nec", "wec", "sec", "dec")


def spline_table(r, f, r_lo=0.2, r_hi=40.0, n=8000):
    """Uniform-grid cubic spline coefficients (4, n-1) for evaluation inside JAX."""
    x = np.linspace(max(r_lo, r[0]), min(r_hi, r[-1]), n)
    cs = CubicSpline(x, CubicSpline(r, f)(x))          # never linear interpolation: curvature needs second derivatives
    return x[0], x[1] - x[0], jnp.asarray(cs.c)


def spline_eval(tab, r):
    r0, h, c = tab
    n = c.shape[1]
    u = jnp.clip((r - r0) / h, 0.0, n - 1e-9)
    i = jnp.floor(u).astype(jnp.int32)
    dx = (u - i) * h
    return ((c[0, i] * dx + c[1, i]) * dx + c[2, i]) * dx + c[3, i]


def make_metric(tabs):
    """tabs = (N, B, S) spline tables. Returns metric_fn(coords, v)."""
    tN, tB, tS = tabs

    def metric(coords, v):
        x, y, z = coords[1], coords[2], coords[3]
        r = jnp.sqrt(x * x + y * y + z * z + 1e-30)
        N, B, S = spline_eval(tN, r), spline_eval(tB, r), spline_eval(tS, r)
        n = jnp.stack([x, y, z]) / r
        gam = jnp.eye(3) + (B - 1.0) * jnp.outer(n, n)
        g = jnp.zeros((4, 4))
        g = g.at[0, 0].set(-N * N)
        g = g.at[1:, 1:].set(gam)
        g = g.at[0, 1].set(-v * S)
        g = g.at[1, 0].set(-v * S)
        return g

    return metric


def make_evaluator(tabs):
    metric = make_metric(tabs)

    def one(coords, v):
        res = compute_curvature_chain(lambda c: metric(c, v), coords)
        m = certify_point_lmi(res.stress_energy, res.metric)
        return res.stress_energy, res.metric, jnp.stack([m[k] for k in CONDS])

    return jax.jit(jax.vmap(one, in_axes=(0, None)))


def plane_points(x, y, r_lo=0.5, r_hi=29.5):
    X, Y = np.meshgrid(x, y, indexing="ij")
    r = np.hypot(X, Y)
    m = (r > r_lo) & (r < r_hi)
    pts = np.stack([np.zeros(m.sum()), X[m], Y[m], np.zeros(m.sum())], axis=1)
    return pts, m


def evaluate(ev, pts, v, chunk=4096):
    T, g, mg = [], [], []
    for s in range(0, len(pts), chunk):
        p = pts[s:s + chunk]
        pad = chunk - len(p)
        if pad:
            p = np.concatenate([p, np.repeat(p[-1:], pad, axis=0)])
        t, gg, m = ev(jnp.asarray(p), v)
        k = chunk - pad
        T.append(np.asarray(t)[:k]); g.append(np.asarray(gg)[:k]); mg.append(np.asarray(m)[:k])
    return np.concatenate(T), np.concatenate(g), np.concatenate(mg)


def tables_for(p, S_fn=None):
    """Spline tables for N, B and S. S_fn: a function of r for another shift profile (default: the paper's)."""
    tN, tB, tS = spline_table(p["r"], p["N"]), spline_table(p["r"], p["B"]), spline_table(p["r"], p["S"])
    if S_fn is not None:
        r0, h, c = tS
        x = r0 + h * np.arange(c.shape[1] + 1)
        tS = (r0, h, jnp.asarray(CubicSpline(x, S_fn(x)).c))
    return tN, tB, tS


def validate():
    print("validate: warpax autodiff on the spline metric against WarpFactory's exported slices (central plane)")
    print("   case | compactness | shift | points | largest |T^{mu nu} difference| / rho0 | rms / rho0 | worst margins / rho0, here: nec wec sec dec")
    for f, b in ((1, 1), (1, 5), (1, 8), (1, 9), (4, 5), (4, 8)):
        p = profile(FACTORS[f])
        s = load_slice(f, b)
        ev = make_evaluator(tables_for(p))
        x, y = s["X"][:, 0], s["Y"][0, :]
        pts, m = plane_points(x, y)
        T_dn, g, mg = evaluate(ev, pts, s["beta"])
        gi = np.linalg.inv(g)
        T_up = np.einsum("nab,nbc,ncd->nad", gi, T_dn, gi)
        gs = s["g"][m]
        M = wf_eulerian_matrix(gs)
        T_wf = np.einsum("nia,nab,njb->nij", M, s["T"][m], M)
        d = np.abs(T_up - T_wf).max(axis=(1, 2)) / s["rho0"]
        dg = np.abs(g - gs).max()
        worst = mg.min(axis=0) / s["rho0"]
        print(f"   f{f}_b{b} | {p['C']:.4f} | {s['beta']:.5f} | {len(pts)} | {d.max():.2e} | {np.sqrt((d ** 2).mean()):.2e} | "
              + " ".join(f"{w:+.4f}" for w in worst) + f" | largest metric difference {dg:.1e}")


def largest_shift(ev, pts, rho0, lo, hi, steps=14):
    """Bisection on v: all four conditions hold at every point (margin above -TAU rho0)."""
    ok = lambda v: evaluate(ev, pts, v)[2].min() >= -TAU * rho0
    if not ok(lo):
        return np.nan
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def ceiling_mode():
    from best_profile import load_best, shift_function
    from circulation import ceiling as first_order_ceiling
    x = np.arange(0.1, 29.6, 0.2)                    # one quadrant: the conditions are symmetric under x -> -x and y -> -y
    pts, _ = plane_points(x, x)
    print("ceiling: largest shift with all four energy conditions satisfied on the central plane (0.2 m grid, margin -1e-4 rho0)")
    paper, rows = {}, []
    for tag in ("strict", "wide"):
        (r_lo, r_hi), comp, predicted, coef = load_best(tag)
        print(f"   optimised S between {r_lo} and {r_hi} m ({tag})")
        print("   compactness | paper's S: v/C, first-order prediction | optimised S: v/C, first-order prediction | gain")
        for k, (f, fac) in enumerate(FACTORS.items()):
            p = profile(fac)
            rho0 = p["rho0"]
            if f not in paper:
                paper[f] = (largest_shift(make_evaluator(tables_for(p)), pts, rho0, 0.0, 0.2 * p["C"]), first_order_ceiling(p)[0])
            v0, v0_first = paper[f]
            v1 = largest_shift(make_evaluator(tables_for(p, shift_function(r_lo, r_hi, coef[:, k]))), pts, rho0, 0.0, 0.4 * p["C"])
            rows.append((tag, r_lo, r_hi, p["C"], v0 / p["C"], v0_first / p["C"], v1 / p["C"], predicted[k], v1 / v0))
            print(f"   {p['C']:.4f} | {v0 / p['C']:.4f}, {v0_first / p['C']:.4f} | {v1 / p['C']:.4f}, {predicted[k]:.4f} | {v1 / v0:.2f}", flush=True)
    out = HERE / "ceiling_3d.csv"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("interval,r_lo_m,r_hi_m,compactness,paper_S_ceiling_over_C,paper_S_first_order,optimised_S_ceiling_over_C,"
                 "optimised_S_first_order,gain\n")
        for row in rows:
            fh.write(",".join(t if isinstance(t, str) else f"{t:.5f}" for t in row) + "\n")
    print("written:", out.name)


if __name__ == "__main__":
    {"validate": validate, "ceiling": ceiling_mode}[sys.argv[1]]()
