"""
pushed_shell.py -- the paper's shell pushed from outside while its shift grows.

Units G = c = 1, lengths in metres, t = c x the time of observers at rest far away. The paper's solution with shift v
is  g_tt = -N(r)^2, g_tx = -v S(r), g_ij = delta_ij + (B(r) - 1) x_i x_j / r^2  in the shell's own coordinates
(t', x', y, z). Seen by observers it passes at the constant velocity u it is the same solution in the coordinates

    t' = gamma (t - u x),   x' = gamma (x - u t),   gamma = 1 / sqrt(1 - u^2)        (a Lorentz boost).

The history followed here replaces the constants by functions of time: at every moment t of the far-away observers
the metric is the boosted solution with the velocity u(t), the shift v(t) and the centre at xi(t), xi' = u. For
constant u and v this is exactly the paper's solution; for changing u and v it is a prescription, as in note 20, and
what it asks of the wall and of the space outside follows from Einstein's equations. No rocket and no wall is modelled.

Parts
  1. symbolic (sympy), the cabin: the momentum of a free body along the axis is conserved; a body floats at rest in
     the shell exactly when v = N0^2 u; without shift it falls back at the speed N0 u; the push on a held body.
  2. numbers for the paper's shell: the speed the shift covers, times at one gravity, force, power and fuel.
  3. numeric (warpax): free bodies followed through a fast push by geodesic integration in the 3D metric, with the
     shift growing in step, without shift, and without shift but with the wall's clock rates tilted; the push on a held
     body from warpax's connection.
  4. numeric (warpax) against a closed form: what the push asks for at first order in the rate, in the cabin, in the
     wall and outside.
  5. the paper's remark on moving the centre through the time slices (its section 5.3), computed.
  6. the figure pushed_shell.png.
  7. the stress of part 4 integrated over spheres in the empty space outside: the momentum that flows in through them
     per unit time, against the shell's mass times the rate of change of its velocity.
  8. the history with tilted clock rates for loose bodies released off the centre.
  9. additions after the first independent check: the stresses of part 4 on five rays, the momentum density of the
     moved centre, the cabin's own stress-energy at 19 moments of the fast push, and the integral of part 7 far out
     with the exact exterior field.

Usage (repository root):  .venv\\Scripts\\python work\\pushed-shell\\pushed_shell.py
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shift-matter"))
sys.path.insert(0, str(HERE.parent / "spin-up"))
from circulation import G, c  # noqa: E402
from local_solver import make_metric, spline_eval, tables_for  # noqa: E402
from circulation import profile  # noqa: E402
from spin_up import DAY, G_EARTH, T0, T_RAMP, V, extra_stress, make_adm, smooth  # noqa: E402
from warpax.geodesics.integrator import integrate_geodesic  # noqa: E402
from warpax.geometry.geometry import compute_curvature_chain  # noqa: E402

L_SUN, M_EARTH = 3.828e26, 5.972e24


def xi_of(s):
    """Integral of smooth from 0 to s."""
    w = jnp.clip(s, 0.0, 1.0)
    return 2.5 * w ** 4 - 3.0 * w ** 5 + w ** 6 + jnp.clip(s - 1.0, 0.0, None)


def boost_far(metric, ufun, xifun, vfun):
    """The history in the coordinates (t, x, y, z) of observers at rest far away."""
    def fn(q):
        t = q[0]
        u = ufun(t)
        gam = 1.0 / jnp.sqrt(1.0 - u * u)
        g = metric(jnp.stack([t, gam * (q[1] - xifun(t)), q[2], q[3]]), vfun(t))
        L = jnp.eye(4).at[0, 0].set(gam).at[0, 1].set(-gam * u).at[1, 0].set(-gam * u).at[1, 1].set(gam)
        return L.T @ g @ L

    return fn


def tilted(fn, tS, N0, ufun, xifun, share):
    """The same history with the lapse multiplied by 1 - share gamma^3 u' (1 - N0^2 u^2) X S(r'), X = gamma (x - xi):
    the wall's clock rates tilted along the axis while the velocity changes. For share = 1 and no shift the centre of
    the shell is a free path."""
    du = jax.grad(ufun)

    def out(q):
        t = q[0]
        u = ufun(t)
        gam = 1.0 / jnp.sqrt(1.0 - u * u)
        X = gam * (q[1] - xifun(t))
        r = jnp.sqrt(X * X + q[2] ** 2 + q[3] ** 2 + 1e-30)
        g = fn(q)
        b = g[0, 1:]
        bb = b @ jnp.linalg.solve(g[1:, 1:], b)
        f = 1.0 - share * gam ** 3 * du(t) * (1.0 - N0 ** 2 * u * u) * X * spline_eval(tS, r)
        return g.at[0, 0].set(-(bb - g[0, 0]) * f * f + bb)

    return out


def comoving(metric):
    """The boosted solution at constant u in the shell's own space coordinate and the far-away time (dt' = dt/gamma
    - u dx'); used for the closed form of part 4."""
    def fn(q, u):
        g = metric(q, 0.0)
        J = jnp.eye(4).at[0, 0].set(jnp.sqrt(1.0 - u * u)).at[0, 1].set(-u)
        return J.T @ g @ J

    return fn


