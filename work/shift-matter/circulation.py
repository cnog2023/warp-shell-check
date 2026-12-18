"""
circulation.py -- the flow of energy that a shift requires, from an exact formula and from the 3D solver.

A stationary metric can be written ds^2 = -N^2 (dt - w_i dx^i)^2 + h_ij dx^i dx^j. Einstein's equations
then give, with no approximation (Landau and Lifshitz II, problem to section 95),

    T^i_0 / N  =  + 1/(16 pi G N^2)  D_j ( N^3 f^ij ),      f = dw,

so the energy flux measured by observers at rest relative to the shell, q^i = -T^i_0 / N, is the curl of
(N^3 x twist). Two consequences used below: the flux is divergence-free, it runs in closed loops; and if
the matter is at rest (q = 0 everywhere) the twist vanishes and there is no shift.

For the Fuchs shell g_0x = -v S(r), N^2 = exp(2a) and g_rr = B depend on r only. With s(r) = S / N^2,
to first order in v, in orthonormal components along r and theta (theta from the +x axis), G = c = 1:

    q_r     = - v/(8 pi)  N s' cos(theta) / (sqrt(B) r)
    q_theta = + v/(16 pi) sin(theta) / (N^2 sqrt(B) r)  d/dr ( r N^3 s' / sqrt(B) )

The null energy condition holds at a point when rho + p_n - 2 q.n >= 0 for every direction n, so the
largest shift the point can carry is min over n of (rho + p_n) / (2 (q/v).n). The minimum over the shell
is the ceiling, predicted here from the 1D profiles alone.

The script
  1. rebuilds the 1D construction (work/shell/replicate_profiles.py) and the smoothed shift profile S(r);
  2. compares q with the 3D solver's -T^i_0/N on the exported slices (run-fine, shift 0.02 C);
  3. predicts the ceiling at each compactness and compares it with the threshold found by interpolating
     the solver's stress-energy between the exported shifts;
  4. prints how much energy circulates, and how fast the matter moves relative to the shell.

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\circulation.py
"""
import functools
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "shell"))
sys.path.insert(0, str(HERE.parent / "matrix"))
import replicate_profiles as rp  # noqa: E402
from analyse_matrix import eulerian_tensor  # noqa: E402
from exact_conditions import wf_eulerian_matrix  # noqa: E402

G, c = rp.G, rp.c
FACTORS = {1: 1 / 3, 2: 1 / 10, 3: 1 / 30, 4: 1 / 100}
EDGE = 2


def compact_sigmoid(r, R1=10.0, R2=20.0, sigma=0.0, Rbuff=0.0):
    """Port of WarpFactory's compactSigmoid.m: 1 in the cavity, 0 outside."""
    out = np.zeros_like(r)
    out[r <= R1 + Rbuff] = 1.0
    w = (r > R1 + Rbuff) & (r < R2 - Rbuff)
    e = (R2 - R1 - 2 * Rbuff) * (sigma + 2) / 2 * (1 / (r[w] - R2 + Rbuff) + 1 / (r[w] - R1 - Rbuff))
    out[w] = 1 - 1 / (np.exp(np.clip(e, -700, 700)) + 1)
    return out


@functools.lru_cache(maxsize=None)
def profile(factor, smoothFactor=4000):
    """Geometric-unit (1/m^2) profiles of the static shell and the smoothed shift, on a thinned radius."""
    d = rp.build(factor=factor, smoothFactor=smoothFactor)
    r = d["r_m"]
    S = rp.matlab_smooth(rp.matlab_smooth(compact_sigmoid(r), smoothFactor), smoothFactor)
    k = slice(200, None, 20)                                   # dr = 8.7 mm after thinning
    r, S = r[k], S[k]
    rho = G * d["rhosmooth_kg_m3"][k] / c ** 2
    pr = G * d["Psmooth_Pa"][k] / c ** 4
    a = 0.5 * np.log(-d["A_g00"][k])
    B = d["B_grr"][k]
    pt = pr + 0.5 * r * (np.gradient(pr, r) + (rho + pr) * np.gradient(a, r))
    return dict(r=r, S=S, rho=rho, pr=pr, pt=pt, N=np.exp(a), B=B, C=2 * G * d["m"] / (20.0 * c ** 2),
                M=G * d["M_kg"][-1] / c ** 2, rho0=rho.max())


