"""
spin_up.py -- the paper's shell while its shift is switched on.

The paper's metric (comoving coordinates; units G = c = 1, lengths in metres, t = c x the time of a far-away clock),

    g_tt = -N(r)^2,   g_ij = delta_ij + (B(r) - 1) x_i x_j / r^2,   g_tx = -v S(r),

with the constant v replaced by a function of time v(t): a sequence through the paper's own solutions, one shift after
another. N, B and S are the 1D profiles of work/shell/replicate_profiles.py at compactness 1/3, the same tables as in
work/shift-matter. S is exactly zero beyond 21.6 m, so out there the metric does not depend on time: the shell's place
and its exterior field are kept by construction, they are not a result.

Parts
  1. symbolic (sympy): in the cabin (N = N0, B = 1, S = 1) the metric is flat for every v(t); a body that was at rest
     moves as x = x0 + integral of v dt; a body held at fixed x has the proper acceleration v' / (N0 sqrt(N0^2 + v^2)).
  2. the numbers that follow for the paper's shell and shift.
  3. numeric (warpax): a free body followed through a switch-on by integrating the geodesic equation in the 3D metric,
     against the law of part 1.
  4. numeric (warpax): the stress-energy while the shift changes, minus that of the stationary solution with the same
     shift, against the closed form   dS_ij = -lam (K_ij - h_ij K) / (8 pi alpha),   lam = (v'/v) N^2 / alpha^2,
     with energy density and momentum density unchanged (K_ij: extrinsic curvature of the slices of constant t,
     h_ij: their metric, alpha: the lapse).
  5. the size of that extra stress in the wall, and the fastest change at which all four energy conditions still hold
     on the central plane (warpax, all observers).
  6. the figure spin_up.png.
  7. how uniform the cabin of the replica is.

The last line of part 1, parts 3b and 4b and the last two lines of part 5 repeat the switch-on with the wall's clock
rates tilted while the shift
changes: the lapse multiplied by 1 + s eps x S(r), eps = v'/(N0^2 + v^2). Start, end, the slices' metric, the shift
and the exterior are the same; for s = 1 a body at the centre does not move at all. This second history was found by
the independent check of note 20 (its section 11) and is recomputed here.

Part 5 finds the fastest change twice: with warpax's test over all observers on the stress-energy warpax differentiates
from the changing metric, and from the stationary stress-energy plus the closed form of part 4 with each condition
decided from the eigenvalues of T^a_b.

Usage (repository root):  .venv\\Scripts\\python work\\spin-up\\spin_up.py
"""
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
SM = HERE.parent / "shift-matter"
sys.path.insert(0, str(SM))
from circulation import G, c, profile  # noqa: E402
from local_solver import CONDS, TAU, make_metric, plane_points, spline_eval, tables_for  # noqa: E402
from warpax.energy_conditions import certify_point_lmi  # noqa: E402
from warpax.geodesics.integrator import integrate_geodesic  # noqa: E402
from warpax.geometry.geometry import compute_curvature_chain  # noqa: E402

V = 0.02                      # the paper's shift
G_EARTH = 9.80665             # m/s^2
DAY = 86400.0
T0, T_RAMP = 5.0, 200.0       # the fast switch-on of part 3: starts at t = 5 m, lasts 200 m of light travel (667 ns)
START = np.array([0.0, -1.0, 0.5, 0.2])


def smooth(u):
    """A step from 0 to 1 with two continuous derivatives."""
    u = jnp.clip(u, 0.0, 1.0)
    return u ** 3 * (10.0 - 15.0 * u + 6.0 * u * u)


def smooth_int(u):
    """Integral of smooth from 0 to u (numpy)."""
    u = np.asarray(u, dtype=float)
    w = np.clip(u, 0.0, 1.0)
    return 2.5 * w ** 4 - 3.0 * w ** 5 + w ** 6 + np.clip(u - 1.0, 0.0, None)


def tilt(metric, tS, N0, vfun, s):
    """Metric of a history with shift vfun(t). s = 0: the lapse of the stationary solution of the moment (the paper's
    assumption d u_i/dt = 0 for free bodies in the cabin). Otherwise the lapse is multiplied by 1 + s eps x S(r),
    eps = v'/(N0^2 + v^2); the slices' metric, the shift and everything beyond the reach of S stay as they are."""
    rate = jax.grad(vfun)

    def fn(q):
        v = vfun(q[0])
        g = metric(q, v)
        b = g[0, 1:]
        bb = b @ jnp.linalg.solve(g[1:, 1:], b)
        r = jnp.sqrt(q[1] ** 2 + q[2] ** 2 + q[3] ** 2 + 1e-30)
        f = 1.0 + s * rate(q[0]) / (N0 ** 2 + v ** 2) * q[1] * spline_eval(tS, r)
        return g.at[0, 0].set(-(bb - g[0, 0]) * f * f + bb)

    return fn