# ------------------------------------------------------------------ 1. symbolic
def symbolic():
    t = sp.symbols("t", real=True)
    N0 = sp.symbols("N0", positive=True)
    u, v = sp.Function("u")(t), sp.Function("v")(t)
    gam = 1 / sp.sqrt(1 - u ** 2)
    gF = sp.Matrix([[-N0 ** 2, -v], [-v, 1]])
    L = sp.Matrix([[gam, -gam * u], [-gam * u, gam]])
    Gm = (L.T * gF * L).applyfunc(sp.simplify)
    print(f"   cabin, (t, x) block in far-away coordinates: g_tt = {Gm[0, 0]}, g_tx = {Gm[0, 1]}, g_xx = {Gm[1, 1]}; "
          "no component depends on x, y or z, so a free body keeps its covariant momentum along x")
    rel = sp.factor(sp.simplify(-Gm[0, 1] / Gm[1, 1] - u))
    print(f"   a free body that was at rest before (zero momentum along x): dx/dt minus the shell's velocity u = {rel}")
    px = sp.simplify((Gm[1, 1] * u + Gm[0, 1]) * gam / N0)
    print(f"   the centre of the shell, x = xi(t): its momentum along x per unit rest mass is {px}; it is a free path exactly when that is constant, "
          "from rest: v = N0^2 u")
    q0 = (-Gm[0, 1] / Gm[1, 1]).subs(v, 0)
    kb, kh = sp.Matrix([1, q0]), sp.Matrix([1, u])
    G0 = Gm.subs(v, 0)
    speed2 = sp.simplify(1 - (kb.T * G0 * kb)[0] * (kh.T * G0 * kh)[0] / (kb.T * G0 * kh)[0] ** 2)
    print(f"   without shift: square of the speed of that free body measured by an observer held to the shell = {sp.factor(speed2)}")
    law = sp.simplify(sp.diff(gam * (N0 ** 2 * u - v), t) / (N0 * sp.sqrt(N0 ** 2 + v ** 2)))
    print(f"   push on a body held at the centre: d/dt [gamma (N0^2 u - v)] / (N0 sqrt(N0^2 + v^2)) = {law}")
    print(f"      for v = 0 this is {sp.simplify(law.subs(v, 0).doit())}, for u = 0 it is {sp.simplify(law.subs(u, 0).doit())} (note 20)")


# ------------------------------------------------------------------ 2. numbers
def numbers(p):
    N0 = float(p["N"][0])
    M = p["M"] * c ** 2 / G
    UF = V / N0 ** 2
    print(f"   clock rate in the cabin N0 = {N0:.6f}; mass of the shell {M:.3e} kg ({p['M']:.4f} m)")
    print(f"   the paper's shift v = {V} covers a change of the shell's velocity of v / N0^2 = {UF:.5f} c = {UF * c / 1e3:.0f} km/s; "
          f"the largest shift found allowed for this shell, 0.0304 (note 20), covers {0.0304 / N0 ** 2:.4f} c")
    t_far = UF * c / G_EARTH
    print(f"   at a push of 1 g as seen far away that takes {t_far:.4e} s = {t_far / DAY:.2f} days on the far-away clock, {t_far * N0 / DAY:.2f} days in the cabin; "
          f"without the shift a loose body would fall back at N0 u, in the end {N0 * UF:.5f} c = {N0 * UF * c / 1e3:.0f} km/s")
    F = M * G_EARTH
    print(f"   force for 1 g: {F:.3e} N; an ideal rocket whose exhaust is light radiates F c = {F * c:.3e} W = {F * c / L_SUN:.2e} times the Sun's output "
          f"and turns {F / c:.3e} kg into light every second")
    for uu, name in ((UF, "v/N0^2 for the paper's shift"), (0.0304 / N0 ** 2, "v/N0^2 for the largest shift")):
        fuel = np.expm1(np.arctanh(uu))
        print(f"   fuel of that rocket for a speed of {uu:.4f} c ({name}): {fuel:.4f} of the mass = {M * fuel:.3e} kg = {M * fuel / M_EARTH:.1f} Earth masses, at any pace")
    m = G_EARTH * 15.0 ** 2 / G
    print(f"   Newtonian scale of a lopsided wall: a mass of {m:.2e} kg at 15 m pulls with 1 g; that is {m / M:.1e} of the shell's mass")
    return N0, UF, M


# ------------------------------------------------------------------ 3. free bodies through a fast push
def follow(fn, start, tau_end=196.0):
    g0 = np.asarray(fn(jnp.asarray(start)))
    u0 = jnp.array([1.0 / np.sqrt(-g0[0, 0]), 0.0, 0.0, 0.0])
    res = integrate_geodesic(fn, jnp.asarray(start), u0, (0.0, tau_end), num_points=1961, rtol=1e-12, atol=1e-12, max_steps=400000)
    return np.asarray(res.positions), np.asarray(res.velocities)