def flux(p):
    """q_r / (v cos) and q_theta / (v sin), orthonormal, 1/m^2."""
    r, N, sB = p["r"], p["N"], np.sqrt(p["B"])
    s1 = np.gradient(p["S"] / N ** 2, r)
    g = r * N ** 3 * s1 / sB
    return -N * s1 / (8 * np.pi * sB * r), np.gradient(g, r) / (16 * np.pi * N ** 2 * sB * r), g


def ceiling(p, n_th=181, n_dir=721, floor=1e-3):
    """min over the shell of (rho + p_n) / (2 (q/v).n); cells with rho below floor*rho0 are skipped."""
    qr, qt, _ = flux(p)
    keep = (p["rho"] > floor * p["rho0"]) & (p["r"] < 26)
    r, rho, pr, pt, qr, qt = (x[keep] for x in (p["r"], p["rho"], p["pr"], p["pt"], qr, qt))
    al = np.linspace(0, 2 * np.pi, n_dir)[None, :]
    best = (np.inf, None, None)
    for th in np.linspace(0, np.pi / 2, n_th):
        q = qr[:, None] * np.cos(th) * np.cos(al) + qt[:, None] * np.sin(th) * np.sin(al)
        num = rho[:, None] + pr[:, None] * np.cos(al) ** 2 + pt[:, None] * np.sin(al) ** 2
        with np.errstate(divide="ignore", invalid="ignore"):
            v = np.where(q > 0, num / (2 * q), np.inf)
        i = np.unravel_index(np.argmin(v), v.shape)
        if v[i] < best[0]:
            best = (float(v[i]), float(r[i[0]]), float(np.degrees(th)))
    return best


# ------------------------------------------------------------------ the 3D solver's side
def load_slice(f, b, run="run-fine"):
    s = loadmat(ROOT / "work" / "matrix" / run / f"slice_f{f}_b{b}.mat", squeeze_me=True)
    sl = slice(EDGE, -EDGE)
    X, Y = np.meshgrid(np.asarray(s["x"])[sl], np.asarray(s["y"])[sl], indexing="ij")
    g = np.zeros(X.shape + (4, 4))
    for i, j, key in [(0, 0, "g00"), (0, 1, "g01"), (1, 1, "g11"), (1, 2, "g12"), (2, 2, "g22"), (3, 3, "g33")]:
        g[..., i, j] = g[..., j, i] = np.asarray(s[key], dtype=float)[sl, sl]
    T = eulerian_tensor(s, EDGE).reshape(X.shape + (4, 4)) * G / c ** 4       # 1/m^2
    return dict(X=X, Y=Y, g=g, T=T, beta=float(s["beta"]), rho0=float(s["rho0"]) * G / c ** 4)


