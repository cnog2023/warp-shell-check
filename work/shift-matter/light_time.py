"""
light_time.py -- what the shift does to a signal crossing the shell, against what the mass does.

The paper's invariant test of the shift (section 5.1): light sent through the centre of the shell along
the shift and against it; the two transit times differ, "delta t ~ 7.6 ns" for the Warp Shell, 0 for the
Matter Shell. Section 5.2 adds that the transit is "still a delay compared to the propagation time in the
corresponding flat region".

This script computes, from the metric that the released construction builds
(work/shell/replicate_profiles.py; g_tx = -v S(r)):

  1. on the axis, exactly (the ray stays on the axis by symmetry):
        dt/dx = ( sqrt(v^2 S^2 + N^2 B) -+ v S ) / N^2        (forward -, backward +)
     the one-way times between -L and +L, their difference, and the delay against flat space (2 L);
  2. the same numbers by integrating the null geodesic equation through the 3D metric with warpax
     (geodesics.integrate_geodesic, exact Christoffel symbols), also for rays that pass off-centre
     through the cavity. The metric tables are continued to 400 m with the Schwarzschild exterior of
     the shell's mass (the tables of local_solver.py end at 40 m);
  3. the weak-field bound of best_profile.py: the one-way gain of any spherical design of this class
     is below the Schwarzschild radius 2GM/c^2 of the shell. How that compares with the delay the mass
     causes is computed in delay_bound.py;

  4. the paper's number, 7.6 ns, against other readings of "the difference in transit time": the
     integral 2 v * integral of S N^a B^b dx with other weights, read on a far-away clock or on a
     clock in the cavity, at the shift of section 4 (0.02) and at the shift in the caption of Table 1
     (0.04), and on the clock of an emitter at rest outside the shell, which is the paper's wording
     ("as measured at the emitting points"). None of them is the paper's method (its test code is not
     in the public repository); the list records what was tried. The paper's test is a closed loop:
     each beam returns to its emitter outside the shell. Beyond 21.61 m the shift of the construction
     is exactly zero, so the two return paths take equal times and the loop difference is the one-way
     difference computed here.

Times are coordinate times t, the proper time of a clock far from the shell.

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\light_time.py
Writes light_time_rays.csv next to this file.
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import jax

jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from circulation import c, profile  # noqa: E402
from local_solver import make_metric, spline_table  # noqa: E402
from warpax.geodesics.integrator import integrate_geodesic  # noqa: E402

NS = 1e9 / c                                   # metres of light travel to nanoseconds


def axis_times(p, v, L):
    """Exact one-way coordinate times (in metres) between x = -L and x = +L along the axis."""
    r, S, N, B = p["r"], p["S"], p["N"], p["B"]
    disc = np.sqrt(v * v * S * S + N * N * B)
    out = []
    for sign in (-1.0, +1.0):
        f = (disc + sign * v * S) / N ** 2
        if L > r[-1]:                                                   # Schwarzschild beyond the table
            rs = 2 * p["M"]
            t = np.trapezoid(f, r) + (L - r[-1]) + rs * np.log((L - rs) / (r[-1] - rs))
        else:                                                           # end at L itself, not at the last sample below it
            rr = np.append(r[r < L], L)
            t = np.trapezoid(np.interp(rr, r, f), rr)
        t += f[0] * r[0]                                                # the cavity below the first sample is uniform
        out.append(2 * t)
    return out                                                          # forward, backward


def far_tables(p, r_max=400.0, n=40000):
    """Spline tables of N, B and S out to r_max: the 1D profile (it ends at 50.7 m), continued by the Schwarzschild
    exterior of the same mass. Returns the tables and the largest mismatch of the profile's own exterior with it."""
    r, rs = p["r"], 2 * p["M"]
    far = np.arange(r[-1] + (r[1] - r[0]), r_max + 1.0, r[1] - r[0])
    out = r > 30.0
    mismatch = max(np.abs(p["N"][out] ** 2 - (1 - rs / r[out])).max(), np.abs(p["B"][out] - 1 / (1 - rs / r[out])).max())
    rr = np.concatenate([r, far])
    cols = (np.concatenate([p["N"], np.sqrt(1 - rs / far)]), np.concatenate([p["B"], 1 / (1 - rs / far)]),
            np.concatenate([p["S"], np.zeros(len(far))]))
    return tuple(spline_table(rr, f, r_hi=r_max, n=n) for f in cols), mismatch