def bodies(metric, tS, N0, UF):
    ufun = lambda t: UF * smooth((t - T0) / T_RAMP)
    xifun = lambda t: UF * T_RAMP * xi_of((t - T0) / T_RAMP)
    xi_np = lambda t: np.asarray(xifun(jnp.asarray(t)))
    u_np = lambda t: np.asarray(ufun(jnp.asarray(t)))
    zero = lambda t: 0.0 * t
    print(f"   push from t = {T0} m to {T0 + T_RAMP} m ({T_RAMP / c * 1e9:.0f} ns) to the velocity {UF:.5f}; the shell's centre moves {float(xi_np(T0 + T_RAMP)):.3f} m meanwhile")
    out = {}
    # a: the shift grows in step
    start = np.array([0.0, -1.0, 0.5, 0.2])
    fn = boost_far(metric, ufun, xifun, lambda t: N0 ** 2 * ufun(t))
    pos, vel = follow(fn, start)
    rel = pos[:, 1] - xi_np(pos[:, 0])
    print(f"   a. shift growing in step (v = N0^2 u, in the end {N0 ** 2 * UF:.4f}), body released at rest at (x, y, z) = (-1, 0.5, 0.2) m, followed to t = {pos[-1, 0]:.1f} m: "
          f"it has moved {pos[-1, 1] - start[1]:.6f} m with the shell; largest change of its distance from the shell's centre along x {np.abs(rel - start[1]).max():.1e} m, "
          f"of y or z {np.abs(pos[:, 2:] - start[2:]).max():.1e} m; at the end dx/dt = {vel[-1, 1] / vel[-1, 0]:.10f}")
    out["step"] = (pos[:, 0], rel - start[1])
    # b: no shift
    start = np.array([0.0, 1.0, 0.5, 0.2])
    fn = boost_far(metric, ufun, xifun, zero)
    pos, vel = follow(fn, start)
    rel = pos[:, 1] - xi_np(pos[:, 0])
    tt = np.linspace(0.0, pos[-1, 0], 400001)
    uu = u_np(tt)
    rate = uu * (1.0 - N0 ** 2) / (1.0 - N0 ** 2 * uu ** 2)
    path = np.concatenate([[0.0], np.cumsum(0.5 * (rate[1:] + rate[:-1]) * np.diff(tt))])
    law = start[1] + np.interp(pos[:, 0], tt, path) - xi_np(pos[:, 0])
    g = np.asarray(fn(jnp.asarray(pos[-1])))
    kh = np.array([1.0, UF, 0.0, 0.0])
    gam = -(vel[-1] @ g @ kh) / np.sqrt(-(kh @ g @ kh))
    print(f"   b. no shift, body released at rest at (1, 0.5, 0.2) m, followed to t = {pos[-1, 0]:.1f} m: its distance from the shell's centre along x changed by "
          f"{rel[-1] - start[1]:.6f} m; largest difference from the law of part 1 {np.abs(rel - law).max():.1e} m; "
          f"speed against an observer held to the shell at the end {np.sqrt(1.0 - 1.0 / gam ** 2):.8f} c (law N0 u = {N0 * UF:.8f})")
    out["none"] = (pos[:, 0], rel - start[1])
    # c: no shift, the wall's clock rates tilted
    fn = tilted(boost_far(metric, ufun, xifun, zero), tS, N0, ufun, xifun, 1.0)
    pos, vel = follow(fn, np.zeros(4))
    rel = pos[:, 1] - xi_np(pos[:, 0])
    print(f"   c. no shift, the wall's clock rates tilted, body released at the centre, followed to t = {pos[-1, 0]:.1f} m: it has moved {pos[-1, 1]:.6f} m with the shell; "
          f"largest distance from the shell's centre {np.abs(rel).max():.1e} m; at the end dx/dt = {vel[-1, 1] / vel[-1, 0]:.10f}")
    out["tilt"] = (pos[:, 0], rel)
    # the push on a body held at the centre, from warpax's connection
    u1, r1 = 0.02, 1.0e-3
    held = []
    for name, vfun, law in (("no shift", zero, r1 / (1.0 - u1 ** 2) ** 1.5), ("shift in step", lambda t: N0 ** 2 * (u1 + r1 * t), 0.0),
                            ("shift fixed at 0.02", lambda t: V + 0.0 * t, r1 * (N0 ** 2 - u1 * V) / (1.0 - u1 ** 2) ** 1.5 / (N0 * np.sqrt(N0 ** 2 + V ** 2)))):
        ch = compute_curvature_chain(boost_far(metric, lambda t: u1 + r1 * t, lambda t: u1 * t + 0.5 * r1 * t * t, vfun), jnp.zeros(4))
        gq, Gam = np.asarray(ch.metric), np.asarray(ch.christoffel)
        k = np.array([1.0, u1, 0.0, 0.0])
        td2 = -1.0 / (k @ gq @ k)
        A = td2 * (np.array([0.0, r1, 0.0, 0.0]) + np.einsum("mab,a,b->m", Gam, k, k))
        U = k * np.sqrt(td2)
        a = np.sqrt(abs(A @ gq @ A + (A @ gq @ U) ** 2))
        held.append(f"{name}: proper acceleration from warpax's connection {a:.12e} per metre, law {law:.12e}")
    print(f"   a body held at the centre while u = {u1} changes at {r1} per metre, " + held[0])
    print(f"   a body held at the centre while u = {u1} changes at {r1} per metre, " + held[1] + "; " + held[2])
    # the cabin's own stress-energy half-way through the fast push with the shift in step (terms of second order in the rate)
    fn = boost_far(metric, ufun, xifun, lambda t: N0 ** 2 * ufun(t))
    tm = T0 + 0.5 * T_RAMP
    T = np.asarray(compute_curvature_chain(fn, jnp.asarray([tm, float(xi_np(tm)), 0.0, 0.0])).stress_energy)
    return out, np.abs(T).max()


