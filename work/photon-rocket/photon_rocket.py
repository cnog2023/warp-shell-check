"""photon_rocket.py -- the field around a body that is pushed by its own light, with the mass of the paper's shell.

The paper (Fuchs et al. 2024, l. 301) says of a rocket-like solution that "creating the metric itself which describes
this situation, has not been done in detail before beyond simple photon rockets [22]". Reference [22] is Wang and Lin's
charged point mass; without charge the photon rocket is Kinnersley's solution (1969): a mass m(u) on an arbitrary
worldline, which loses mass as light in the ray limit (pure radiation, "null dust", T = q k k; not a solved Maxwell
field). This script takes it as the field OUTSIDE a body of the shell's mass. It says nothing about the wall or the cabin.

  1. sympy, in retarded coordinates (u, r, theta, phi) that move with the body, theta counted from the direction
     of the acceleration a(u):
         ds^2 = -(1 + 2 a r cos(theta) - a^2 r^2 sin^2(theta) - 2 m/r) du^2 - 2 du dr - 2 a r^2 sin(theta) du dtheta
                + r^2 dtheta^2 + r^2 sin^2(theta) dphi^2.
     For m = 0 the Riemann tensor vanishes (flat space seen from an accelerated body). For m(u), a(u) the Einstein
     tensor is 8 pi q du du with q = (-dm/du - 3 m a cos(theta)) / (4 pi r^2) and nothing else: light streaming
     outward, with the energy density q.
  2. warpax, in Cartesian coordinates, for a worldline with acceleration in two directions and a changing mass:
     g = eta + (2 m / r) k k at the retarded point (Kerr-Schild form); the stress-energy from exact differentiation
     against the formula q k k.
  3. numbers for the shell's mass: the least rate of mass loss for which the light's energy density is nowhere
     negative, the fuel for one use of the paper's shift, the light at one gravity.

Usage (repository root):  .venv\\Scripts\\python work\\photon-rocket\\photon_rocket.py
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
from circulation import G, c, profile  # noqa: E402
from warpax.geometry.geometry import compute_curvature_chain  # noqa: E402

L_SUN, M_EARTH, G_EARTH, DAY, SIGMA = 3.828e26, 5.972e24, 9.80665, 86400.0, 5.670374e-8
UF = 0.02 / 0.58024           # the change of velocity of note 21: the paper's shift 0.02 over N0^2 (pushed_shell.txt l. 11)


# ------------------------------------------------------------------ 1. sympy, retarded coordinates
def symbolic():
    u, r, th, ph = sp.symbols("u r theta phi", real=True)
    a, m = sp.Function("a")(u), sp.Function("m")(u)
    X = (u, r, th, ph)

    def curvature(mass):
        g = sp.zeros(4, 4)
        g[0, 0] = -(1 + 2 * a * r * sp.cos(th) - a ** 2 * r ** 2 * sp.sin(th) ** 2 - 2 * mass / r)
        g[0, 1] = g[1, 0] = -1
        g[0, 2] = g[2, 0] = -a * r ** 2 * sp.sin(th)
        g[2, 2] = r ** 2
        g[3, 3] = r ** 2 * sp.sin(th) ** 2
        gi = g.inv().applyfunc(sp.simplify)
        Gam = [[[sp.simplify(sum(gi[i, l] * (sp.diff(g[l, k], X[j]) + sp.diff(g[l, j], X[k]) - sp.diff(g[j, k], X[l])) for l in range(4)) / 2)
                 for k in range(4)] for j in range(4)] for i in range(4)]

        def riem(i, j, k, l):
            return (sp.diff(Gam[i][j][l], X[k]) - sp.diff(Gam[i][j][k], X[l])
                    + sum(Gam[i][k][n] * Gam[n][j][l] - Gam[i][l][n] * Gam[n][j][k] for n in range(4)))
        return g, gi, riem

    _, _, riem = curvature(sp.Integer(0))
    flat = all(sp.simplify(riem(i, j, k, l)) == 0 for i in range(4) for j in range(4) for k in range(4) for l in range(k + 1, 4))
    print(f"   m = 0: all 96 components R^i_jkl (k < l) of the Riemann tensor vanish for an arbitrary a(u): {flat}")

    g, gi, riem = curvature(m)
    Ric = sp.Matrix(4, 4, lambda j, l: sp.simplify(sum(riem(i, j, i, l) for i in range(4))))
    Rs = sp.simplify(sum(gi[j, l] * Ric[j, l] for j in range(4) for l in range(4)))
    Ein = (Ric - g * Rs / 2).applyfunc(sp.simplify)
    q = (-sp.diff(m, u) - 3 * m * a * sp.cos(th)) / (4 * sp.pi * r ** 2)
    uu = sp.simplify(Ein[0, 0] - 8 * sp.pi * q)
    rest = all(Ein[j, l] == 0 for j in range(4) for l in range(4) if (j, l) != (0, 0))
    print(f"   m(u), a(u): Einstein tensor G_uu - 8 pi q = {uu} with q = (-dm/du - 3 m a cos(theta)) / (4 pi r^2); "
          f"the fifteen other components vanish: {rest}; curvature scalar: {Rs}")
    x = sp.symbols("x")
    md, mm, aa = sp.symbols("mdot m a")
    en = sp.integrate((-md - 3 * mm * aa * x) / 2, (x, -1, 1))
    mo = sp.integrate((-md - 3 * mm * aa * x) * x / 2, (x, -1, 1))
    print(f"   added up over all directions (x = cos(theta)): energy carried off per unit time {en}, momentum along the acceleration {mo}")
    return bool(flat), uu == 0 and bool(rest)


# ------------------------------------------------------------------ 2. warpax, Kerr-Schild form
ETA = jnp.diag(jnp.array([-1.0, 1.0, 1.0, 1.0]))


def rocket(zfun, mfun):
    """g = eta + (2 m / r) k k, with m, r and k taken at the retarded point of the worldline zfun(lam) (lam is any parameter)."""
    dz = jax.jacfwd(zfun)
    norm = lambda l: jnp.sqrt(-(dz(l) @ ETA @ dz(l)))
    vel = lambda l: dz(l) / norm(l)

    def retarded(x):
        def step(l):
            s = x - zfun(l)
            return l + (s @ ETA @ s) / (2.0 * (s @ ETA @ dz(l)))          # Newton step for (x - z(l))^2 = 0
        lam = x[0] - jnp.sqrt(jnp.sum((x[1:] - zfun(x[0])[1:]) ** 2))
        for _ in range(40):
            lam = step(lam)
        lam = jax.lax.stop_gradient(lam)
        for _ in range(3):              # three more steps carry the derivatives: exact to the order the curvature needs
            lam = step(lam)
        return lam

    def parts(x):
        lam = retarded(x)
        v = vel(lam)
        s = x - zfun(lam)
        r = -(s @ ETA @ v)
        return lam, r, ETA @ (s / r)                                      # k with lower indices

    def metric(x):
        lam, r, k = parts(x)
        return ETA + (2.0 * mfun(lam) / r) * jnp.outer(k, k)

    def formula(x):
        lam, r, k = parts(x)
        acc = jax.jacfwd(vel)(lam) / norm(lam)                            # d^2 z / d tau^2
        mdot = jax.grad(mfun)(lam) / norm(lam)                            # d m / d tau
        ak = acc @ k
        q = (-mdot - 3.0 * mfun(lam) * ak) / (4.0 * jnp.pi * r * r)
        amag = jnp.sqrt(acc @ ETA @ acc)
        size = (jnp.abs(mdot) + 3.0 * mfun(lam) * amag) / (4.0 * jnp.pi * r * r) * jnp.max(jnp.abs(jnp.outer(k, k)))
        return q * jnp.outer(k, k), q, k, r, -mdot / (3.0 * mfun(lam) * amag), ak / amag, size
    return metric, formula


def numeric(M):
    b, e = 0.004, 0.0015
    zfun = lambda l: jnp.stack([l, 0.5 * b * l * l, 0.5 * e * l * l, 0.0 * l])
    rng = np.random.default_rng(22)
    n = 400
    d = rng.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    dist = rng.uniform(25.0, 60.0, n)
    t = rng.uniform(30.0, 50.0, n)
    lam0 = t - dist
    z0 = np.asarray(jax.vmap(zfun)(jnp.asarray(lam0)))
    pts = np.column_stack([t, z0[:, 1:] + d * dist[:, None]])           # on the light cones of the worldline, 25 to 60 m out
    ok = True
    for name, kappa in (("mass loss above the threshold", 0.03), ("mass loss below the threshold", 0.005)):
        mfun = lambda l, kappa=kappa: M * jnp.exp(-kappa * l)
        metric, formula = rocket(zfun, mfun)

        def one(x):
            ch = compute_curvature_chain(metric, x)
            Tf, q, k, r, ratio, cosang, size = formula(x)
            ki = jnp.linalg.inv(ch.metric) @ k
            return ch.stress_energy, Tf, q, r, ratio, cosang, ch.stress_energy @ ki, jnp.trace(jnp.linalg.inv(ch.metric) @ ch.stress_energy), size

        Tw, Tf, q, r, ratio, cosang, Tk, tr, size = map(np.asarray, jax.jit(jax.vmap(one))(jnp.asarray(pts)))
        pp = (np.abs(Tw - Tf).max(axis=(1, 2)) / size).max()
        scale = np.abs(Tf).max()
        diff = np.abs(Tw - Tf).max() / scale
        neg_w = (Tw[:, 0, 0] < -1e-12 * scale)
        neg_f = q < 0
        ok = ok and diff < 1e-8
        print(f"   {name} (m = {M:.4f} m x exp(-{kappa} lambda), accelerations {b} and {e} per metre along x and y; {n} points): "
              f"warpax's stress-energy against q k k: largest difference {diff:.1e} of the largest component; "
              f"at each point against the size of the stress-energy there: {pp:.1e}; retarded distance r between {r.min():.1f} and {r.max():.1f} m; "
              f"T k and the trace: {np.abs(Tk).max() / scale:.1e}, {np.abs(tr).max() / scale:.1e}; "
              f"-dm/dtau over 3 m |a| between {ratio.min():.3f} and {ratio.max():.3f}; "
              f"points where the light's energy density is negative: warpax {int(neg_w.sum())}, formula {int(neg_f.sum())}, the same points: {bool((neg_w == neg_f).all())}; "
              f"they are the points where the cosine of the angle to the acceleration exceeds that ratio: {bool((neg_f == (cosang > ratio)).all())}")
    return ok


# ------------------------------------------------------------------ 3. numbers for the shell's mass
def numbers(Mm, rho0):
    M = Mm * c ** 2 / G
    a = G_EARTH / c ** 2
    eta = np.arctanh(UF)
    print(f"   mass {M:.3e} kg = {Mm:.4f} m; one gravity is a = {a:.4e} per metre; change of velocity {UF:.5f} c, rapidity {eta:.5f}")
    print(f"   the light's energy density is nowhere negative only if -dm/dtau >= 3 m a. At the least rate, for one gravity: "
          f"{3 * M * G_EARTH / c:.3e} kg/s turned into light, {3 * M * G_EARTH * c:.3e} W = {3 * M * G_EARTH * c / L_SUN:.2e} times the Sun's output "
          f"(a perfectly directed beam: {M * G_EARTH * c:.3e} W)")
    f3, f1 = np.exp(3 * eta) - 1.0, np.exp(eta) - 1.0
    print(f"   fuel for the change of velocity {UF:.5f} c at that least rate, at any pace: exp(3 x rapidity) - 1 = {f3:.4f} of the final mass = {M * f3:.3e} kg = "
          f"{M * f3 / M_EARTH:.1f} Earth masses; a perfectly directed beam (the momentum balance of special relativity, not a solution of Einstein's equations): {f1:.4f} = {M * f1 / M_EARTH:.1f} Earth masses; ratio {f3 / f1:.3f}; "
          f"if the body's own mass is spent, it loses {1 - np.exp(-3 * eta):.4f} of it")
    print(f"   time for that change at one gravity: {UF * c / G_EARTH / DAY:.2f} days far away; at the least rate and one gravity the mass falls by the factor e in c/(3 g) = {c / (3 * G_EARTH) / DAY:.1f} days")
    for rr in (20.0, 30.0):
        qav = 3 * Mm * a / (4 * np.pi * rr * rr)
        flux = 3 * M * G_EARTH * c / (4 * np.pi * rr * rr)
        loc = 1.0 / (1.0 - 2.0 * Mm / rr)
        print(f"   at {rr:.0f} m, one gravity, least rate: energy density of the light {qav:.3e} per m^2 on average over directions "
              f"= {qav * c ** 4 / G:.3e} J/m^3, zero straight ahead and {2 * qav * c ** 4 / G:.3e} J/m^3 straight behind; "
              f"that is {qav / rho0:.2e} and {2 * qav / rho0:.2e} of the wall's peak density; "
              f"flux {flux:.3e} W/m^2, which a black body would emit at {(flux / SIGMA) ** 0.25:.3e} K; all of these as counted far away (q with k normalised at the body); "
              f"an observer at rest at that distance measures 1/(1 - 2m/r) = {loc:.3f} times as much: {qav * loc * c ** 4 / G:.3e} J/m^3 on average and "
              f"{2 * qav * loc * c ** 4 / G:.3e} J/m^3 straight behind ({qav * loc / rho0:.2e} and {2 * qav * loc / rho0:.2e} of the wall's peak density), "
              f"flux {flux * loc:.3e} W/m^2, black body {(flux * loc / SIGMA) ** 0.25:.3e} K")
    return M


# ------------------------------------------------------------------ figure
def figure(M):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyArrowPatch

    from figures import AXIS, BLUE, INK, INK2, ORANGE, SURFACE, titled

    eta = np.arctanh(UF)
    fig, (a, b) = plt.subplots(1, 2, figsize=(12.4, 5.4), gridspec_kw=dict(width_ratios=[1.0, 1.0], wspace=0.34))
    titled(fig, "A shell pushed by its own light: an exact solution, at three times the fuel of a perfect beam",
           "Kinnersley's photon rocket with the mass of the paper's shell, taken as the field outside it. Wall, cabin and shift are not part of it", top=0.78)

    th = np.linspace(0.0, 2.0 * np.pi, 721)
    R = 20.0 + 24.0 * (1.0 - np.cos(th)) / 2.0             # distance from the wall proportional to the light sent that way
    a.set_aspect("equal")
    a.fill(R * np.cos(th), R * np.sin(th), fc=ORANGE, alpha=0.25, ec=ORANGE, lw=1.5)
    a.add_patch(Circle((0, 0), 20, fc="#ececec", ec=AXIS, lw=0.8))
    a.add_patch(Circle((0, 0), 10, fc=SURFACE, ec=AXIS, lw=0.8))
    a.add_patch(FancyArrowPatch((21.5, 0), (34.5, 0), arrowstyle="-|>", mutation_scale=18, lw=3, color=BLUE, zorder=3))
    a.text(28.0, 3.0, "gains\nspeed", color=INK, ha="center", va="bottom", fontsize=9.5)
    a.text(-32.0, 0.0, "most light\ngoes backward", color=INK, ha="center", va="center", fontsize=9.5)
    a.text(28.0, -4.0, "none straight\nahead", color=INK2, ha="center", va="top", fontsize=9.5)
    a.text(0, 15, "wall", color=INK2, ha="center", va="center", fontsize=9.5)
    a.text(0, 0, "cabin", color=INK2, ha="center", va="center", fontsize=9.5)
    a.set_xlim(-48, 38); a.set_ylim(-36, 36)
    a.set_xticks([-40, -20, 0, 20]); a.set_yticks([-20, 0, 20])
    a.set_xlabel("along the motion (m)")
    a.grid(False)
    a.set_anchor("N")
    a.set_title("Where the light goes, at the least rate that keeps\nits energy density from turning negative", loc="left", fontsize=11)

    vals = [M * (np.exp(eta) - 1.0) / M_EARTH, M * (np.exp(3.0 * eta) - 1.0) / M_EARTH]
    b.barh([1, 0], vals, color=[INK2, ORANGE], height=0.5)
    for y, v in zip((1, 0), vals):
        b.text(v + 1.5, y, f"{v:.1f} Earth masses", color=INK, ha="left", va="center", fontsize=10)
    b.set_yticks([1, 0])
    b.set_yticklabels(["a perfectly\ndirected beam", "this exact\nsolution"])
    b.set_xlim(0, 125); b.set_ylim(-0.6, 1.6)
    b.set_xlabel("fuel turned into light for a gain of 3.4 % of light speed (Earth masses)")
    b.grid(axis="y", visible=False)
    b.set_anchor("N")
    b.set_title("What it costs: the shell weighs 2.4 Jupiters", loc="left", fontsize=11)
    fig.savefig(HERE / "photon_rocket.png", dpi=150)
    print(f"   figure: {(HERE / 'photon_rocket.png').name}")


def main():
    p = profile(1 / 3)
    Mm, rho0 = float(p["M"]), float(p["rho0"])
    print("1. Kinnersley's photon rocket in retarded coordinates (sympy)")
    f, k = symbolic()
    print("2. the same solution in Cartesian coordinates, Kerr-Schild form, for a worldline accelerated in two directions (warpax)")
    n = numeric(Mm)
    print("3. numbers for the mass of the paper's shell")
    M = numbers(Mm, rho0)
    figure(M)
    print(f"all checks passed: {bool(f and k and n)}")


if __name__ == "__main__":
    main()