def static_flux(s):
    """Energy flux measured by observers at rest relative to the shell, from the solver's stress-energy.

    Exact: the frame tensor is taken back to coordinate components with WarpFactory's own tetrad
    (exact_conditions.wf_eulerian_matrix), q^i = -T^i_0 / sqrt(-g_00), and the result is projected on the
    unit radial and tangential directions of the static observers' rest space h_ij = g_ij - g_0i g_0j / g_00.
    Returns q_r, q_theta (theta from the +x axis, 0..pi on both sides of the axis) and r, cos(theta), sin(theta).
    """
    shape = s["X"].shape
    g = s["g"].reshape(-1, 4, 4)
    T = s["T"].reshape(-1, 4, 4)
    M = wf_eulerian_matrix(g)
    Tc = np.einsum("nia,nab,njb->nij", M, T, M)                      # T^{mu nu}, coordinate components
    q = -np.einsum("nib,nb->ni", Tc[:, 1:, :], g[:, :, 0]) / np.sqrt(-g[:, 0, 0])[:, None]
    h = g[:, 1:, 1:] - np.einsum("ni,nj->nij", g[:, 0, 1:], g[:, 0, 1:]) / g[:, 0, 0][:, None, None]
    x, y = s["X"].ravel(), s["Y"].ravel()
    r = np.hypot(x, y)
    n = np.stack([x / r, y / r, np.zeros_like(r)], axis=1)
    t = np.stack([-np.abs(y) / r, x / r * np.sign(y), np.zeros_like(r)], axis=1)   # e_theta, mirrored below the axis
    proj = lambda e: np.einsum("nij,ni,nj->n", h, q, e) / np.sqrt(np.einsum("nij,ni,nj->n", h, e, e))
    return proj(n).reshape(shape), proj(t).reshape(shape), r.reshape(shape), (x / r).reshape(shape), (np.abs(y) / r).reshape(shape)


def matter_velocity(s):
    """Velocity of the matter relative to observers at rest in the shell, per cell of a slice, from the solver's
    stress-energy: the timelike eigenvector u of T^mu_nu (coordinate components) is the matter's rest frame, and
    its Lorentz factor for the observer at rest is -u_t / sqrt(-g_tt). Returns the speed (share of c) and the
    signs of u^x and u^y; nan where the stress-energy is negligible or has no rest frame."""
    shape = s["X"].shape
    g = s["g"].reshape(-1, 4, 4)
    T = s["T"].reshape(-1, 4, 4)
    M = wf_eulerian_matrix(g)
    Tm = np.einsum("nia,nab,njb,njk->nik", M, T, M, g)               # T^mu_nu
    lam, vec = np.linalg.eig(Tm)
    V = vec.real.transpose(0, 2, 1)
    norms = np.einsum("nki,nij,nkj->nk", V, g, V)
    real = np.all(np.abs(lam.imag) < 1e-8 * (np.abs(lam.real).max(axis=1, keepdims=True) + 1e-300), axis=1)
    ok = real & ((norms < 0).sum(axis=1) == 1) & (np.abs(T).max(axis=(1, 2)) > 1e-3 * s["rho0"])
    U = V[np.arange(len(V)), np.argmax(norms < 0, axis=1)]
    U = U * np.where(U[:, :1] < 0, -1.0, 1.0)
    with np.errstate(invalid="ignore", divide="ignore"):
        U = U / np.sqrt(-np.einsum("ni,nij,nj->n", U, g, U))[:, None]
        gam = -np.einsum("nj,nj->n", g[:, 0, :], U) / np.sqrt(-g[:, 0, 0])
        speed = np.sqrt(np.clip(1 - 1 / gam ** 2, 0, None))
    speed[~ok] = np.nan
    return speed.reshape(shape), np.sign(U[:, 1]).reshape(shape), np.sign(U[:, 2]).reshape(shape)


def abeam_speed(f=1, b=5):
    """Radius and signed speed of the matter (forward positive) on the line through the centre at right angles to the shift."""
    s = load_slice(f, b)
    speed, sx, _ = matter_velocity(s)
    i = int(np.argmin(np.abs(s["X"][:, 0])))
    keep = s["Y"][i] > 0
    return s["Y"][i][keep], (speed * sx)[i][keep]