# ------------------------------------------------------------------ 4. what the push asks for, first order in the rate
def first_order(metric, tS, N0, p):
    rho0 = p["rho0"]
    r1, u0 = 1.0e-3, 1.0e-7
    rr = np.linspace(1.0, 39.5, 155)                                     # the spline tables of the metric end at 40 m
    th, ph = 0.6, 0.4
    pts = np.stack([np.zeros_like(rr), rr * np.cos(th), rr * np.sin(th) * np.cos(ph), rr * np.sin(th) * np.sin(ph)], axis=1)
    adm = make_adm(comoving(metric))
    zero = lambda t: 0.0 * t

    def hist(rate, share):
        fn = boost_far(metric, lambda t: rate * t, lambda t: 0.5 * rate * t * t, zero)
        return fn if share == 0.0 else tilted(fn, tS, N0, lambda t: rate * t, lambda t: 0.5 * rate * t * t, share)

    def one(q):
        run = lambda rate, share: compute_curvature_chain(hist(rate, share), q)
        T = lambda rate, share: run(rate, share).stress_energy
        d = (T(r1, 0.0) - T(-r1, 0.0)) / (2.0 * r1)
        dt_ = (T(r1, 1.0) - T(-r1, 1.0)) / (2.0 * r1) - d
        dens = lambda res: res.stress_energy[0, 0] / (-res.metric[0, 0])      # at this moment the shift vanishes: the slices' observers see T_tt / lapse^2
        dE_t = (dens(run(r1, 1.0)) - dens(run(-r1, 1.0))) / (2.0 * r1)
        pred, mixed, _, _ = extra_stress(adm, q, u0, 1.0)
        g = metric(q, 0.0)
        hi = jnp.linalg.inv(g[1:, 1:])
        return d, pred[1:, 1:], hi @ d[1:, 1:], hi @ dt_[1:, 1:], dE_t, -g[0, 0]

    d, pred, mixed, mixed_t, dE_t, N2 = map(np.asarray, jax.jit(jax.vmap(one))(jnp.asarray(pts)))
    scale = np.abs(pred).max()
    print(f"   {len(rr)} points on a ray off the axes, r = 1 to 39.5 m (the replica's smoothed wall holds matter from 2.74 to 27.26 m); the stress-energy at the moment u = 0 with u changing at +{r1} and at -{r1} per metre, "
          "half the difference divided by the rate (the part of first order), against the closed form of note 20 with the shift profile of the boost")
    print(f"   largest component of the closed form: {scale / rho0:.3f} m x u' x rho0; largest |warpax - closed form| over the space components: {np.abs(d[:, 1:, 1:] - pred).max() / scale:.1e} of that")
    print(f"   change of the energy density and of the momentum density at first order: {np.abs(d[:, 0, 0] / N2).max() / scale:.1e} and "
          f"{np.abs(d[:, 0, 1:] / np.sqrt(N2)[:, None]).max() / scale:.1e} of the same scale")
    ev = np.linalg.eigvals(mixed).real / rho0
    cab, ext = rr < 2.7, rr > 27.3
    k = int(np.abs(ev).max(axis=1).argmax())
    print(f"   cabin (r < 2.7 m, {cab.sum()} points): largest principal change of the stress {np.abs(ev[cab]).max():.1e} m x u' x rho0")
    print(f"   wall: largest principal change of the stress {np.abs(ev).max():.2f} m x u' x rho0 at r = {rr[k]:.2f} m; at 1 g (u' = {G_EARTH / c ** 2:.3e} per metre) "
          f"that is {np.abs(ev).max() * G_EARTH / c ** 2:.1e} rho0")
    both = int(((ev[ext].min(axis=1) < 0) & (ev[ext].max(axis=1) > 0)).sum())
    neg = int((ev[ext].min(axis=1) < 0).sum())
    j = int(np.argmin(np.abs(rr - 30.0)))
    pa = lambda val: val * rho0 * G_EARTH / c ** 2 * c ** 4 / G
    print(f"   outside (r > 27.3 m, {ext.sum()} points on the ray): the energy density is zero and stays zero; at {neg} of the {ext.sum()} points one principal change of the stress "
          f"is negative (a tension where there is no energy), and at {both} of them the three have both signs; at r = {rr[j]:.2f} m they are " + ", ".join(f"{a:+.3f}" for a in np.sort(ev[j])) + " m x u' x rho0, at 1 g "
          + ", ".join(f"{pa(a):+.2e}" for a in np.sort(ev[j])) + f" Pa; at r = {rr[-1]:.1f} m " + ", ".join(f"{a:+.3f}" for a in np.sort(ev[-1])) + " m x u' x rho0")
    evt = np.linalg.eigvals(mixed_t).real / rho0
    kt = int(np.abs(evt).max(axis=1).argmax())
    print(f"   the tilt of part 3c adds: largest principal change of the stress {np.abs(evt).max():.1f} m x u' x rho0 at r = {rr[kt]:.2f} m, largest change of the energy density "
          f"{np.abs(dE_t).max() / rho0:.3f} m x u' x rho0, nothing beyond {rr[np.abs(evt).max(axis=1) > 1e-9 * np.abs(evt).max()].max():.2f} m; at 1 g the stress is {np.abs(evt).max() * G_EARTH / c ** 2:.1e} rho0")