def ray_time(metric, v, b, L, direction=+1):
    """Coordinate time for a null geodesic from (x, y) = (-+L, b) to the plane x = +-L, initial direction +-x."""
    fn = lambda q: metric(q, v)
    x0 = jnp.array([0.0, -direction * L, b, 0.0])
    g = np.asarray(fn(x0))
    vt = (direction * g[0, 1] + np.sqrt(g[0, 1] ** 2 - g[0, 0] * g[1, 1])) / (-g[0, 0])
    v0 = jnp.array([vt, float(direction), 0.0, 0.0])
    n = 6000
    res = integrate_geodesic(fn, x0, v0, (0.0, 5.0 * L), num_points=n, rtol=1e-11, atol=1e-11, max_steps=400000)
    pos, vel = np.asarray(res.positions), np.asarray(res.velocities)
    s = direction * pos[:, 1]
    k = int(np.argmax(s >= L))
    assert k > 0, "the ray did not reach the far plane"
    d = (L - s[k - 1]) / (direction * 0.5 * (vel[k - 1, 1] + vel[k, 1]))    # affine step to the plane
    t = pos[k - 1, 0] + 0.5 * (vel[k - 1, 0] + vel[k, 0]) * d
    y = pos[k - 1, 2] + 0.5 * (vel[k - 1, 2] + vel[k, 2]) * d
    return float(t), float(y)