# ------------------------------------------------------------------ 1. symbolic
def symbolic():
    t, x, y, z = sp.symbols("t x y z", real=True)
    N0 = sp.symbols("N0", positive=True)
    v = sp.Function("v")(t)
    X = (t, x, y, z)
    g = sp.Matrix([[-N0 ** 2, -v, 0, 0], [-v, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    gi = g.inv()
    d = lambda f, k: sp.diff(f, X[k])
    R4 = range(4)
    Gam = [[[sp.simplify(sum(gi[a, e] * (d(g[e, b], k) + d(g[e, k], b) - d(g[b, k], e)) for e in R4) / 2)
             for k in R4] for b in R4] for a in R4]
    nonzero = 0
    for a in R4:
        for b in R4:
            for k in R4:
                for m in R4:
                    R = d(Gam[a][b][m], k) - d(Gam[a][b][k], m) + sum(Gam[a][k][e] * Gam[e][b][m] - Gam[a][m][e] * Gam[e][b][k] for e in R4)
                    nonzero += sp.simplify(R) != 0
    print(f"   cabin metric -N0^2 dt^2 - 2 v(t) dt dx + dx^2 + dy^2 + dz^2: components of the Riemann tensor that do not vanish: {nonzero} of 256")
    # a body that was at rest: tangent (1, v, 0, 0) per unit t; geodesic when the acceleration is parallel to the tangent
    xd = [sp.Integer(1), v, sp.Integer(0), sp.Integer(0)]
    A = [sp.diff(xd[a], t) + sum(Gam[a][b][k] * xd[b] * xd[k] for b in R4 for k in R4) for a in R4]
    res = [sp.simplify(A[a] * xd[0] - A[0] * xd[a]) for a in R4]
    ux = sp.simplify(sum(g[1, b] * xd[b] for b in R4))
    print(f"   curve dx/dt = v(t), y and z fixed: residual of the geodesic equation {res}; its covariant x-component g_x,mu dx^mu/dt = {ux}")
    # a body held at fixed x, y, z: four-velocity (1/N0, 0, 0, 0)
    acc = [Gam[a][0][0] / N0 ** 2 for a in R4]
    a2 = sp.simplify(sum(g[a, b] * acc[a] * acc[b] for a in R4 for b in R4))
    target = sp.diff(v, t) ** 2 / (N0 ** 2 * (N0 ** 2 + v ** 2))
    print(f"   body held at fixed x: proper acceleration squared minus v'^2 / (N0^2 (N0^2 + v^2)) = {sp.simplify(a2 - target)}; "
          f"its x-component is {sp.simplify(acc[1])} (it is pushed against the direction in which free bodies move)")
    # inertial coordinates: X = x - integral of v, dT = sqrt(N0^2 + v^2) dt
    xi = sp.Function("xi")(t)
    dT2 = (N0 ** 2 + sp.diff(xi, t) ** 2)
    dt_, dx_ = sp.symbols("dt dx", real=True)
    flat = -dT2 * dt_ ** 2 + (dx_ - sp.diff(xi, t) * dt_) ** 2
    orig = -N0 ** 2 * dt_ ** 2 - 2 * sp.diff(xi, t) * dt_ * dx_ + dx_ ** 2
    print(f"   with X = x - xi(t), xi' = v, dT = sqrt(N0^2 + v^2) dt: -dT^2 + dX^2 minus the cabin metric = {sp.simplify(sp.expand(flat - orig))}")
    # the second history in the cabin: the lapse sqrt(N0^2 + v^2) multiplied by 1 + e(t) x, the same shift
    e = sp.Function("e")(t)
    g2 = sp.Matrix([[-(N0 ** 2 + v ** 2) * (1 + e * x) ** 2 + v ** 2, -v, 0, 0], [-v, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    gi2 = g2.inv()
    Gam2 = [[[sp.simplify(sum(gi2[a, m] * (d(g2[m, b], k) + d(g2[m, k], b) - d(g2[b, k], m)) for m in R4) / 2)
              for k in R4] for b in R4] for a in R4]
    nonzero2 = 0
    for a in R4:
        for b in R4:
            for k in R4:
                for m in R4:
                    R = d(Gam2[a][b][m], k) - d(Gam2[a][b][k], m) + sum(Gam2[a][k][n] * Gam2[n][b][m] - Gam2[a][m][n] * Gam2[n][b][k] for n in R4)
                    nonzero2 += sp.simplify(R) != 0
    held = sp.simplify(Gam2[1][0][0].subs(x, 0).subs(e, sp.diff(v, t) / (N0 ** 2 + v ** 2)))
    print(f"   cabin metric with the lapse sqrt(N0^2 + v^2) (1 + e(t) x) and the same shift: components of the Riemann tensor that do not vanish: {nonzero2} of 256; "
          f"with e = v'/(N0^2 + v^2) the acceleration Gamma^x_tt of a body held at x = 0 is {held}")


# ------------------------------------------------------------------ 2. numbers
def numbers(p):
    N0 = float(p["N"][0])
    root = np.sqrt(N0 ** 2 + V ** 2)
    w, eta = V / root, np.arcsinh(V / N0)
    print(f"   clock rate in the cabin N0 = {N0:.6f}; shift v = {V}")
    print(f"   a body that was at rest before the switch-on: dx/dt = v = {V * c / 1e3:.0f} km/s on the far-away clock; "
          f"speed measured by an observer held to the shell w = v / sqrt(N0^2 + v^2) = {w:.5f} c = {w * c / 1e3:.0f} km/s; rapidity asinh(v/N0) = {eta:.5f}")
    print("   after a switch-on much faster than a microsecond, from the centre (far-away clock):")
    for dist, what in ((3.4, "clock rate uniform to 1e-9 up to here"), (4.2, "first matter, density above 0.001 rho0"), (8.4, "shift profile begins to fall"),
                       (10.0, "nominal inner face")):
        print(f"      {dist:5.1f} m ({what}) after {dist / (V * c) * 1e6:.2f} microseconds")
    print("   a body held to the shell feels a = c v' / (N0 sqrt(N0^2 + v^2)); at constant a the switch-on takes (c/a) asinh(v/N0) on the cabin's clock:")
    tau_g = c / G_EARTH * eta
    print(f"      a = 1 g: {tau_g:.4e} s = {tau_g / DAY:.2f} days in the cabin, {tau_g / N0 / DAY:.2f} days on the far-away clock; "
          f"a loose body then falls the 10 m to the front in {np.sqrt(2 * 10 / G_EARTH):.2f} s")
    for tau, name in ((1.0, "1 second"), (3600.0, "1 hour"), (DAY, "1 day")):
        print(f"      switch-on in {name}: a = {c * eta / tau:.3e} m/s^2 = {c * eta / tau / G_EARTH:.3e} g")
    print(f"      at 1 g the loose body reaches the 10 m face at {np.sqrt(2 * 10 * G_EARTH):.1f} m/s; to float through the whole switch-on at 1 g the cabin "
          f"would have to be (c^2/a)(cosh(rapidity) - 1) = {c ** 2 / G_EARTH * (np.cosh(eta) - 1):.2e} m long")
    for dist in (3.4, 10.0):
        t_far = 2 * dist / (V * c)
        print(f"      a loose body is still within {dist} m of its start when the shift is fully on only if the switch-on (constant v') takes less than "
              f"{t_far * 1e6:.2f} microseconds far away, {t_far * N0 * 1e6:.2f} in the cabin; held bodies then feel {c * eta / (t_far * N0) / G_EARTH:.1e} g")
    rho = p["rho"] / p["rho0"]
    for frac in (1e-6, 1e-3):
        print(f"      the smoothed wall's density first exceeds {frac:g} of its peak at r = {p['r'][np.argmax(rho > frac)]:.2f} m")
    print(f"   energy per unit rest energy, as counted far away: {N0:.5f} at rest in the cabin, {root:.5f} after the switch-on (gain {root - N0:.2e}); "
          f"leaving the shell needs 1, a speed of {np.sqrt(1 - N0 ** 2):.4f} c in the cabin")
    for vc, src in ((0.0300, "passed in Part 1, where 0.0333 failed"), (0.0304, "bisection in 3D, work/shift-matter/ceiling_3d.csv")):
        print(f"   at the largest shift found allowed for this shell, {vc} ({src}): w = {vc / np.sqrt(N0 ** 2 + vc ** 2):.4f} c")
    M = p["M"] * c ** 2 / G
    print(f"   mass of the shell {M:.3e} kg; an ideal rocket whose exhaust is light, bringing it to a speed u, turns exp(atanh u) - 1 times that mass into light:")
    for u, name in ((V, "u = v"), (w, "u = w"), (V / N0 ** 2, "u = v/N0^2")):
        fuel = np.expm1(np.arctanh(u))
        print(f"      {name} = {u:.4f}: {fuel:.4f} of the mass, {M * fuel:.3e} kg = {M * fuel / 5.972e24:.1f} Earth masses")
    return N0, w, eta


# ------------------------------------------------------------------ 3. a free body through a switch-on
def free_body(metric, N0):
    fn = lambda q: metric(q, V * smooth((q[0] - T0) / T_RAMP))
    g0 = np.asarray(fn(jnp.asarray(START)))
    u0 = jnp.array([1.0 / np.sqrt(-g0[0, 0]), 0.0, 0.0, 0.0])
    res = integrate_geodesic(fn, jnp.asarray(START), u0, (0.0, 196.0), num_points=1961, rtol=1e-12, atol=1e-12, max_steps=400000)
    pos, vel = np.asarray(res.positions), np.asarray(res.velocities)
    gs = np.asarray(jax.jit(jax.vmap(fn))(jnp.asarray(pos)))
    ux = np.einsum("nb,nb->n", gs[:, 1, :], vel)
    norm = np.einsum("na,nab,nb->n", vel, gs, vel) + 1.0
    tt = pos[:, 0]
    exact = START[1] + V * T_RAMP * smooth_int((tt - T0) / T_RAMP)
    rmax = np.sqrt((pos[:, 1:] ** 2).sum(axis=1)).max()
    gam = -(gs[-1, 0, 0] * vel[-1, 0] + gs[-1, 0, 1] * vel[-1, 1]) / N0
    w_num = np.sqrt(1.0 - 1.0 / gam ** 2)
    print(f"   switch-on from t = {T0} m to {T0 + T_RAMP} m ({T_RAMP / c * 1e9:.0f} ns), start at rest at (x, y, z) = {tuple(float(s) for s in START[1:])} m, "
          f"followed to t = {tt[-1]:.1f} m; largest radius reached {rmax:.2f} m")
    print(f"   {len(tt)} saved points: largest |u_x| = {np.abs(ux).max():.1e}, largest |u.u + 1| = {np.abs(norm).max():.1e}")
    print(f"   x(t) against x0 + integral of v dt: displacement {pos[-1, 1] - START[1]:.6f} m, largest difference {np.abs(pos[:, 1] - exact).max():.1e} m; "
          f"largest change of y or z {np.abs(pos[:, 2:] - START[2:]).max():.1e} m")
    print(f"   at the end dx/dt = {vel[-1, 1] / vel[-1, 0]:.10f} (v = {V}); speed against an observer held to the shell {w_num:.8f} c "
          f"(law: {V / np.sqrt(N0 ** 2 + V ** 2):.8f})")
    v1, r1 = 0.012, 1.0e-3
    ch = compute_curvature_chain(lambda cc: metric(cc, v1 + r1 * cc[0]), jnp.asarray(START))
    gq = np.asarray(ch.metric)
    acc = np.asarray(ch.christoffel)[:, 0, 0] / (-gq[0, 0])                 # u = (1/N, 0, 0, 0): a^mu = Gamma^mu_tt / N^2
    a_law = r1 / (np.sqrt(-gq[0, 0]) * np.sqrt(-gq[0, 0] + v1 ** 2))
    print(f"   a body held at the start point while v = {v1} changes at {r1} per metre: proper acceleration from warpax's connection "
          f"{np.sqrt(acc @ gq @ acc):.12e} per metre, law {a_law:.12e}; x-component {acc[1]:+.3e}")
    return tt, pos[:, 1] - START[1], exact - START[1]


def other_histories(metric, tS, N0):
    out = None
    for s_, tau_end in ((1.0, 196.0), (-1.0, 160.0)):
        fn = tilt(metric, tS, N0, lambda t: V * smooth((t - T0) / T_RAMP), s_)
        x0 = jnp.zeros(4)
        u0 = jnp.array([1.0 / np.sqrt(-float(fn(x0)[0, 0])), 0.0, 0.0, 0.0])
        res = integrate_geodesic(fn, x0, u0, (0.0, tau_end), num_points=1961, rtol=1e-12, atol=1e-12, max_steps=400000)
        pos, vel = np.asarray(res.positions), np.asarray(res.velocities)
        g = np.asarray(fn(jnp.asarray(pos[-1])))
        gam = -(vel[-1] @ g[:, 0]) / np.sqrt(-g[0, 0])
        print(f"   s = {s_:+.0f}: a free body from the centre, followed to t = {pos[-1, 0]:.1f} m: moved {pos[-1, 1]:+.3e} m, "
              f"speed against an observer held to the shell at the end {np.sqrt(max(1.0 - 1.0 / gam ** 2, 0.0)):.5f} c, dx/dt = {vel[-1, 1] / vel[-1, 0]:+.3e}")
        if s_ > 0:
            out = (pos[:, 0], pos[:, 1])
    ch = compute_curvature_chain(tilt(metric, tS, N0, lambda t: 0.012 + 1.0e-3 * t, 1.0), jnp.zeros(4))
    gq = np.asarray(ch.metric)
    acc = np.asarray(ch.christoffel)[:, 0, 0] / (-gq[0, 0])
    print(f"   s = +1: a body held at the centre while v = 0.012 changes at 0.001 per metre: proper acceleration {np.sqrt(abs(acc @ gq @ acc)):.1e} per metre "
          f"(with the clock rates kept: 1.7e-03)")
    return out


# ------------------------------------------------------------------ 4. what changes in the matter
def make_adm(metric):
    def adm(q, v):
        g = metric(q, v)
        dg = jax.jacfwd(lambda cc: metric(cc, v))(q)                    # dg[a, b, k] = d_k g_ab
        h, b = g[1:, 1:], g[0, 1:]
        hi = jnp.linalg.inv(h)
        bu = hi @ b
        alpha = jnp.sqrt(bu @ b - g[0, 0])
        dh = dg[1:, 1:, 1:]                                             # dh[i, j, k] = d_k h_ij
        Gam = 0.5 * (jnp.einsum("kl,jli->kij", hi, dh) + jnp.einsum("kl,ilj->kij", hi, dh) - jnp.einsum("kl,ijl->kij", hi, dh))
        Db = dg[0, 1:, 1:].T - jnp.einsum("kij,k->ij", Gam, b)          # D_i beta_j
        K = (Db + Db.T) / (2.0 * alpha)                                 # the slices' metric does not depend on t
        return alpha, h, hi, bu, K, -g[0, 0]

    return adm


def extra_stress(adm, q, v, rate):
    """Closed form for the change of the stress tensor S_ij when v changes at the rate v' = rate; covariant 4x4."""
    alpha, h, hi, bu, K, N2 = adm(q, v)
    lam = (rate / v) * N2 / alpha ** 2
    dS = -lam * (K - h * jnp.sum(hi * K)) / (8.0 * jnp.pi * alpha)
    out = jnp.zeros((4, 4)).at[1:, 1:].set(dS).at[0, 1:].set(bu @ dS).at[1:, 0].set(bu @ dS).at[0, 0].set(bu @ dS @ bu)
    return out, hi @ dS, alpha, bu


def stress_check(metric, adm, rho0):
    v, vd, vdd = 0.012, 1.0e-3, 3.0e-5
    rr = np.linspace(1.0, 28.0, 109)
    th, ph = 0.6, 0.4
    pts = np.stack([np.zeros_like(rr), rr * np.cos(th), rr * np.sin(th) * np.cos(ph), rr * np.sin(th) * np.sin(ph)], axis=1)

    def one(q):
        Ts = compute_curvature_chain(lambda cc: metric(cc, v), q).stress_energy
        Tl = compute_curvature_chain(lambda cc: metric(cc, v + vd * cc[0]), q).stress_energy
        Tq = compute_curvature_chain(lambda cc: metric(cc, v + vd * cc[0] + 0.5 * vdd * cc[0] ** 2), q).stress_energy
        pred, _, alpha, bu = extra_stress(adm, q, v, vd)
        n = jnp.concatenate([jnp.ones(1), -bu]) / alpha                 # unit normal of the slices
        d = Tl - Ts
        return Ts, d, Tq - Tl, pred, n @ d @ n, -(n @ d)[1:]            # energy density n.T.n, momentum density -n.T (spatial part)

    Ts, d, dq, pred, dE, dp = map(np.asarray, jax.jit(jax.vmap(one))(jnp.asarray(pts)))
    scale = np.abs(pred).max()
    cab = rr < 3.4
    print(f"   {len(rr)} points on a ray off the axes, r = 1 to 28 m; v = {v}, v' = {vd} per metre, v'' = {vdd} per metre^2")
    print(f"   largest component of the closed form: {scale / rho0:.3e} rho0; largest |difference of the two stress-energies - closed form|: "
          f"{np.abs(d - pred).max() / scale:.1e} of that")
    print(f"   energy density and momentum density of the slices: largest change {np.abs(dE).max() / scale:.1e} and {np.abs(dp).max() / scale:.1e} of the same scale")
    print(f"   adding v'': largest change of any component {np.abs(dq).max() / scale:.1e} of the same scale (the second derivative does not enter)")
    print(f"   in the cabin (r < 3.4 m, {cab.sum()} points): largest component of the stationary stress-energy {np.abs(Ts[cab]).max() / rho0:.1e} rho0, "
          f"largest change while v changes {np.abs(d[cab]).max() / rho0:.1e} rho0")


def tilted_stress(metric, tS, N0, p):
    rho0, r0 = p["rho0"], 1.0e-6
    pts, _ = plane_points(np.arange(-29.4, 29.41, 0.3), np.arange(0.15, 29.5, 0.3))

    def split(res):
        g = res.metric
        hi = jnp.linalg.inv(g[1:, 1:])
        bu = hi @ g[0, 1:]
        n = jnp.concatenate([jnp.ones(1), -bu]) / jnp.sqrt(bu @ g[0, 1:] - g[0, 0])
        return n @ res.stress_energy @ n, hi @ res.stress_energy[1:, 1:]

    def one(q):
        Ea, Sa = split(compute_curvature_chain(lambda cc: metric(cc, V), q))
        Eb, Sb = split(compute_curvature_chain(tilt(metric, tS, N0, lambda t: V + r0 * t, 1.0), q))
        return (Eb - Ea) / r0, (Sb - Sa) / r0

    ev, chunk, dE, dS = jax.jit(jax.vmap(one)), 4096, [], []
    for i in range(0, len(pts), chunk):
        q = pts[i:i + chunk]
        pad = chunk - len(q)
        if pad:
            q = np.concatenate([q, np.repeat(q[-1:], pad, axis=0)])
        a, b = ev(jnp.asarray(q))
        dE.append(np.asarray(a)[:chunk - pad]); dS.append(np.asarray(b)[:chunk - pad])
    dE, dS = np.concatenate(dE), np.concatenate(dS)
    kap = np.abs(np.linalg.eigvals(dS).real).max(axis=1) / rho0
    k = int(kap.argmax())
    rate_g = G_EARTH * N0 * np.sqrt(N0 ** 2 + V ** 2) / c ** 2
    print(f"   central plane, {len(pts)} points, shift {V}, differences against the stationary solution taken at v' = {r0} per metre")
    print(f"   largest principal change of the stress = {kap[k]:.1f} m x v' x rho0 at (x, y) = ({pts[k, 1]:.2f}, {pts[k, 2]:.2f}) m; "
          f"largest change of the energy density = {np.abs(dE).max() / rho0:.3f} m x v' x rho0")
    print(f"   for a change that would press with 1 g if the clock rates were kept (v' = {rate_g:.2e} per metre): stress {kap[k] * rate_g:.1e} rho0, "
          f"energy density {np.abs(dE).max() / rho0 * rate_g:.1e} rho0")


# ------------------------------------------------------------------ 5. size of the extra stress, and the fastest change
def type_one(g, T, rho0):
    """Margins of the four conditions at each point, in units of rho0 and in the order of CONDS, from the eigenvalues of
    T^a_b: the energy density rho on the timelike eigenvector and the principal pressures p_i on the three spacelike
    ones (Hawking and Ellis's type I). nec: min(rho + p_i); wec: that and rho; sec: that and rho + p_1 + p_2 + p_3;
    dec: min(rho - |p_i|). Second value: the number of points with a stress-energy above 1e-6 rho0 that are not of this
    type; they count as failing. g and T: covariant, arrays (n, 4, 4)."""
    lam, vec = np.linalg.eig(np.linalg.solve(g, T))
    norm = np.einsum("nak,nab,nbk->nk", vec.conj(), g, vec).real
    idx = np.arange(len(g))
    t = norm.argmin(axis=1)
    rho = -lam[idx, t].real
    rest = np.ones(lam.shape, bool)
    rest[idx, t] = False
    pr = lam.real[rest].reshape(-1, 3)
    nec = (rho[:, None] + pr).min(axis=1)
    out = np.stack([nec, np.minimum(nec, rho), np.minimum(nec, rho + pr.sum(axis=1)), (rho[:, None] - np.abs(pr)).min(axis=1)], axis=1) / rho0
    odd = (np.abs(T).max(axis=(1, 2)) > 1e-6 * rho0) & ((np.abs(lam.imag).max(axis=1) > 1e-9 * rho0) | (np.sort(norm, axis=1)[:, 0] >= 0)
                                                        | (np.sort(norm, axis=1)[:, 1] <= 0))
    out[odd] = -np.inf
    return out, int(odd.sum())


def wall(metric, adm, p, N0, tS):
    rho0 = p["rho0"]
    x = np.arange(-29.4, 29.41, 0.3)
    y = np.arange(0.15, 29.5, 0.3)
    pts, _ = plane_points(x, y)
    rad = np.hypot(pts[:, 1], pts[:, 2])
    mixed = np.asarray(jax.jit(jax.vmap(lambda q: extra_stress(adm, q, V, 1.0)[1]))(jnp.asarray(pts)))
    kappa = np.abs(np.linalg.eigvals(mixed).real).max(axis=1) / rho0     # metres: largest principal extra stress / rho0, per unit v'
    k = int(kappa.argmax())
    root = np.sqrt(N0 ** 2 + V ** 2)
    felt = lambda rate: c ** 2 * rate / (N0 * root)                      # m/s^2 for v' in 1/m
    rate_g = G_EARTH * N0 * root / c ** 2
    print(f"   central plane, {len(pts)} points (0.3 m grid, half plane), shift {V}; rho0 = {rho0:.4e} per m^2 = {rho0 * c ** 2 / G:.3e} kg/m^3")
    print(f"   largest principal extra stress = {kappa[k]:.2f} m x v' x rho0, at (x, y) = ({pts[k, 1]:.2f}, {pts[k, 2]:.2f}) m, r = {rad[k]:.2f} m")
    print(f"   at a felt acceleration of 1 g (v' = {rate_g:.2e} per metre): {kappa[k] * rate_g:.1e} rho0")
    r1 = 0.01 / kappa[k]
    print(f"   it reaches 1 % of rho0 at v' = {r1:.2e} per metre: the paper's shift in {V / r1:.0f} m of light travel ({V / r1 / c * 1e9:.0f} ns), "
          f"felt acceleration {felt(r1):.1e} m/s^2 = {felt(r1) / G_EARTH:.1e} g")

    def one(q, v, rate, s_):
        res = compute_curvature_chain(tilt(metric, tS, N0, lambda t: v + rate * t, s_), q)
        m = certify_point_lmi(res.stress_energy, res.metric)
        return jnp.stack([m[name] for name in CONDS])

    ev = jax.jit(jax.vmap(one, in_axes=(0, None, None, None)))
    chunk = 4096

    def margins(v, rate, s_=0.0):
        out = []
        for s in range(0, len(pts), chunk):
            q = pts[s:s + chunk]
            pad = chunk - len(q)
            if pad:
                q = np.concatenate([q, np.repeat(q[-1:], pad, axis=0)])
            out.append(np.asarray(ev(jnp.asarray(q), v, rate, s_))[:chunk - pad])
        return np.concatenate(out) / rho0

    t1 = time.time()
    m0 = margins(V, 0.0)
    print("   all-observer margins / rho0 with the shift constant (nec wec sec dec): " + " ".join(f"{a:+.1e}" for a in m0.min(axis=0))
          + f"   (one evaluation: {time.time() - t1:.0f} s with compilation)")
    print(f"   fastest change with all four conditions holding at every point (margin above -{TAU} rho0), at three values of the shift:")
    def fastest(v, s_):
        ok = lambda rate: margins(v, rate, s_).min() >= -TAU
        lo, hi = 0.0, 1.0e-7
        while ok(hi) and hi < 1.0:
            lo, hi = hi, hi * 4.0
        for _ in range(12):
            mid = np.sqrt(lo * hi) if lo > 0 else 0.5 * hi
            lo, hi = (mid, hi) if ok(mid) else (lo, mid)
        mh = margins(v, hi, s_)
        j = np.unravel_index(mh.argmin(), mh.shape)
        return lo, f"{CONDS[j[1]]} at (x, y) = ({pts[j[0], 1]:.2f}, {pts[j[0], 2]:.2f}) m"

    out = {}
    for v in (0.005, 0.01, V):
        lo, where = fastest(v, 0.0)
        root_v = np.sqrt(N0 ** 2 + v ** 2)
        print(f"      shift {v}: v' = {lo:.3e} per metre (the paper's shift in {V / lo:.1f} m of light travel = {V / lo / c * 1e9:.1f} ns far away, "
              f"{V / lo / c * 1e9 * N0:.1f} ns in the cabin; felt acceleration {c ** 2 * lo / (N0 * root_v) / G_EARTH:.2e} g; extra stress "
              f"{kappa[k] * lo:.3f} rho0); first to fail above it: {where}; with the shift falling at that rate the smallest margin is "
              f"{margins(v, -lo).min():+.1e} rho0 (rising: {margins(v, lo).min():+.1e})")
        out[v] = lo
    print("      the plane covers x < 0 and x > 0, and a shift falling at x is a shift rising at -x")
    grab = jax.jit(jax.vmap(lambda q, v, rate, s_: (lambda r: (r.metric, r.stress_energy))(
        compute_curvature_chain(tilt(metric, tS, N0, lambda t: v + rate * t, s_), q)), in_axes=(0, None, None, None)))
    closed = jax.jit(jax.vmap(lambda q, v: extra_stress(adm, q, v, 1.0)[0], in_axes=(0, None)))

    def over_plane(fun, *args):
        cols = None
        for i in range(0, len(pts), chunk):
            q = pts[i:i + chunk]
            pad = chunk - len(q)
            if pad:
                q = np.concatenate([q, np.repeat(q[-1:], pad, axis=0)])
            res = fun(jnp.asarray(q), *args)
            res = [np.asarray(a)[:chunk - pad] for a in (res if isinstance(res, tuple) else (res,))]
            cols = [[a] for a in res] if cols is None else [col + [a] for col, a in zip(cols, res)]
        return [np.concatenate(col) for col in cols]

    def limit(ok, steps):
        lo, hi = 0.0, 1.0e-7
        while ok(hi) and hi < 1.0:
            lo, hi = hi, hi * 4.0
        for _ in range(steps):
            mid = np.sqrt(lo * hi) if lo > 0 else 0.5 * hi
            lo, hi = (mid, hi) if ok(mid) else (lo, mid)
        return lo

    print("   the same limits by a second route: the stationary stress-energy plus the closed form of part 4, each condition decided from the "
          "eigenvalues of T^a_b (energy density and principal pressures), same threshold")
    for v in (0.005, 0.01, V):
        g0, T0 = over_plane(grab, v, 0.0, 0.0)
        dT, = over_plane(closed, v)
        each = [limit(lambda rate, j=j: type_one(g0, T0 + rate * dT, rho0)[0][:, j].min() >= -TAU, 20) for j in range(len(CONDS))]
        m_at, odd = type_one(g0, T0 + min(each) * dT, rho0)
        print(f"      shift {v}: all four hold up to v' = {min(each):.3e} per metre (first route: {out[v]:.3e}); each alone: "
              + ", ".join(f"{name} {r:.3e}" for name, r in zip(CONDS, each)) + f"; points not of type I at the limit: {odd}; "
              f"with the shift constant the smallest margins are " + " ".join(f"{a:+.1e}" for a in type_one(g0, T0, rho0)[0].min(axis=0)))
    print(f"      shift {V}, each alone, as the time for the paper's shift on the far-away clock: "
          + ", ".join(f"{name} {V / r / c * 1e9:.1f} ns" for name, r in zip(CONDS, each)))
    seen = {}

    def lmi(rate):
        if rate not in seen:
            seen[rate] = margins(V, rate).min(axis=0)
        return seen[rate]

    word = lambda flag: "holds" if flag else "fails"
    print(f"      shift {V}, warpax's test over all observers at 0.98 and at 1.02 times each of these four limits: "
          + ", ".join(f"{name} {word(lmi(0.98 * r)[j] >= -TAU)} and {word(lmi(1.02 * r)[j] >= -TAU)}" for j, (name, r) in enumerate(zip(CONDS, each))))
    lo, where = fastest(V, 1.0)
    print(f"      shift {V} with the clock rates tilted (s = 1): v' = {lo:.3e} per metre (the paper's shift in {V / lo / c * 1e9:.1f} ns far away, "
          f"{V / lo / c * 1e9 * N0:.1f} ns in the cabin); first to fail above it: {where}")
    lo1 = limit(lambda rate: type_one(*over_plane(grab, V, rate, 1.0), rho0)[0].min() >= -TAU, 12)
    print(f"      the same from the eigenvalues of the stress-energy warpax differentiates: v' = {lo1:.3e} per metre")
    return out[V], kappa[k]


# ------------------------------------------------------------------ 6. figure
def figure(N0, eta, track, track1, rate_max):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

    from figures import AXIS, BLUE, INK, INK2, ORANGE, SURFACE, titled

    fig, (a, b, d) = plt.subplots(1, 3, figsize=(14.2, 5.2), gridspec_kw=dict(width_ratios=[1.0, 1.05, 1.05], wspace=0.30))
    titled(fig, "Switching the shift on with the shell kept in place: what the cabin feels depends on the wall",
           "The paper's shell (10 to 20 m) taken from no shift to the full 0.02 with the wall's clock rates kept (first way) or tilted along the axis (second way)", top=0.76)

    # a: the cabin
    a.set_aspect("equal")
    a.add_patch(Circle((0, 0), 20, fc="#ececec", ec=AXIS, lw=0.8))
    a.add_patch(Circle((0, 0), 10, fc=SURFACE, ec=AXIS, lw=0.8))
    a.add_patch(Circle((-4.5, 3.0), 0.7, fc=BLUE, ec=SURFACE, lw=1.5, zorder=4))
    a.add_patch(FancyArrowPatch((-3.4, 3.0), (5.6, 3.0), arrowstyle="-|>", mutation_scale=14, lw=2, color=BLUE, zorder=3))
    a.text(0.0, 5.0, "loose body: drifts forward", color=INK, ha="center", va="bottom", fontsize=9.5)
    a.add_patch(Rectangle((-0.7, -6.4), 1.4, 1.4, fc=ORANGE, ec=SURFACE, lw=1.5, zorder=4))
    a.plot([0, 0], [-10, -6.4], color=ORANGE, lw=2, zorder=3)
    a.text(0.0, -4.4, "held to the shell:\nfeels a push", color=INK, ha="center", va="bottom", fontsize=9.5)
    a.text(0, 15, "wall: stays in place", color=INK2, ha="center", va="center", fontsize=9.5)
    a.text(0, -23.2, "outside: the field does not change", color=INK2, ha="center", va="center", fontsize=9.5)
    a.set_xlim(-21.5, 21.5); a.set_ylim(-25.5, 21.5)
    a.set_xticks([-20, -10, 0, 10, 20]); a.set_yticks([-20, -10, 0, 10, 20])
    a.set_xlabel("along the shift (m)")
    a.grid(False)
    a.set_anchor("N")
    a.set_title("First way: the wall's clock rates are kept", loc="left", fontsize=11)

    # b: the free body of part 3
    tt, num, exact = track
    ns = tt / c * 1e9
    b.plot(ns, exact, color=BLUE, lw=2)
    b.plot(ns[::70], num[::70], "o", ms=5.5, mfc=SURFACE, mec=INK, mew=1.2)
    b.axvline((T0 + T_RAMP) / c * 1e9, color=AXIS, lw=1, ls=(0, (4, 3)))
    b.text((T0 + T_RAMP) / c * 1e9 - 12, 0.12, "shift fully on", color=INK2, ha="right", va="bottom", fontsize=9.5)
    t1, x1 = track1
    b.plot(t1 / c * 1e9, x1, color=ORANGE, lw=2.5)
    b.plot((t1 / c * 1e9)[::140], x1[::140], "o", ms=5.5, mfc=SURFACE, mec=INK, mew=1.2)
    from matplotlib.lines import Line2D
    b.legend(handles=[Line2D([], [], color=BLUE, lw=2, label="first way: it moves"),
                      Line2D([], [], color=ORANGE, lw=2.5, label="second way: it stays"),
                      Line2D([], [], ls="", marker="o", ms=5.5, mfc=SURFACE, mec=INK, mew=1.2, label="computed in the 3D metric")],
             loc="upper left", frameon=False, fontsize=9.5, labelcolor=INK, handlelength=1.8)
    b.set_xlabel("time on a far-away clock (nanoseconds)")
    b.set_ylabel("distance moved forward (m)")
    b.set_title("A loose body during a fast switch-on", loc="left", fontsize=11)

    # d: the push on a held body
    tau = np.logspace(-9.0, 7.2, 300)
    acc = c * eta / tau / G_EARTH
    tau_min = N0 * V / rate_max / c
    d.axvspan(tau[0], tau_min, color="#f4f4f4", lw=0)
    keep = tau >= tau_min
    d.plot(tau[keep], acc[keep], color=ORANGE, lw=2)
    d.plot(tau[~keep], acc[~keep], color=ORANGE, lw=2, ls=(0, (2, 2)))
    for t_mark, label, below in ((c * eta / G_EARTH, "1 g: 9.3 days", True), (1.0, "one second:\n800,000 g", False)):
        val = c * eta / t_mark / G_EARTH
        d.plot([t_mark], [val], "o", ms=7, mfc=ORANGE, mec=SURFACE, mew=1.5, zorder=4)
        if below:
            d.text(t_mark * 0.4, val / 5, label, color=INK, ha="right", va="top", fontsize=9.5)
        else:
            d.text(t_mark * 3, val * 6, label, color=INK, ha="left", va="bottom", fontsize=9.5)
    d.text(tau_min * 2.5, 2e-1, f"faster than {tau_min * 1e9:.0f} nanoseconds on this\nclock (grey) the wall's matter fails\nthe strong energy condition", color=INK2, ha="left", va="bottom", fontsize=9)
    d.set_xscale("log"); d.set_yscale("log")
    d.set_xlim(tau[0], tau[-1])
    d.set_xlabel("time the switch-on takes, cabin clock (s)")
    d.set_ylabel("push on a held body (Earth gravities)")
    d.set_title("First way: the push on anything held to the shell", loc="left", fontsize=11)
    fig.savefig(HERE / "spin_up.png", dpi=150)
    print("   written: spin_up.png")


def main():
    p = profile(1 / 3)
    tabs = tables_for(p)
    metric = make_metric(tabs)
    adm = make_adm(metric)
    print(f"spin_up: the paper's shell (compactness {p['C']:.4f}) with a shift that changes in time")
    print("1. symbolic, the cabin")
    symbolic()
    print("2. numbers for the paper's shell")
    N0, w, eta = numbers(p)
    print("3. a free body through a fast switch-on (warpax geodesic integration in the 3D metric)")
    track = free_body(metric, N0)
    print("3b. the same switch-on with the wall's clock rates tilted: the lapse times 1 + s eps x S(r), eps = v'/(N0^2 + v^2)")
    track1 = other_histories(metric, tabs[2], N0)
    print("4. the stress-energy while the shift changes (warpax, exact differentiation) against the closed form")
    stress_check(metric, adm, p["rho0"])
    print("4b. what the tilted history (s = 1) asks of the wall")
    tilted_stress(metric, tabs[2], N0, p)
    print("5. the extra stress in the wall and the fastest change")
    rate_max, _ = wall(metric, adm, p, N0, tabs[2])
    print("6. figure")
    figure(N0, eta, track, track1, rate_max)
    print("7. how uniform the cabin of the replica is (largest deviation inside the given radius)")
    for R in (3.0, 3.4, 4.2):
        m = p["r"] < R
        print(f"   r < {R} m: clock rate N {np.abs(p['N'][m] - p['N'][0]).max():.1e}, radial metric B {np.abs(p['B'][m] - 1).max():.1e}, "
              f"shift profile S {np.abs(p['S'][m] - 1).max():.1e}, density {(p['rho'][m] / p['rho0']).max():.1e} of its peak")


if __name__ == "__main__":
    main()