# ------------------------------------------------------------------ 5. moving the centre through the time slices
def moved_centre(metric, UF, p):
    rho0, M = p["rho0"], p["M"]
    rr = np.linspace(1.0, 39.5, 155)
    th, ph = 0.6, 0.4
    pts = np.stack([np.zeros_like(rr), rr * np.cos(th), rr * np.sin(th) * np.cos(ph), rr * np.sin(th) * np.sin(ph)], axis=1)

    def one(q):
        s = compute_curvature_chain(lambda cc: metric(cc, 0.0), q)
        Tm = compute_curvature_chain(lambda cc: metric(jnp.stack([cc[0], cc[1] - UF * cc[0], cc[2], cc[3]]), 0.0), q).stress_energy
        b = compute_curvature_chain(boost_far(metric, lambda t: UF + 0.0 * t, lambda t: UF * t, lambda t: 0.0 * t), q)
        N2 = -s.metric[0, 0]
        hi = jnp.linalg.inv(s.metric[1:, 1:])
        Km = hi @ (UF * jax.jacfwd(lambda cc: metric(cc, 0.0))(q)[1:, 1:, 1] / (2.0 * jnp.sqrt(N2)))
        closed = (jnp.trace(Km) ** 2 - jnp.sum(Km * Km.T)) / (16.0 * jnp.pi)
        gb = b.metric
        bu = jnp.linalg.solve(gb[1:, 1:], gb[0, 1:])
        n = jnp.concatenate([jnp.ones(1), -bu]) / jnp.sqrt(bu @ gb[0, 1:] - gb[0, 0])
        return (Tm[0, 0] - s.stress_energy[0, 0]) / N2, closed, n @ b.stress_energy @ n, s.stress_energy[0, 0] / N2

    dE, closed, Eb, Es = map(np.asarray, jax.jit(jax.vmap(one))(jnp.asarray(pts)))
    ext = rr > 27.3
    j = int(np.argmin(np.abs(rr - 30.0)))
    f = 2.0 * M / (rr[j] - 2.0 * M)
    exact = -UF ** 2 * f ** 2 * np.sin(th) ** 2 / (32.0 * np.pi * rr[j] ** 2)
    print(f"   the static shell (no shift) with its centre at x = u t on the same time slices, u = {UF:.5f}, same {len(rr)} points: energy density seen by the slices' observers "
          f"minus that of the shell at rest, warpax against (K^2 - K_ij K^ij)/(16 pi) with K_ij = u d_x h_ij / (2 N): largest difference {np.abs(dE - closed).max() / np.abs(closed).max():.1e} of the largest value")
    print(f"   outside (r > 27.3 m, {ext.sum()} points) it is negative at {int((dE[ext] < 0).sum())} of them: {dE[j] / rho0:.3e} rho0 at r = {rr[j]:.2f} m "
          f"(exterior formula -u^2 f^2 sin^2(angle to the axis) / (32 pi r^2), f = 2M/(r - 2M): {exact / rho0:.3e} rho0), {dE[-1] / rho0:.3e} rho0 at r = {rr[-1]:.1f} m; "
          f"most negative on the ray {dE.min() / rho0:.3e} rho0 at r = {rr[int(dE.argmin())]:.2f} m")
    print(f"   the boosted solution at the same velocity, energy density seen by the far-away slices' observers: largest magnitude outside {np.abs(Eb[ext]).max() / rho0:.1e} rho0 "
          f"(the shell at rest, same points: {np.abs(Es[ext]).max() / rho0:.1e} rho0); it is empty space moving past")


