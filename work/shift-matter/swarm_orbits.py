"""
swarm_orbits.py -- can freely falling particles carry the circulation that the shift needs?

A swarm (collisionless matter) in a stationary spacetime is a mixture of orbits, and its stress-energy is
the same mixture of the orbits' time averages. The shift of the warp shell needs matter that circulates
like a smoke ring (circulation.py). This script asks how much of that circulation any mixture of free
orbits can supply without putting more energy anywhere than the shell has there.

Method
  1. The metric of the paper's construction with its shift switched on, as in local_solver.py.
  2. A library of bound orbits that stay inside the matter of the shell: pericentre and apocentre drawn
     uniformly, orientation random; and a second family near the orbits that close after one turn in the
     static field (found by quadrature), which are the only ones that carry such a flow without a shift.
     Each orbit is integrated for many periods (Hamiltonian form, fixed-step RK4, JAX). Kept per orbit, as
     the observers at rest in the shell measure them, on a grid of bins in radius and polar angle:
        its energy; its energy flux, radial and polar component;
     and the flux projected point by point on the direction of the flux the shift needs. Fluxes are
     averaged separately over the first and the second half of the run (Hann windows).
  3. Three linear programmes over weights w_k >= 0, all with the mixture's energy below the shell's own
     energy in every bin (pressures are not constrained at all, which favours the swarm):
        total     maximise the summed flow along the direction the required flux has at each point, wherever
                  the orbit is. This counts flow in places where hardly any is required (the outer fringe).
        supplied  maximise the flow delivered where it is required: per bin and component the mixture's flux
                  along the required sign, counted up to the required amount and no further. Surplus is
                  ignored, flow the wrong way is subtracted. The generous reading.
        pattern   minimise the summed distance, bin by bin and component by component, between the
                  mixture's flux and the required flux. One minus the distance over the required total is
                  the share of the required flow pattern that the mixture reproduces. The strict reading.
     Each is reported "in sample" (weights chosen and scored on the whole run) and "out of sample" (weights
     chosen on one half of every orbit's history and scored on the other half, both ways, averaged). A
     flow that is only the noise of a finite averaging time does not survive the second.
  4. Controls: the same library with the shift switched off; a second, independent library; the same
     library followed for half and for twice the time; a library four times the size with its sub-samples
     (does the answer still grow with the number of orbits offered?); and three lower compactnesses.

Usage (repository root):
  .venv\\Scripts\\python work\\shift-matter\\swarm_orbits.py [n_random] [n_near_closed] [n_steps]
  .venv\\Scripts\\python work\\shift-matter\\swarm_orbits.py check        the orbit integration against warpax's geodesic integrator,
                                                                      the averaging against a second implementation, the three
                                                                      programmes against their duals
Writes swarm_orbits_summary.csv, swarm_orbits_bins.csv and one swarm_orbits_C<compactness>.csv per compactness.
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from circulation import flux, profile  # noqa: E402
from local_solver import spline_eval, spline_table  # noqa: E402

N_R, N_TH = 16, 8


def make_system(p, r_in, r_out, n_steps):
    tN, tB, tS = (spline_table(p["r"], p[k]) for k in ("N", "B", "S"))
    qr, qt, _ = flux(p)
    ta, tb = spline_table(p["r"], qr), spline_table(p["r"], qt)
    q_floor = 1e-9 * max(np.abs(qr).max(), np.abs(qt).max())        # below this the required flux counts as none

    def H(x, pc, E, v):
        r = jnp.sqrt(x @ x)
        n = x / r
        N, B, A = spline_eval(tN, r), spline_eval(tB, r), v * spline_eval(tS, r)
        k = 1.0 / B - 1.0
        npv = n @ pc
        beta_p = -A * (pc[0] + k * n[0] * npv)                       # beta^i p_i
        alpha2 = N * N + A * A * (1.0 + k * n[0] * n[0])
        return 0.5 * (-(E + beta_p) ** 2 / alpha2 + pc @ pc + k * npv * npv)

    dH = jax.grad(H, (0, 1))

    def rhs(x, pc, E, v):
        gx, gp = dH(x, pc, E, v)
        return gp, -gx

    def step(x, pc, E, v, h, k1x, k1p):
        k2x, k2p = rhs(x + 0.5 * h * k1x, pc + 0.5 * h * k1p, E, v)
        k3x, k3p = rhs(x + 0.5 * h * k2x, pc + 0.5 * h * k2p, E, v)
        k4x, k4p = rhs(x + h * k3x, pc + h * k3p, E, v)
        return x + h / 6 * (k1x + 2 * k2x + 2 * k3x + k4x), pc + h / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)

    def observe(x, xd, E):
        """Weights of this instant: energy per bin, and flux along the required direction. xd = dx^i / dtau."""
        r = jnp.sqrt(x @ x)
        n = x / r
        N, B = spline_eval(tN, r), spline_eval(tB, r)
        cos = n[0]
        w = jnp.sqrt(x[1] ** 2 + x[2] ** 2 + 1e-30)
        sin = w / r
        th_hat = jnp.array([-sin, cos * x[1] / w, cos * x[2] / w])
        q_r, q_t = spline_eval(ta, r) * cos, spline_eval(tb, r) * sin   # required flux per unit shift
        qn = jnp.sqrt(q_r ** 2 + q_t ** 2) + q_floor
        along = (q_r * jnp.sqrt(B) * (n @ xd) + q_t * (th_hat @ xd)) / qn
        e_w = E * E / N ** 3                                         # energy, per unit proper time
        a_w = E / N ** 2 * along
        fr_w = E / N ** 2 * jnp.sqrt(B) * (n @ xd)                   # energy flux, radial and polar component
        ft_w = E / N ** 2 * (th_hat @ xd)
        ir = jnp.clip(jnp.floor((r - r_in) / (r_out - r_in) * N_R), 0, N_R - 1).astype(jnp.int32)
        it = jnp.clip(jnp.floor(jnp.arccos(jnp.clip(cos, -1.0, 1.0)) / jnp.pi * N_TH), 0, N_TH - 1).astype(jnp.int32)
        return e_w, a_w, fr_w, ft_w, ir * N_TH + it, r

    def run(x0, p0, E, v, h):
        # Hann windows in time: the average of a quasi-periodic signal then converges much faster than 1/T.
        # Energy: one window over the whole run. Fluxes: one window over each half, kept apart.
        nb = N_R * N_TH

        def body(carry, i):
            x, pc, eps, f, a1, a2, rmin, rmax = carry
            k1x, k1p = rhs(x, pc, E, v)
            e_w, a_w, fr_w, ft_w, b, r = observe(x, k1x, E)
            ph = (i + 0.5) / n_steps
            wh = 1.0 - jnp.cos(4 * jnp.pi * ph)
            half = jnp.where(ph < 0.5, 0, 1)
            eps = eps.at[b].add((1.0 - jnp.cos(2 * jnp.pi * ph)) * e_w)
            f = f.at[half, 0, b].add(wh * fr_w)
            f = f.at[half, 1, b].add(wh * ft_w)
            a1 = a1 + jnp.where(ph < 0.5, wh, 0.0) * a_w
            a2 = a2 + jnp.where(ph >= 0.5, wh, 0.0) * a_w
            x, pc = step(x, pc, E, v, h, k1x, k1p)
            return (x, pc, eps, f, a1, a2, jnp.minimum(rmin, r), jnp.maximum(rmax, r)), None

        r0 = jnp.sqrt(x0 @ x0)
        init = (x0, p0, jnp.zeros(nb), jnp.zeros((2, 2, nb)), 0.0, 0.0, r0, r0)
        carry, _ = jax.lax.scan(body, init, jnp.arange(n_steps))
        x, pc, eps, f, a1, a2, rmin, rmax = carry
        return eps / n_steps, 2 * f / n_steps, 2 * a1 / n_steps, 2 * a2 / n_steps, rmin, rmax, H(x, pc, E, v) + 0.5

    def make_path(n_out, every):
        """Positions of one orbit after every `every` steps, n_out times (for the check against warpax)."""
        def path(x0, p0, E, v, h):
            def inner(carry, _):
                x, pc = carry
                k1x, k1p = rhs(x, pc, E, v)
                return step(x, pc, E, v, h, k1x, k1p), None

            def outer(carry, _):
                carry, _ = jax.lax.scan(inner, carry, None, length=every)
                return carry, carry[0]

            return jax.lax.scan(outer, (x0, p0), None, length=n_out)[1]

        return jax.jit(path)

    return jax.jit(jax.vmap(run, in_axes=(0, 0, 0, None, None))), (tN, tB, tS, ta, tb, make_path)


def apsidal_angle(N_of, B_of, rp, ra, n=600):
    """Angle swept between two successive pericentres in the static field (shift off), by quadrature.

    Orbit between rp and ra in ds^2 = -N^2 dt^2 + B dr^2 + r^2 dOmega^2: with L^2 and E^2 from the two turning
    points, B (dr/dtau)^2 = E^2 / N^2 - 1 - L^2 / r^2 and dpsi/dtau = L / r^2. rp, ra: arrays of equal shape.
    Returns nan where no orbit exists between the two radii.
    """
    rp, ra = np.atleast_1d(np.asarray(rp, float)), np.atleast_1d(np.asarray(ra, float))
    Np, Na = N_of(rp), N_of(ra)
    den = Np ** 2 / rp ** 2 - Na ** 2 / ra ** 2
    good = (den > 0) & (Na > Np) & (ra > rp)
    L2 = np.where(good, (Na ** 2 - Np ** 2) / np.where(good, den, 1.0), np.nan)
    E2 = Np ** 2 * (1 + L2 / rp ** 2)
    chi = (np.arange(n) + 0.5) * np.pi / n
    r = 0.5 * (ra + rp)[:, None] - 0.5 * (ra - rp)[:, None] * np.cos(chi)[None, :]
    g = E2[:, None] / N_of(r) ** 2 - 1 - L2[:, None] / r ** 2
    G = g / ((r - rp[:, None]) * (ra[:, None] - r))
    with np.errstate(invalid="ignore", divide="ignore"):
        out = 2 * (np.sqrt(L2)[:, None] / r ** 2 * np.sqrt(B_of(r) / G)).sum(axis=1) * np.pi / n
    return np.where(good & (g > 0).all(axis=1), out, np.nan)


def closed_orbit_curve(p, r_in, r_out, n=120):
    """Pairs (rp, ra) inside the matter whose orbit closes after one turn (apsidal angle 2 pi), static field."""
    from scipy.interpolate import CubicSpline
    cN, cB = CubicSpline(p["r"], p["N"]), CubicSpline(p["r"], p["B"])
    pairs = []
    for rp in np.linspace(r_in, r_out, n, endpoint=False):
        ra = np.linspace(rp + 0.05, r_out, 400)
        d = apsidal_angle(cN, cB, np.full_like(ra, rp), ra) / (2 * np.pi) - 1.0
        for i in np.flatnonzero(np.isfinite(d[:-1]) & np.isfinite(d[1:]) & (d[:-1] * d[1:] < 0)):
            pairs.append((rp, ra[i] - d[i] * (ra[i + 1] - ra[i]) / (d[i + 1] - d[i])))
    return np.array(pairs).reshape(-1, 2), (cN, cB)


def initial_data(p, v, rp, L, nvec, t):
    """Covariant momentum and energy of a unit mass at radius rp, direction nvec, moving along t (both unit, orthogonal)
    with angular momentum L as the observers at rest measure it, in the metric with shift v."""
    Np, B, A = np.interp(rp, p["r"], p["N"]), np.interp(rp, p["r"], p["B"]), v * np.interp(rp, p["r"], p["S"])
    Pi = (L / rp) / np.sqrt(1.0 + (A * t[0]) ** 2 / Np ** 2) * t   # spatial part, orthogonal to the observer
    Pt = -A * Pi[0] / Np ** 2                                      # g_tt P^t + g_ti P^i = 0
    pu = np.concatenate([[np.sqrt(1.0 + (L / rp) ** 2) / Np + Pt], Pi])
    g = np.zeros((4, 4))
    g[0, 0] = -Np ** 2
    g[1:, 1:] = np.eye(3) + (B - 1.0) * np.outer(nvec, nvec)
    g[0, 1] = g[1, 0] = -A
    pl = g @ pu
    return rp * nvec, pl[1:], -pl[0]


def sample_orbits(p, v, r_in, r_out, n_rand, closed, n_closed, seed=1):
    """Library: n_rand orbits with pericentre and apocentre drawn uniformly and random orientation, and n_closed
    orbits drawn near the closed-orbit curve of the static field, placed where the required flow would want them:
    in a plane through the axis of motion, pericentre abeam, moving forward there, then tilted at random by up to 40 degrees.
    Returns positions, momenta, energies and the pairs (rp, ra)."""
    rng = np.random.default_rng(seed)
    N_of = lambda r: np.interp(r, p["r"], p["N"])
    xs, ps, Es, pairs = [], [], [], []

    def add(rp, ra, nvec, t):
        Np, Na = N_of(rp), N_of(ra)
        den = Np ** 2 / rp ** 2 - Na ** 2 / ra ** 2
        if den <= 0 or Na <= Np:
            return False
        x, pl, E = initial_data(p, v, rp, np.sqrt((Na ** 2 - Np ** 2) / den), nvec, t)
        xs.append(x); ps.append(pl); Es.append(E); pairs.append((rp, ra))
        return True

    while len(xs) < n_rand:
        rp, ra = np.sort(rng.uniform(r_in, r_out, 2))
        if ra - rp < 0.05:
            continue
        nvec = rng.normal(size=3); nvec /= np.linalg.norm(nvec)
        t = rng.normal(size=3); t -= (t @ nvec) * nvec; t /= np.linalg.norm(t)
        add(rp, ra, nvec, t)
    k = 0
    while len(closed) and len(xs) < n_rand + n_closed and k < 50 * n_closed:
        k += 1
        rp, ra = closed[rng.integers(len(closed))]
        ra = ra + rng.normal() * 0.02 * (ra - rp)                   # a little off the curve as well as on it
        ax = rng.normal(size=3); ax /= np.linalg.norm(ax)
        ang = np.radians(40) * rng.uniform() ** 0.5
        K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
        R = np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
        if rp < ra <= r_out:
            add(rp, ra, R @ np.array([0.0, 1.0, 0.0]), R @ np.array([1.0, 0.0, 0.0]))
    return np.array(xs), np.array(ps), np.array(Es), np.array(pairs)


def target(p, v, r_in, r_out, n_r=4000, n_th=721):
    """What the shell has and needs, as the observers at rest measure it (proper volume): its energy per bin, its
    required energy flux per bin (radial, polar), the integral of |q| and the total energy."""
    r = np.linspace(r_in, r_out, n_r)
    it = lambda a: np.interp(r, p["r"], a)
    qr, qt, _ = flux(p)
    rho, B, a, b = it(p["rho"]), it(p["B"]), it(qr), it(qt)
    th = (np.arange(n_th) + 0.5) * np.pi / n_th
    R, TH = np.meshgrid(r, th, indexing="ij")
    dV = (np.sqrt(B) * r ** 2)[:, None] * 2 * np.pi * np.sin(TH) * (r[1] - r[0]) * (np.pi / n_th)
    q_r, q_t = v * a[:, None] * np.cos(TH), v * b[:, None] * np.sin(TH)
    ir = np.clip(np.floor((R - r_in) / (r_out - r_in) * N_R), 0, N_R - 1).astype(int)
    ith = np.clip(np.floor(TH / np.pi * N_TH), 0, N_TH - 1).astype(int)
    idx = (ir * N_TH + ith).ravel()
    tot = lambda w: np.bincount(idx, weights=(w * dV).ravel(), minlength=N_R * N_TH)
    return dict(eps=tot(rho[:, None] * np.ones_like(TH)), F=np.concatenate([tot(q_r), tot(q_t)]),
                A=float((np.hypot(q_r, q_t) * dV).sum()), E=float((rho[:, None] * dV).sum()))


def with_partners(eps, F, a):
    """The partner of an orbit, mirrored through the plane x = 0 and run backwards, is again an orbit, because
    (t, x) -> (-t, -x) leaves the metric unchanged. It has the orbit's energy and polar flux at theta -> pi - theta,
    its radial flux there with the opposite sign, and the same flow along the required direction. (The mirror image
    through a plane containing the axis is an orbit too and cancels the flux around the axis, which is why that
    component is not kept.)"""
    nb = N_R * N_TH
    flip = lambda q: q.reshape(-1, N_R, N_TH)[:, :, ::-1].reshape(len(q), -1)
    return (np.concatenate([eps, flip(eps)]), np.concatenate([F, np.concatenate([-flip(F[:, :nb]), flip(F[:, nb:])], axis=1)]),
            np.concatenate([a, a]))


LAST = {}                                                           # optimum of the latest call of each programme (for the check)


def fit_total(eps, a, cap):
    """Weights that maximise the summed flow along the required direction, energy below the cap in every bin."""
    lp = linprog(-a, A_ub=eps.T, b_ub=cap, bounds=(0, None), method="highs")
    LAST["total"] = -lp.fun
    return lp.x


def fit_pattern(eps, F, cap, F_T):
    """Weights that minimise the summed distance between the mixture's flux and the required flux, bin by bin and
    component by component, energy below the cap in every bin. Variables: the weights, then one slack per entry."""
    K, m = F.shape
    eye = np.eye(m)
    A = np.vstack([np.hstack([F.T, -eye]), np.hstack([-F.T, -eye]), np.hstack([eps.T, np.zeros((eps.shape[1], m))])])
    lp = linprog(np.concatenate([np.zeros(K), np.ones(m)]), A_ub=A, b_ub=np.concatenate([F_T, -F_T, cap]),
                 bounds=(0, None), method="highs")
    LAST["pattern"] = lp.fun
    return lp.x[:K]


def fit_supplied(eps, F, cap, need, sign):
    """Weights that maximise the flow delivered where it is required: sum over entries of min(sign * flux, need).
    Variables: the weights, then one free variable m per entry with m <= sign * flux and m <= need."""
    K, m = F.shape
    A = np.vstack([np.hstack([-(F * sign).T, np.eye(m)]), np.hstack([eps.T, np.zeros((eps.shape[1], m))])])
    lp = linprog(np.concatenate([np.zeros(K), -np.ones(m)]), A_ub=A, b_ub=np.concatenate([np.zeros(m), cap]),
                 bounds=[(0, None)] * K + [(None, nd) for nd in need], method="highs")
    LAST["supplied"] = -lp.fun
    return lp.x[:K]


def mixtures(eps, F1, F2, a1, a2, tgt):
    """The three programmes, in sample and out of sample. Inputs per orbit: energy per bin, flux per bin for the two
    halves of the run, flow along the required direction for the two halves. Everything is rescaled first: a weight is
    the share of the shell's energy put into an orbit, a flux is counted in units of the required total."""
    e = eps.sum(axis=1)
    L1 = np.abs(tgt["F"]).sum()
    cap, F_T = tgt["eps"] / tgt["E"], tgt["F"] / L1
    need = np.abs(F_T)
    sign = np.where(need > 1e-3 * need.max(), np.sign(F_T), 0.0)      # entries that need next to nothing are left out
    need = np.where(sign != 0, need, 0.0)
    sc_a, sc_F = tgt["E"] / tgt["A"], tgt["E"] / L1
    eps_n = eps / e[:, None]
    A = [a1 / e * sc_a, a2 / e * sc_a]
    F = [F1 / e[:, None] * sc_F, F2 / e[:, None] * sc_F]
    eps_p, Fw, aw = with_partners(eps_n, 0.5 * (F[0] + F[1]), 0.5 * (A[0] + A[1]))
    halves = [with_partners(eps_n, F[i], A[i]) for i in (0, 1)]
    supplied = lambda g: float(np.minimum(sign * g, need).sum() / need.sum())
    per_r = lambda q: q.reshape(2, N_R, N_TH).sum(axis=(0, 2))
    out = {}
    w = fit_total(eps_p, aw, cap)
    out["total_in"] = float(w @ aw)
    out["total_out"] = float(np.mean([fit_total(eps_p, halves[i][2], cap) @ halves[1 - i][2] for i in (0, 1)]))
    w = fit_supplied(eps_p, Fw, cap, need, sign)
    out["supplied_in"], out["energy_supplied"] = supplied(w @ Fw), float(w.sum())
    out["w_supplied"] = w[:len(e)] + w[len(e):]
    got = [fit_supplied(eps_p, halves[i][1], cap, need, sign) @ halves[1 - i][1] for i in (0, 1)]
    out["supplied_out"] = float(np.mean([supplied(g) for g in got]))
    out["supplied_r"] = per_r(sign * 0.5 * (got[0] + got[1]))
    w = fit_pattern(eps_p, Fw, cap, F_T)
    out["pattern_in"], out["energy_pattern"] = float(1 - np.abs(w @ Fw - F_T).sum()), float(w.sum())
    out["w_pattern"] = w[:len(e)] + w[len(e):]
    got = [fit_pattern(eps_p, halves[i][1], cap, F_T) @ halves[1 - i][1] for i in (0, 1)]
    out["pattern_out"] = float(np.mean([1 - np.abs(g - F_T).sum() for g in got]))
    out["pattern_r"] = per_r(sign * 0.5 * (got[0] + got[1]))
    out["need_r"] = per_r(need)
    return out