def solver_threshold(f, n_dir=2881):
    """Shift at which the null condition first fails in the solver's own stress-energy, interpolating
    T(v) through the three exported shifts 0, 0.06 C and 0.09 C (quadratic in v)."""
    A, Bb, D = (load_slice(f, b) for b in (1, 5, 8))
    v1, v2 = Bb["beta"], D["beta"]
    T0 = A["T"]
    d1, d2 = (Bb["T"] - T0) / v1, (D["T"] - T0) / v2
    T2 = (d2 - d1) / (v2 - v1)
    T1 = d1 - T2 * v1
    r = np.hypot(A["X"], A["Y"])
    m = (r > 9) & (r < 21)
    al = np.linspace(0, 2 * np.pi, n_dir)
    n = np.stack([np.cos(al), np.sin(al)])
    t0, t1, t2 = (t[m][:, :3, :3] for t in (T0, T1, T2))

    def worst(v):
        t = t0 + v * t1 + v * v * t2
        f_ = (t[:, 0, 0][:, None] - 2 * (t[:, 0, 1:] @ n) + np.einsum("nij,id,jd->nd", t[:, 1:, 1:], n, n))
        i = np.unravel_index(np.argmin(f_), f_.shape)
        return f_[i] / A["rho0"], r[m][i[0]]

    lo, hi = v2, v2 * 1.2
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if worst(mid)[0] < -1e-6:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi), worst(hi)[1]


def main():
    print("1. energy flux q at rest relative to the shell, exact formula against the 3D solver (shift 0.02 C)")
    print("   compactness | largest |q| formula | solver | rms difference / largest | largest difference / largest")
    for f, fac in FACTORS.items():
        p = profile(fac)
        qr, qt, _ = flux(p)
        s = load_slice(f, 2)
        Sr, St, r, co, si = static_flux(s)
        Fr = s["beta"] * np.interp(r, p["r"], qr) * co
        Ft = s["beta"] * np.interp(r, p["r"], qt) * si
        m = (r > 8) & (r < 24)
        big = np.hypot(Fr, Ft)[m].max()
        err = np.hypot(Sr - Fr, St - Ft)[m]
        print(f"   {p['C']:.4f} | {big / s['rho0']:.5f} rho0 | {np.hypot(Sr, St)[m].max() / s['rho0']:.5f} rho0 | "
              f"{np.sqrt((err ** 2).mean()) / big:.2e} | {err.max() / big:.2e}")
    print("2. the ceiling on the shift: predicted from the 1D profiles, against the 3D solver")
    print("   compactness | predicted v/C | at r, angle from the motion | solver v/C | at r | exported bracket")
    for f, fac in FACTORS.items():
        p = profile(fac)
        v, r0, th = ceiling(p)
        vs, rs = solver_threshold(f)
        print(f"   {p['C']:.4f} | {v / p['C']:.4f} | {r0:.2f} m, {th:.0f} deg | {vs / p['C']:.4f} | {rs:.1f} m | 0.09 to 0.10")

    print("3. how much circulates at the paper's point (compactness 1/3, shift 0.02)")
    p = profile(1 / 3)
    qr, qt, g = flux(p)
    v = 0.02
    turn = np.argmax(np.abs(g))
    rate = v / 8 * np.abs(g[turn]) * c ** 5 / G                   # Killing energy per second through the half-plane ring
    M = p["M"] * c ** 2 / G
    print(f"   forward inside r = {p['r'][turn]:.2f} m, back outside it, at right angles to the motion")
    print(f"   energy circulating: {rate:.3e} W = {rate / c ** 2:.3e} kg/s; shell mass {M:.3e} kg; "
          f"one turnover of the whole mass every {M / (rate / c ** 2):.2e} s")
    print("4. how fast the matter moves relative to the shell (rest frame of the solver's stress-energy, observers at rest in the shell)")
    print("   compactness | shift / C | fastest anywhere in the plane | on the line at right angles to the shift: forward, at r | backward, at r")
    for f, b in [(f, b) for f in (1, 4) for b in range(2, 9)]:
        s = load_slice(f, b)
        speed = matter_velocity(s)[0]
        rr, u = abeam_speed(f, b)
        i, j = int(np.nanargmax(u)), int(np.nanargmin(u))
        Cc = profile(FACTORS[f])["C"]
        print(f"   {Cc:.4f} | {s['beta'] / Cc:.2f} | {np.nanmax(speed):.3f} c | {u[i]:.3f} c at {rr[i]:.1f} m | {-u[j]:.3f} c at {rr[j]:.1f} m")


if __name__ == "__main__":
    main()