# ------------------------------------------------------------------ 7. the momentum that flows in through a sphere
def through_spheres(metric, p, radii=(28.0, 30.0, 33.0, 36.0, 39.5)):
    M = p["M"]
    r1, u0 = 1.0e-3, 1.0e-7
    adm = make_adm(comoving(metric))
    zero = lambda t: 0.0 * t
    hist = lambda rate: boost_far(metric, lambda t: rate * t, lambda t: 0.5 * rate * t * t, zero)

    def one(q):
        T = lambda rate: compute_curvature_chain(hist(rate), q).stress_energy
        d = (T(r1) - T(-r1)) / (2.0 * r1)
        pred, _, _, _ = extra_stress(adm, q, u0, 1.0)
        g = metric(q, 0.0)
        h = g[1:, 1:]
        n = q[1:] / jnp.sqrt(q[1:] @ q[1:])
        nrm = n / jnp.sqrt(n @ h @ n)                                   # unit normal of the sphere
        lapse = jnp.sqrt(-g[0, 0])       # d_t(sqrt(-g) T^t_x) + d_j(sqrt(-g) T^j_x) = ..., sqrt(-g) = lapse x sqrt(h): the flux is lapse x T_xj n^j
        return lapse * (d[1:, 1:] @ nrm)[0], lapse * (pred[1:, 1:] @ nrm)[0], (jnp.linalg.inv(h) @ d[1:, 1:] @ nrm)[0]

    f = jax.jit(jax.vmap(one))
    xs, ws = np.polynomial.legendre.leggauss(32)                         # the field is symmetric about the x axis
    for r in radii:
        pts = np.stack([np.zeros_like(xs), r * xs, r * np.sqrt(1.0 - xs ** 2), np.zeros_like(xs)], axis=1)
        a, b, e = map(np.asarray, f(jnp.asarray(pts)))
        Fa, Fb, Fe = (2.0 * np.pi * r * r * float(np.sum(ws * k)) for k in (a, b, e))
        print(f"   r = {r:4.1f} m: x-momentum passing outward through the sphere per unit far-away time (the integral of lapse x T_xj n^j over it, the flux of the conservation law): "
              f"warpax {Fa:+.6f} m x u', closed form {Fb:+.6f} m x u'; that is {Fa / M:+.6f} x (mass x u'); with the index raised and without the lapse, T^x_j n^j, the integral gives {Fe / M:+.4f}")


# ------------------------------------------------------------------ 8. the tilted history off the centre
def tilt_off_centre(metric, tS, N0, UF):
    zero = lambda t: 0.0 * t
    for ramp, tau_end, start in ((T_RAMP, 196.0, (1.0, 0.5, 0.2)), (T_RAMP, 196.0, (2.0, 0.0, 0.0)), (T_RAMP, 196.0, (0.0, 1.0, 0.0)), (2.0 * T_RAMP, 360.0, (1.0, 0.0, 0.0))):
        ufun = lambda t, ramp=ramp: UF * smooth((t - T0) / ramp)
        xifun = lambda t, ramp=ramp: UF * ramp * xi_of((t - T0) / ramp)
        fn = tilted(boost_far(metric, ufun, xifun, zero), tS, N0, ufun, xifun, 1.0)
        pos, vel = follow(fn, np.array((0.0,) + start), tau_end)
        rel = pos[:, 1] - np.asarray(xifun(jnp.asarray(pos[:, 0])))
        print(f"   push of {ramp / c * 1e9:.0f} ns, body released at rest at (x, y, z) = {start} m, followed to t = {pos[-1, 0]:.1f} m: its distance from the shell's centre along x "
              f"changed by {rel[-1] - start[0]:+.4e} m, y and z by at most {np.abs(pos[:, 2:] - np.array(start[1:])).max():.1e} m; at the end dx/dt minus the shell's velocity = {vel[-1, 1] / vel[-1, 0] - UF:+.1e}")


# ------------------------------------------------------------------ 9. additions after the first independent check
def exterior(M):
    """The exact field outside the shell (Schwarzschild, areal radius) in the form of the replica's metric."""
    def fn(q, v):
        x = q[1:]
        r = jnp.sqrt(x @ x)
        n = x / r
        f = 1.0 - 2.0 * M / r
        return jnp.zeros((4, 4)).at[0, 0].set(-f).at[1:, 1:].set(jnp.eye(3) + (1.0 / f - 1.0) * jnp.outer(n, n))

    return fn