def case(fac, v_over_C, n_rand, n_closed, n_steps, h, out=None, seed=1, sizes=()):
    """One compactness and shift: library, integration, the three programmes; with the shift on and off.
    sizes: numbers N for which the first N orbits of the random family are also taken alone."""
    p = profile(fac)
    v = v_over_C * p["C"]
    live = p["rho"] > 1e-3 * p["rho0"]
    r_in, r_out = p["r"][live][0], p["r"][live][-1]
    tgt = target(p, v, r_in, r_out)
    speed = tgt["A"] / tgt["E"]
    closed, (cN, cB) = closed_orbit_curve(p, r_in, r_out)
    print(f"compactness {p['C']:.4f}, shift {v:.5f} ({v_over_C:.2f} C), {n_rand} + {n_closed} orbits, sample {seed}, {n_steps} steps of "
          f"{h} m; matter between {r_in:.2f} and {r_out:.2f} m; mean flow speed the shift requires (integral |q| / integral rho) {speed:.4f} c")
    if len(closed):
        print(f"   orbits that close after one turn (static field): {len(closed)} pairs found, pericentre {closed[:, 0].min():.2f} to "
              f"{closed[:, 0].max():.2f} m, apocentre {closed[:, 1].min():.2f} to {closed[:, 1].max():.2f} m", flush=True)
    else:
        print("   no orbit that closes after one turn found inside the matter (static field)", flush=True)
    runner, _ = make_system(p, r_in, r_out, n_steps)
    rows, summary, bins = [], [], []
    edges = np.linspace(r_in, r_out, N_R + 1)
    for label, vv in (("shift on", v), ("shift off", 0.0)):
        x0, p0, E, pairs = sample_orbits(p, vv, r_in, r_out, n_rand, closed, n_closed, seed)
        eps, f, a1, a2, rmin, rmax, dH = (np.asarray(t) for t in runner(jnp.asarray(x0), jnp.asarray(p0), jnp.asarray(E), vv, h))
        F1, F2 = f[:, 0].reshape(len(f), -1), f[:, 1].reshape(len(f), -1)
        ok = (rmin > r_in - 0.3) & (rmax < r_out + 0.3) & (np.abs(dH) < 1e-5)
        index = np.arange(len(a1))
        kind = np.where(index < n_rand, "random", "near closed")
        en = eps.sum(axis=1)
        ap = apsidal_angle(cN, cB, pairs[:, 0], pairs[:, 1]) / (2 * np.pi)
        print(f"   {label:9s}: kept {ok.sum()} of {len(a1)} orbits (energy drift below {np.abs(dH[ok]).max():.0e})")
        subsets = [("all", ok), ("random only", ok & (kind == "random"))]
        if label == "shift on":
            subsets += [(f"random, first {n}", ok & (index < n)) for n in sizes if n < n_rand]
        w_sup, w_pat = np.zeros(len(a1)), np.zeros(len(a1))
        for name, sel in subsets:
            m = mixtures(eps[sel], F1[sel], F2[sel], a1[sel], a2[sel], tgt)
            if name == "all":
                w_sup[sel], w_pat[sel] = m["w_supplied"], m["w_pattern"]
            tag = name.replace(",", "")                             # the name as written to the comma-separated files
            summary.append((p["C"], v_over_C, seed, n_steps, label, tag, int(sel.sum()), speed, m["total_in"], m["total_out"],
                            m["supplied_in"], m["supplied_out"], m["pattern_in"], m["pattern_out"], m["energy_supplied"], m["energy_pattern"]))
            bins += [(p["C"], v_over_C, seed, n_steps, label, tag, edges[i], edges[i + 1], m["need_r"][i], m["supplied_r"][i], m["pattern_r"][i])
                     for i in range(N_R)]
            print(f"      {name:19s}: share of the required flow, in sample (out of sample): total along the required direction "
                  f"{100 * m['total_in']:5.1f} % ({100 * m['total_out']:5.1f} %); supplied where it is required {100 * m['supplied_in']:5.1f} % "
                  f"({100 * m['supplied_out']:5.1f} %); pattern reproduced {100 * m['pattern_in']:5.1f} % ({100 * m['pattern_out']:5.1f} %); "
                  f"energy used {100 * m['energy_supplied']:5.1f} %, {100 * m['energy_pattern']:5.1f} % of the shell's", flush=True)
        for i in np.flatnonzero(ok):
            rows.append((label, kind[i], pairs[i, 0], pairs[i, 1], ap[i], rmin[i], rmax[i], en[i], a1[i] / en[i], a2[i] / en[i],
                         w_sup[i], w_pat[i]))
    if out:
        with open(out, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("case,kind,pericentre_m,apocentre_m,apsidal_angle_over_2pi_static,r_min_m,r_max_m,energy,"
                     "mean_speed_first_half,mean_speed_second_half,energy_share_in_supplied_fit,energy_share_in_pattern_fit\n")
            for row in rows:
                fh.write(",".join(str(t) if isinstance(t, str) else f"{t:.5g}" for t in row) + "\n")
        print("   written:", out.name)
    return summary, bins


def check_apsidal():
    """The quadrature against Schwarzschild: far orbits precess by 6 pi M / p per turn, to first order."""
    M = 1.0
    N_of, B_of = (lambda r: np.sqrt(1 - 2 * M / r)), (lambda r: 1 / (1 - 2 * M / r))
    for rp, ra in ((200.0, 300.0), (2000.0, 3000.0)):
        got = apsidal_angle(N_of, B_of, rp, ra)[0] - 2 * np.pi
        print(f"   Schwarzschild, pericentre {rp:.0f} M, apocentre {ra:.0f} M: precession per turn {got:.6f} rad; "
              f"first-order formula {6 * np.pi * M * (rp + ra) / (2 * rp * ra):.6f}")


def check_integrator(n=8, n_out=40, every=100, h=0.5):
    """Second implementation of the orbit dynamics: the same initial data through warpax's geodesic integrator (exact
    Christoffel symbols of the same metric function, adaptive steps), compared position by position over
    n_out * every * h metres of proper time. Paper's compactness and shift."""
    from local_solver import make_metric, tables_for
    from warpax.geodesics.integrator import integrate_geodesic
    p = profile(1 / 3)
    v = 0.06 * p["C"]
    live = p["rho"] > 1e-3 * p["rho0"]
    r_in, r_out = p["r"][live][0], p["r"][live][-1]
    x0, p0, E, pairs = sample_orbits(p, v, r_in, r_out, n, np.zeros((0, 2)), 0, seed=5)
    path = make_system(p, r_in, r_out, 10)[1][-1](n_out, every)
    metric = jax.jit(make_metric(tables_for(p)))
    fn = lambda q: metric(q, v)
    tau = n_out * every * h
    print(f"   {n} orbits followed for {tau:.0f} m of proper time: this script's Hamiltonian RK4 (step {h} m) against warpax's integrator")
    print("   pericentre, apocentre [m] | turns (about) | largest distance between the two paths [m] | at the end [m]")
    worst = 0.0
    for i in range(n):
        mine = np.asarray(path(jnp.asarray(x0[i]), jnp.asarray(p0[i]), E[i], v, h))
        q0 = jnp.asarray(np.concatenate([[0.0], x0[i]]))
        u0 = np.linalg.inv(np.asarray(fn(q0))) @ np.concatenate([[-E[i]], p0[i]])
        res = integrate_geodesic(fn, q0, jnp.asarray(u0), (0.0, tau), num_points=n_out + 1, rtol=1e-11, atol=1e-11, max_steps=2000000)
        theirs = np.asarray(res.positions)[1:, 1:]
        d = np.linalg.norm(mine - theirs, axis=1)
        ang = np.unwrap(np.arctan2(np.linalg.norm(np.cross(mine[:-1], mine[1:]), axis=1), (mine[:-1] * mine[1:]).sum(axis=1)))
        worst = max(worst, d.max())
        print(f"   {pairs[i, 0]:6.2f}, {pairs[i, 1]:6.2f} | {np.abs(ang).sum() / (2 * np.pi):5.1f} | {d.max():.2e} | {d[-1]:.2e}", flush=True)
    print(f"   largest distance over all: {worst:.2e} m")


def check_averaging(n=24, n_steps=4000, h=0.5):
    """Second implementation of the averaging, and a check of the three programmes.

    The same orbits go through warpax's integrator, and each orbit's energy and energy flux per bin are computed again
    in plain NumPy from the four-dimensional definitions: the observer at rest in the shell, the metric of that
    observer's rest space, unit vectors and volume from that metric (determinants taken numerically), bins by
    np.bincount. The run above uses closed forms that are first order in the shift, so the two may differ by
    (shift / lapse)^2, about 1e-3. The direction of the required flux is an input of the "total" measure and is
    taken from the run's own tables; with linear interpolation instead, that measure changes for orbits at the
    outer edge, where the required flux vanishes and its direction is not well defined (printed as well).

    Then the three linear programmes on these orbits are solved a second way, through their duals (prices on the
    energy in each bin), written out independently below; the optimum of each programme must equal its dual's, and
    the value recomputed from the weights."""
    from local_solver import make_metric, tables_for
    from warpax.geodesics.integrator import integrate_geodesic
    p = profile(1 / 3)
    v = 0.06 * p["C"]
    live = p["rho"] > 1e-3 * p["rho0"]
    r_in, r_out = p["r"][live][0], p["r"][live][-1]
    x0, p0, E, pairs = sample_orbits(p, v, r_in, r_out, n, np.zeros((0, 2)), 0, seed=5)
    runner, (_, _, _, ta, tb, _) = make_system(p, r_in, r_out, n_steps)
    eps, f, a1, a2, rmin, rmax, _ = (np.asarray(t) for t in runner(jnp.asarray(x0), jnp.asarray(p0), jnp.asarray(E), v, h))
    metric = jax.jit(make_metric(tables_for(p)))
    fn = lambda q: metric(q, v)
    g_of = jax.jit(jax.vmap(fn))
    qr, qt, _ = flux(p)
    q_floor = 1e-9 * max(np.abs(qr).max(), np.abs(qt).max())
    nb = N_R * N_TH
    ph = (np.arange(n_steps) + 0.5) / n_steps
    w_all, w_half, first = 1 - np.cos(2 * np.pi * ph), 1 - np.cos(4 * np.pi * ph), ph < 0.5
    print(f"   {n} orbits, {n_steps} steps of {h} m: energy and flux per bin, this script's run against a NumPy recomputation "
          "on warpax's path")
    worst, edge = np.zeros(3), (0.0, 0)
    for i in range(n):
        q0 = jnp.asarray(np.concatenate([[0.0], x0[i]]))
        u0 = np.linalg.inv(np.asarray(fn(q0))) @ np.concatenate([[-E[i]], p0[i]])
        res = integrate_geodesic(fn, q0, jnp.asarray(u0), (0.0, n_steps * h), num_points=n_steps + 1, rtol=1e-11, atol=1e-11,
                                 max_steps=2000000)
        X, U = np.asarray(res.positions)[:-1], np.asarray(res.velocities)[:-1]
        g = np.asarray(g_of(jnp.asarray(X)))
        obs = np.zeros_like(U)
        obs[:, 0] = 1 / np.sqrt(-g[:, 0, 0])                          # four-velocity of the observer at rest in the shell
        obs_l = np.einsum("nab,nb->na", g, obs)
        e_loc = -np.einsum("na,na->n", obs_l, U)                      # energy per unit mass that observer measures
        hq = (g + obs_l[:, :, None] * obs_l[:, None, :])[:, 1:, 1:]   # metric of the observer's rest space
        vol = np.sqrt(np.linalg.det(hq) / -np.linalg.det(g))          # its volume element over sqrt(-g)
        x = X[:, 1:]
        r = np.linalg.norm(x, axis=1)
        nv = x / r[:, None]
        cos = nv[:, 0]
        sin = np.sqrt(1 - cos ** 2)
        tv = np.stack([-sin, cos * x[:, 1] / (r * sin), cos * x[:, 2] / (r * sin)], axis=1)
        along_e = lambda e: np.einsum("ni,nij,nj->n", e, hq, U[:, 1:]) / np.sqrt(np.einsum("ni,nij,nj->n", e, hq, e))
        ur, ut = along_e(nv), along_e(tv)                             # velocity components in the rest space, unit vectors
        flow = []
        for a_r, a_t in ((np.asarray(spline_eval(ta, jnp.asarray(r))), np.asarray(spline_eval(tb, jnp.asarray(r)))),
                         (np.interp(r, p["r"], qr), np.interp(r, p["r"], qt))):
            need_r, need_t = a_r * cos, a_t * sin
            along = (need_r * ur + need_t * ut) / (np.hypot(need_r, need_t) + q_floor)
            flow.append([2 * (w_half * e_loc * vol * along)[sel].sum() / n_steps for sel in (first, ~first)])
        b = (np.clip(np.floor((r - r_in) / (r_out - r_in) * N_R), 0, N_R - 1) * N_TH
             + np.clip(np.floor(np.arccos(np.clip(cos, -1, 1)) / np.pi * N_TH), 0, N_TH - 1)).astype(int)
        eps2 = np.bincount(b, weights=w_all * e_loc ** 2 * vol, minlength=nb) / n_steps
        f2 = np.array([[2 * np.bincount(b[sel], weights=(w_half * e_loc * vol * comp)[sel], minlength=nb) / n_steps
                        for comp in (ur, ut)] for sel in (first, ~first)])
        scale = max(abs(a1[i]), abs(a2[i]))
        d = np.array([np.abs(eps2 - eps[i]).max() / eps[i].max(), np.abs(f2 - f[i]).max() / np.abs(f[i]).max(),
                      max(abs(flow[0][0] - a1[i]), abs(flow[0][1] - a2[i])) / scale])
        worst = np.maximum(worst, d)
        lin = max(abs(flow[1][0] - a1[i]), abs(flow[1][1] - a2[i])) / scale
        edge = max(edge, (lin, i))
    print(f"   largest difference over largest entry, worst orbit: energy per bin {worst[0]:.1e}, flux per bin {worst[1]:.1e}, "
          f"flow along the required direction {worst[2]:.1e}")
    print(f"   the same flow with the required direction interpolated linearly: {edge[0]:.1e} for the orbit between "
          f"{pairs[edge[1], 0]:.2f} and {pairs[edge[1], 1]:.2f} m")

    # the three programmes against their duals, on these orbits (those that stay inside the matter)
    tgt = target(p, v, r_in, r_out)
    ok = (rmin > r_in - 0.3) & (rmax < r_out + 0.3)
    e = eps[ok].sum(axis=1)
    L1 = np.abs(tgt["F"]).sum()
    cap, F_T = tgt["eps"] / tgt["E"], tgt["F"] / L1
    need = np.abs(F_T)
    sign = np.where(need > 1e-3 * need.max(), np.sign(F_T), 0.0)
    need = np.where(sign != 0, need, 0.0)
    F = 0.5 * (f[ok, 0] + f[ok, 1]).reshape(ok.sum(), -1) / e[:, None] * tgt["E"] / L1
    A = 0.5 * (a1[ok] + a2[ok]) / e * tgt["E"] / tgt["A"]
    eps_p, Fw, aw = with_partners(eps[ok] / e[:, None], F, A)
    K, m = Fw.shape
    print(f"   the three programmes on {ok.sum()} of these orbits and their partners: optimum, the same from the weights, dual optimum")
    w = fit_total(eps_p, aw, cap)
    dual = linprog(cap, A_ub=-eps_p, b_ub=-aw, bounds=(0, None), method="highs").fun
    print(f"      total   : {LAST['total']:.9f}  {w @ aw:.9f}  {dual:.9f}   (largest excess of energy in a bin {np.max(eps_p.T @ w - cap):.1e})")
    w = fit_supplied(eps_p, Fw, cap, need, sign)
    # dual: prices z on the energy per bin and credits y in [0, 1] per entry; minimise cap.z + need.(1 - y), eps z >= (F sign) y
    lp = linprog(np.concatenate([cap, -need]), A_ub=np.hstack([-eps_p, Fw * sign]), b_ub=np.zeros(K),
                 bounds=[(0, None)] * nb + [(0, 1)] * m, method="highs")
    print(f"      supplied: {LAST['supplied']:.9f}  {np.minimum(sign * (w @ Fw), need).sum():.9f}  {lp.fun + need.sum():.9f}   "
          f"(largest excess {np.max(eps_p.T @ w - cap):.1e})")
    w = fit_pattern(eps_p, Fw, cap, F_T)
    # dual: prices z and multipliers lam in [-1, 1] per entry; maximise F_T.lam - cap.z, F lam <= eps z
    lp = linprog(np.concatenate([cap, -F_T]), A_ub=np.hstack([-eps_p, Fw]), b_ub=np.zeros(K),
                 bounds=[(0, None)] * nb + [(-1, 1)] * m, method="highs")
    print(f"      pattern : {LAST['pattern']:.9f}  {np.abs(w @ Fw - F_T).sum():.9f}  {-lp.fun:.9f}   "
          f"(largest excess {np.max(eps_p.T @ w - cap):.1e})")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        print("check of the orbit integration against warpax")
        check_integrator()
        print("check of the averaging and of the linear programmes")
        check_averaging()
        return
    n_rand = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    n_closed = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    n_steps = int(sys.argv[3]) if len(sys.argv) > 3 else 60000
    print("check of the apsidal-angle quadrature")
    check_apsidal()
    summary, bins = [], []
    big = 4 * n_rand
    # (compactness factor, shift / C, step, sample, tag of the per-orbit file, steps, random orbits, sub-sample sizes)
    runs = (
        # the paper's compactness at the paper's shift, with a library four times the usual size and its sub-samples:
        # does the answer still grow with the number of orbits offered?
        (1 / 3, 0.06, 0.5, 1, "C0.3333", n_steps, big, (n_rand // 4, n_rand // 2, n_rand, 2 * n_rand)),
        # the usual size followed for half and for twice the time
        (1 / 3, 0.06, 0.5, 1, None, n_steps // 2, n_rand, ()), (1 / 3, 0.06, 0.5, 1, None, 2 * n_steps, n_rand, ()),
        # a second, independent sample
        (1 / 3, 0.06, 0.5, 2, None, n_steps, n_rand, ()),
        # a third of the shift, and one and a half times it: is the share independent of the shift?
        (1 / 3, 0.02, 0.5, 1, None, n_steps, n_rand, ()), (1 / 3, 0.09, 0.5, 1, None, n_steps, n_rand, ()),
        # lower compactness, step scaled with the orbital time
        (1 / 10, 0.06, 0.9, 1, None, n_steps, n_rand, ()), (1 / 30, 0.06, 1.6, 1, None, n_steps, n_rand, ()),
        (1 / 100, 0.06, 2.5, 1, "C0.0100", n_steps, n_rand, ()),
    )
    for fac, voc, h, seed, tag, steps, n_r, sizes in runs:
        got = case(fac, voc, n_r, n_closed, steps, h, HERE / f"swarm_orbits_{tag}.csv" if tag else None, seed, sizes)
        summary += got[0]
        bins += got[1]
    fmt = lambda row: ",".join(t if isinstance(t, str) else (str(t) if isinstance(t, int) else f"{t:.6g}") for t in row) + "\n"
    with open(HERE / "swarm_orbits_summary.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("compactness,shift_over_C,sample_seed,steps,case,orbits,orbits_kept,required_mean_flow_speed,total_in_sample,"
                "total_out_of_sample,supplied_in_sample,supplied_out_of_sample,pattern_in_sample,pattern_out_of_sample,"
                "energy_share_used_supplied,energy_share_used_pattern\n")
        f.writelines(fmt(row) for row in summary)
    with open(HERE / "swarm_orbits_bins.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("compactness,shift_over_C,sample_seed,steps,case,orbits,r_from_m,r_to_m,required_flow_share,"
                "supplied_fit_flow_share_out_of_sample,pattern_fit_flow_share_out_of_sample\n")
        f.writelines(fmt(row) for row in bins)
    print("written: swarm_orbits_summary.csv and swarm_orbits_bins.csv")


if __name__ == "__main__":
    main()