def main():
    p = profile(1 / 3)
    rs = 2 * p["M"]
    print(f"shell of the paper: 2GM/c^2 = {rs:.3f} m (smoothed), cavity clock rate {p['N'][0]:.4f}")
    print("1. on the axis, exact integral")
    print("   L [m] | shift | forward [ns] | backward [ns] | difference [ns] | delay of the faster ray against flat [ns] | one-way gain / delay without shift")
    for L in (20.0, 30.0, 100.0, 1000.0):
        t0 = axis_times(p, 0.0, L)[0]
        for v in (0.0, 0.02, 0.03, 0.04):
            f, bk = axis_times(p, v, L)
            print(f"   {L:6.0f} | {v:.2f} | {f * NS:9.3f} | {bk * NS:9.3f} | {(bk - f) * NS:7.3f} | {(f - 2 * L) * NS:8.3f} | "
                  f"{(t0 - f) / (t0 - 2 * L):.4f}")
    L = 100.0
    f, bk = axis_times(p, 0.02, L)
    print(f"   the paper's test at shift 0.02: difference {(bk - f) * NS:.3f} ns here against 7.6 ns stated in the paper "
          f"(ratio {(bk - f) * NS / 7.6:.3f}); one-way gain {(bk - f) / 2:.3f} m = {(bk - f) / 2 / rs:.3f} of 2GM/c^2")

    print("2. null geodesics through the 3D metric (warpax), L = 100 m, shift 0.02")
    tabs, mismatch = far_tables(p)
    print(f"   metric continued beyond the 1D profile with the Schwarzschild exterior; the profile's own exterior (30 to 50.7 m) "
          f"differs from it by at most {mismatch:.1e}")
    print(f"   the shift profile S is exactly zero beyond r = {p['r'][np.flatnonzero(p['S'] != 0.0)[-1] + 1]:.2f} m and exactly one below "
          f"r = {p['r'][np.flatnonzero(p['S'] != 1.0)[0]]:.2f} m, so the exterior is static and the cavity uniform")
    metric = jax.jit(make_metric(tabs))
    rows = []
    print("   impact parameter [m] | forward [ns] | backward [ns] | difference [ns] | arrival offset y - b [m]")
    for b in (0.0, 2.0, 5.0, 8.0):                 # rays through the cavity; further out the shell bends them by tens of degrees
        tf, yf = ray_time(metric, 0.02, b, L, +1)
        tb, yb = ray_time(metric, 0.02, b, L, -1)
        rows.append((b, tf, tb, yf))
        print(f"   {b:5.1f} | {tf * NS:9.4f} | {tb * NS:9.4f} | {(tb - tf) * NS:8.4f} | {yf - b:+.3f}", flush=True)
    b0 = rows[0]
    print(f"   on the axis, geodesic integration against the exact integral: difference {(b0[2] - b0[1]) * NS:.4f} against "
          f"{(bk - f) * NS:.4f} ns; forward time {b0[1] * NS:.4f} against {f * NS:.4f} ns; backward {b0[2] * NS:.4f} against {bk * NS:.4f} ns")
    with open(HERE / "light_time_rays.csv", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("impact_parameter_m,forward_m,backward_m,difference_ns,arrival_y_m\n")
        for b, tf, tb, yf in rows:
            fh.write(f"{b},{tf:.9f},{tb:.9f},{(tb - tf) * NS:.6f},{yf:.6f}\n")

    d20 = axis_times(p, 0.0, 20.0)[0] - 40.0
    print("3. bound for spherical designs in weak field (best_profile.py): one-way gain = 2 v * integral of g dr")
    print("   and 2GM/c^2 >= v * integral of max(2 g, r |g'|) dr >= 2 v * integral of g dr, so the gain never exceeds 2GM/c^2.")
    print("   Against the delay the mass causes: delay_bound.py (in weak field at most 0.41 of the delay between -R2 and R2).")
    print(f"   Here: gain {(bk - f) / 2:.3f} m, 2GM/c^2 = {rs:.3f} m, delay across the shell (L = 20 m) {d20:.3f} m, "
          f"gain over delay {(bk - f) / 2 / d20:.4f}.")


def candidates(p, target=7.6):
    """Other readings of the transit-time difference, sorted by distance from the paper's 7.6 ns."""
    r, S, N, B = p["r"], p["S"], p["N"], p["B"]
    out = []
    for v in (0.02, 0.04):
        for a in (0, -1, -2):
            for b in (0.0, 0.5, 1.0):
                val = 4 * v * (np.trapezoid(S * N ** a * B ** b, r) + S[0] * N[0] ** a * B[0] ** b * r[0]) * NS
                for clock, fac in (("far-away clock", 1.0), ("clock in the cavity", N[0])):
                    out.append((abs(val * fac - target), val * fac, v, a, b, clock))
    out.sort()
    print(f"4. readings of the difference, closest to the paper's {target} ns first ({len(out)} in all: 2 shifts, 9 weights, 2 clocks; "
          f"the metric's own four and the flat-space two are among them)")
    print("   ns | shift | weight in the integral 2 v * integral of S N^a B^b dx | read on")
    for _, val, v, a, b, clock in out[:6]:
        print(f"   {val:7.3f} | {v:.2f} | a = {a}, b = {b} | {clock}")
    exact = [(val, v, clock) for _, val, v, a, b, clock in out if a == -2 and b == 0.0]
    print("   the metric's own answer (a = -2, b = 0): " + "; ".join(f"{val:.3f} ns at shift {v:.2f} on a {clock}" for val, v, clock in sorted(exact, key=lambda t: (t[1], -t[0]))))
    print("   flat space with the same shift profile (a = 0, b = 0, the Alcubierre row of the paper's Table 1 is 8.0 ns): "
          + "; ".join(f"{val:.3f} ns at shift {v:.2f}" for _, val, v, a, b, clock in sorted(out, key=lambda t: t[2]) if a == 0 and b == 0.0 and clock == "far-away clock"))
    # what the paper's own reference row says about the definition of delta t
    flat = 2 * (np.trapezoid(S, r) + S[0] * r[0])                  # integral of S along the whole axis, metres
    own = 2 * (np.trapezoid(S / N ** 2, r) + S[0] / N[0] ** 2 * r[0])
    # the paper reads delta t "as measured at the emitting points": an emitter at rest at radius R reads N(R) times the far-away value
    rs = 2 * p["M"]
    lapse = lambda R: float(np.interp(R, r, N)) if R <= r[-1] else float(np.sqrt(1.0 - rs / R))
    own02 = 0.04 * own * NS
    print("   read on the clock of an emitter at rest outside the shell (N(R) times the far-away value), shift 0.02: "
          + "; ".join(f"{lapse(R) * own02:.3f} ns at {R:g} m" for R in (21.61, 25.84, 30.0, 40.0, 100.0, 1000.0)) + "; twice that at 0.04")
    print(f"   {target} ns would take a clock rate of {target / own02:.3f} at shift 0.02 or {target / (2 * own02):.3f} at 0.04; "
          f"the clock rates of the construction lie between {N.min():.4f} (cavity) and 1 (far away)")
    print(f"   the paper's Alcubierre row (R = 15 m, 8.0 ns): a bubble of radius 15 m with unit lapse and a sharp wall at 0.04 c gives "
          f"2 v * 2 R / c = {2 * 0.04 * 30.0 * NS:.3f} ns; all three reference rows: table1_rows.py")
    print(f"   the released shell: integral of S along the axis {flat:.2f} m (the same 2 R), integral of S / N^2 {own:.2f} m; "
          f"{target} ns at 0.04 c would take {target / NS / 0.08:.2f} m, at 0.02 c {target / NS / 0.04:.2f} m")


def smoothing_check():
    """Does the smoothing of the construction change the difference? (The paper's figures used a narrower one, register row C10.)"""
    print("5. the same difference for other smoothing settings of the construction (the script's is 4000; the figures' about 3540)")
    print("   smoothFactor | cavity clock rate | difference at shift 0.02 [ns] | at 0.04 [ns]")
    for sf in (4000, 3540, 1000, 100):
        q = profile(1 / 3, smoothFactor=sf)
        own = 2 * (np.trapezoid(q["S"] / q["N"] ** 2, q["r"]) + q["S"][0] / q["N"][0] ** 2 * q["r"][0])
        print(f"   {sf:5d} | {q['N'][0]:.4f} | {0.04 * own * NS:.3f} | {0.08 * own * NS:.3f}")


if __name__ == "__main__":
    main()
    candidates(profile(1 / 3))
    smoothing_check()