def after_check(metric, tS, N0, UF, p):
    rho0, M = p["rho0"], p["M"]
    r1 = 1.0e-3
    zero = lambda t: 0.0 * t

    def hist(rate, share):
        fn = boost_far(metric, lambda t: rate * t, lambda t: 0.5 * rate * t * t, zero)
        return fn if share == 0.0 else tilted(fn, tS, N0, lambda t: rate * t, lambda t: 0.5 * rate * t * t, share)

    def one(q):
        run = lambda rate, share: compute_curvature_chain(hist(rate, share), q).stress_energy
        d = (run(r1, 0.0) - run(-r1, 0.0)) / (2.0 * r1)
        dt_ = (run(r1, 1.0) - run(-r1, 1.0)) / (2.0 * r1) - d
        hi = jnp.linalg.inv(metric(q, 0.0)[1:, 1:])
        return hi @ d[1:, 1:], hi @ dt_[1:, 1:]

    f = jax.jit(jax.vmap(one))
    rr = np.linspace(1.0, 39.5, 155)
    j30 = int(np.argmin(np.abs(rr - 30.0)))
    wall = (rr >= 2.74) & (rr <= 27.26)
    pa = lambda val: val * rho0 * G_EARTH / c ** 2 * c ** 4 / G
    for th in (0.02, 0.3, 0.6, 0.9, 1.57):
        pts = np.stack([np.zeros_like(rr), rr * np.cos(th), rr * np.sin(th) * np.cos(0.4), rr * np.sin(th) * np.sin(0.4)], axis=1)
        m, mt = map(np.asarray, f(jnp.asarray(pts)))
        ev, evt = np.linalg.eigvals(m).real / rho0, np.linalg.eigvals(mt).real / rho0
        a, b = np.abs(ev).max(axis=1) * wall, np.abs(evt).max(axis=1)
        e30 = np.sort(ev[j30])
        print(f"   ray at {th:4.2f} rad from the axis, largest principal change of the stress in m x u' x rho0: push, in the wall {a.max():.3f} at r = {rr[a.argmax()]:.2f} m "
              f"({a.max() * G_EARTH / c ** 2:.2e} rho0 at 1 g); tilt {b.max():.2f} at r = {rr[b.argmax()]:.2f} m ({b.max() * G_EARTH / c ** 2:.2e} rho0 at 1 g); "
              f"push, at 30 m: " + ", ".join(f"{x:+.3f}" for x in e30) + f", a tension of {pa(-e30[0]):.2e} Pa at 1 g")
    q = jnp.asarray([0.0, 30.0 * np.cos(0.6), 30.0 * np.sin(0.6) * np.cos(0.4), 30.0 * np.sin(0.6) * np.sin(0.4)])
    parts = []
    for uu in (UF, UF / 2.0):
        res = compute_curvature_chain(lambda cc, uu=uu: metric(jnp.stack([cc[0], cc[1] - uu * cc[0], cc[2], cc[3]]), 0.0), q)
        T, g = np.asarray(res.stress_energy), np.asarray(res.metric)
        N = np.sqrt(-g[0, 0])
        jv = -T[0, 1:] / N
        parts.append(f"u = {uu:.5f}: momentum density seen by the slices' observers {np.sqrt(jv @ np.linalg.inv(g[1:, 1:]) @ jv) / rho0:.4e} rho0, energy density {T[0, 0] / N ** 2 / rho0:.4e} rho0")
    print("   the moved centre of part 5 at 30 m on the ray of part 4 (0.6 rad from the axis): " + "; ".join(parts))
    ufun = lambda t: UF * smooth((t - T0) / T_RAMP)
    xifun = lambda t: UF * T_RAMP * xi_of((t - T0) / T_RAMP)
    fn = boost_far(metric, ufun, xifun, lambda t: N0 ** 2 * ufun(t))
    ch = jax.jit(lambda q: compute_curvature_chain(fn, q).stress_energy)
    fr = np.linspace(0.05, 0.95, 19)
    val = np.array([np.abs(np.asarray(ch(jnp.asarray([T0 + s * T_RAMP, float(xifun(T0 + s * T_RAMP)), 0.0, 0.0])))).max() / rho0 for s in fr])
    print(f"   the cabin's own stress-energy at the centre at 19 moments of the fast push of part 3 with the shift in step: largest component {val.max():.2e} rho0 at {fr[val.argmax()]:.2f} of the push, "
          f"{val[9]:.2e} rho0 half-way")
    print("   the integral of part 7 with the exact exterior field (Schwarzschild, the replica's mass) in place of the tables:")
    through_spheres(exterior(M), p, radii=(30.0, 300.0, 3000.0, 30000.0))


# ------------------------------------------------------------------ 6. figure
def figure(N0, UF, M, tracks):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Circle, FancyArrowPatch

    from figures import AXIS, BLUE, INK, INK2, ORANGE, SURFACE, titled

    fig, (a, b, d) = plt.subplots(1, 3, figsize=(14.2, 5.2), gridspec_kw=dict(width_ratios=[1.0, 1.05, 1.05], wspace=0.30))
    titled(fig, "Pushing the shell: the growing shift can spare the cabin's contents the push, once, and the push still has to be paid",
           "The paper's shell (10 to 20 m) brought to 3.4 % of light speed in a prescribed history, with no rocket in it: every moment is the paper's solution as seen by observers it passes", top=0.76)

    a.set_aspect("equal")
    a.add_patch(Circle((0, 0), 20, fc="#ececec", ec=AXIS, lw=0.8))
    a.add_patch(Circle((0, 0), 10, fc=SURFACE, ec=AXIS, lw=0.8))
    a.add_patch(FancyArrowPatch((21.5, 0), (34.5, 0), arrowstyle="-|>", mutation_scale=18, lw=3, color=ORANGE, zorder=3))
    a.text(28.0, 3.0, "gains\nspeed", color=INK, ha="center", va="bottom", fontsize=9.5)
    a.add_patch(Circle((0.0, 2.2), 1.0, fc=BLUE, ec=SURFACE, lw=1.5, zorder=4))
    a.text(0.0, 4.2, "loose body: stays put\nif the shift grows in step", color=INK, ha="center", va="bottom", fontsize=9.5)
    a.add_patch(Circle((0.0, -3.4), 1.0, fc=SURFACE, ec=BLUE, lw=1.5, zorder=4))
    a.add_patch(FancyArrowPatch((-1.2, -3.4), (-7.6, -3.4), arrowstyle="-|>", mutation_scale=14, lw=2, color=BLUE, zorder=3))
    a.text(0.0, -5.2, "without the shift:\nit falls back", color=INK, ha="center", va="top", fontsize=9.5)
    a.text(0, 15, "wall", color=INK2, ha="center", va="center", fontsize=9.5)
    a.set_xlim(-22, 36); a.set_ylim(-29, 29)
    a.set_xticks([-20, -10, 0, 10, 20]); a.set_yticks([-20, -10, 0, 10, 20])
    a.set_xlabel("along the motion (m)")
    a.grid(False)
    a.set_anchor("N")
    a.set_title("The shell gains speed (prescribed)", loc="left", fontsize=11)

    for key, color, lw in (("none", BLUE, 2), ("step", ORANGE, 2.5), ("tilt", INK2, 1.5)):
        tt, xx = tracks[key]
        b.plot(tt / c * 1e9, xx, color=color, lw=lw, ls="-" if key != "tilt" else (0, (4, 3)))
    b.axvline((T0 + T_RAMP) / c * 1e9, color=AXIS, lw=1, ls=(0, (4, 3)))
    b.text((T0 + T_RAMP) / c * 1e9 - 12, -0.12, "push over", color=INK2, ha="right", va="top", fontsize=9.5)
    b.legend(handles=[Line2D([], [], color=BLUE, lw=2, label="no shift: it falls back"),
                      Line2D([], [], color=ORANGE, lw=2.5, label="shift growing in step: it stays"),
                      Line2D([], [], color=INK2, lw=1.5, ls=(0, (4, 3)), label="no shift, clocks tilted: it stays")],
             loc="lower left", frameon=False, fontsize=9.5, labelcolor=INK, handlelength=2.2)
    b.set_xlabel("time on a far-away clock (nanoseconds)")
    b.set_ylabel("change of position in the cabin, along the\nmotion (m), computed in the 3D metric")
    b.set_title("A loose body during a fast push", loc="left", fontsize=11)

    acc = np.logspace(-3, 3, 200)
    power = M * acc * G_EARTH * c / L_SUN
    d.plot(acc, power, color=ORANGE, lw=2)
    d.plot([1.0], [M * G_EARTH * c / L_SUN], "o", ms=7, mfc=ORANGE, mec=SURFACE, mew=1.5, zorder=4)
    d.text(1.6, M * G_EARTH * c / L_SUN / 4, "1 g: the light of\n35 billion Suns,\nfor 12 days", color=INK, ha="left", va="top", fontsize=9.5)
    d.text(1.5e-3, 3e12, "fuel for the whole change of speed,\nat any pace: 27 Earth masses", color=INK2, ha="left", va="top", fontsize=9)
    d.set_xscale("log"); d.set_yscale("log")
    d.set_xlim(acc[0], acc[-1])
    d.set_xlabel("push (Earth gravities)")
    d.set_ylabel("power of an ideal light rocket (Sun = 1)")
    d.set_title("What the push costs", loc="left", fontsize=11)
    fig.savefig(HERE / "pushed_shell.png", dpi=150)
    print("   written: pushed_shell.png")


def main():
    p = profile(1 / 3)
    tabs = tables_for(p)
    metric = make_metric(tabs)
    print(f"pushed_shell: the paper's shell (compactness {p['C']:.4f}) pushed while its shift grows")
    print("1. symbolic, the cabin of the boosted solution with velocity u(t) and shift v(t)")
    symbolic()
    print("2. numbers for the paper's shell")
    N0, UF, M = numbers(p)
    print("3. free bodies through a fast push (warpax geodesic integration in the 3D metric, far-away coordinates)")
    tracks, cabin_T = bodies(metric, tabs[2], N0, UF)
    print(f"   the cabin's own stress-energy half-way through that push with the shift in step (second order in the rate): largest component {cabin_T / p['rho0']:.1e} rho0")
    print("4. what the push asks for at first order in the rate (warpax, exact differentiation, against the closed form)")
    first_order(metric, tabs[2], N0, p)
    print("5. the paper's remark on moving the centre through the time slices")
    moved_centre(metric, UF, p)
    print("6. figure")
    figure(N0, UF, M, tracks)
    print("7. the stress of part 4 integrated over spheres in the empty space outside (first order in the rate, at the moment u = 0)")
    through_spheres(metric, p)
    print("8. the history with tilted clock rates and no shift, loose bodies released off the centre (warpax geodesic integration)")
    tilt_off_centre(metric, tabs[2], N0, UF)
    print("9. additions after the first independent check (note 21, section 11)")
    after_check(metric, tabs[2], N0, UF, p)


if __name__ == "__main__":
    main()
