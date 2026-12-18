"""
comoving_frame.py -- register row C6: is the "constant velocity comoving frame" a legitimate object?

The claim. Helmerich et al. 2024, section 4.1: "To analyze the metric, the commonly used Galilean
transformation is applied: x' = x - v_s t ... The metric being in a comoving frame removes the necessity
for time derivatives". Fuchs et al. 2024, section 2.1: the shell "will be constructed in comoving
coordinates in which the metric tensor does not depend on time".
The objection. Barzegar, Buchert and Vigneron 2026, Error 12: Helmerich et al. "made another wrong
statement that the Alcubierre and Van Den Broeck metrics can be transformed to time-independent metrics,
i.e., admitting global timelike Killing vector field"; Error 11 (iii): the claim that the Alcubierre
metric admits a global timelike Killing vector "is clearly wrong".

What can be computed.
  1. Symbolically (SymPy), for an arbitrary shape function f and constant speed v: the vector
     K = d/dt + v d/dx is a Killing vector of the Alcubierre and of the Van Den Broeck metric, and its
     norm is -1 + v^2 (1 - f)^2, respectively -1 + B^2 v^2 (1 - f)^2.
  2. Numerically, with warpax's own time-dependent Alcubierre metric and automatic differentiation:
     the same Lie derivative at random points.
  3. For the warp shell: the Killing vector is d/dt itself, with norm g_tt = -N^2.
  4. Who the passenger is. In the cavity of the shell the metric is -N0^2 dt^2 - 2 v dt dx + dx^2 + ...
     Symbolically: its inertial coordinates, and the velocity w of the frame in which an observer at
     rest in the shell has zero covariant momentum (the paper's condition u_i = 0).
  5. Numbers for the paper's shell. Two free-falling observers: one at rest relative to the shell, and
     the one of the paper's eq. (8), u_i = 0, dx/dt = -beta^x. Their relative speed, measured in the
     cavity, the time the second needs to reach the wall, and their energies.
  6. The paper's Figure 2 construction (the Alcubierre metric after a Lorentz boost with the bubble's
     velocity), symbolically: where the shift is, and which observers the passengers are in that frame.

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\comoving_frame.py
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("JAX_PLATFORMS", "cpu")
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def lie_derivative(g, K, X):
    """(L_K g)_ab = K^c d_c g_ab + g_cb d_a K^c + g_ac d_b K^c."""
    n = len(X)
    L = sp.zeros(n, n)
    for a in range(n):
        for b in range(n):
            L[a, b] = sum(K[c] * sp.diff(g[a, b], X[c]) + g[c, b] * sp.diff(K[c], X[a]) + g[a, c] * sp.diff(K[c], X[b])
                          for c in range(n))
    return L.applyfunc(sp.simplify)


def symbolic():
    t, x, y, z = X = sp.symbols("t x y z", real=True)
    v = sp.symbols("v", positive=True)
    rs = sp.sqrt((x - v * t) ** 2 + y ** 2 + z ** 2)
    f = sp.Function("f")(rs)
    B = sp.Function("B")(rs)
    K = sp.Matrix([1, v, 0, 0])
    out = {}
    fs, Bs = sp.symbols("f B", real=True)                              # f and B as plain symbols, for printing
    metrics = lambda f_, B_: (
        ("Alcubierre", sp.Matrix([[-1 + v ** 2 * f_ ** 2, -v * f_, 0, 0], [-v * f_, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])),
        ("Van Den Broeck", sp.Matrix([[-1 + B_ ** 2 * v ** 2 * f_ ** 2, -B_ ** 2 * v * f_, 0, 0], [-B_ ** 2 * v * f_, B_ ** 2, 0, 0],
                                      [0, 0, B_ ** 2, 0], [0, 0, 0, B_ ** 2]])),
    )
    for (name, g), (_, gs) in zip(metrics(f, B), metrics(fs, Bs)):
        L = lie_derivative(g, K, X)
        norm = sp.factor((K.T * gs * K)[0, 0] + 1) - 1
        # the Galilean form: x = x' + v t, new components g'_tt = g(K, K), g'_tx = g_tx + v g_xx
        gtx = sp.factor(gs[0, 1] + v * gs[1, 1])
        out[name] = (L == sp.zeros(4, 4), norm, gtx)
        print(f"   {name}: Lie derivative of the metric along d/dt + v d/dx vanishes identically: {L == sp.zeros(4, 4)}")
        print(f"      norm of that vector = {norm};   comoving g_tx = {gtx};   f and B depend on (x - v t, y, z) only")
    return out


def numeric():
    import jax
    jax.config.update("jax_enable_x64", True)
    import jax.numpy as jnp
    from warpax.benchmarks.alcubierre import AlcubierreMetric
    rng = np.random.default_rng(0)
    worst, norm_err, most = 0.0, 0.0, -np.inf
    for v in (0.1, 0.5, 0.9, 2.0):
        m = AlcubierreMetric(v_s=v, R=15.0, sigma=0.5)
        K = jnp.array([1.0, v, 0.0, 0.0])
        dg = jax.jit(jax.jacfwd(lambda q, m=m: m(q)))
        gfn = jax.jit(lambda q, m=m: m(q))
        hi = -np.inf
        for _ in range(400):
            q = jnp.asarray(np.concatenate([[rng.uniform(-50, 50)], rng.uniform(-40, 40, 3)]))
            L = np.asarray(jnp.einsum("abc,c->ab", dg(q), K))
            g = np.asarray(gfn(q))
            worst = max(worst, np.abs(L).max())
            nk = float(K @ g @ K)
            fval = float(-g[0, 1] / v)
            norm_err = max(norm_err, abs(nk - (-1 + v ** 2 * (1 - fval) ** 2)))
            hi = max(hi, nk)
        print(f"   v = {v}: largest norm of d/dt + v d/dx over the sample {hi:+.4f} ({'timelike everywhere sampled' if hi < 0 else 'spacelike outside the bubble'})")
        most = max(most, hi)
    print(f"   largest |Lie derivative| over 1600 points: {worst:.1e};  largest deviation of the norm from -1 + v^2 (1 - f)^2: {norm_err:.1e}")


def cavity_frames():
    """Symbolic: the cavity metric -N0^2 dt^2 - 2 v dt dx + dx^2, its own inertial coordinates, and the frame A,
    moving at -w relative to the shell, in which an observer at rest in the shell has zero covariant momentum."""
    t, x, N0, v, w = sp.symbols("t x N0 v w", positive=True)
    g = sp.Matrix([[-N0 ** 2, -v], [-v, 1]])
    # (a) inertial coordinates of the cavity: T = sqrt(N0^2 + v^2) t, X = x - v t
    J = sp.Matrix([[sp.sqrt(N0 ** 2 + v ** 2), 0], [-v, 1]])            # d(T, X) / d(t, x)
    flat = sp.simplify(J.T * sp.diag(-1, 1) * J - g)
    print(f"   (a) T = sqrt(N0^2 + v^2) t, X = x - v t turns the cavity metric into -dT^2 + dX^2: {flat == sp.zeros(2, 2)}")
    print("       an observer at rest in the shell (x fixed) moves at dX/dT = -v / sqrt(N0^2 + v^2) in these coordinates")
    # (a') the shift of the cavity removed by a change of the time coordinate alone: t = t' - v x / N0^2
    Jg = sp.Matrix([[1, -v / N0 ** 2], [0, 1]])                        # d(t, x) / d(t', x)
    gg = (Jg.T * g * Jg).applyfunc(sp.simplify)
    print(f"   (a') t' = t + v x / N0^2 alone gives g_t't' = {gg[0, 0]}, g_t'x = {gg[0, 1]}, g_xx = {sp.factor(gg[1, 1])}: "
          "inside the cavity the shift is a choice of time coordinate")
    # (b) observer at rest in the shell, and its covariant momentum in a frame in which the shell moves at +w
    u_up = sp.Matrix([1 / N0, 0])
    u_dn = g * u_up
    gam = 1 / sp.sqrt(1 - w ** 2)
    Jinv = sp.Matrix([[gam, -gam * w], [-gam * w, gam]])                # d(t, x) / d(t_A, x_A) for x_A = gam (x + w t)
    uA = sp.simplify(Jinv.T * u_dn)
    sol = sp.solve(sp.Eq(uA[1], 0), w)
    print(f"   (b) observer at rest in the shell: u_x = {u_dn[1]}; in the frame A in which the shell moves at +w: u_x(A) = {sp.factor(uA[1])}")
    print(f"       it vanishes for w = {sol[0]}")
    return sol[0]


def passenger():
    from circulation import c, profile
    p = profile(1 / 3)
    N0, v, R1 = p["N"][0], 0.02, 10.0
    u_x = -v / N0
    w = (v / N0) / np.sqrt(1 + v ** 2 / N0 ** 2)
    print(f"   cavity of the paper's shell: g_tt = -{N0 ** 2:.4f}, g_tx = -{v}, g_xx = 1")
    print(f"   observer at rest relative to the shell: dx/dt = 0, u_x = {u_x:.4f} (not zero), energy per unit mass {N0:.4f}")
    print(f"   observer of eq. (8), u_i = 0: dx/dt = {v} of far-away time; speed relative to the shell measured in the cavity {w:.5f} c")
    print(f"   at that speed the nominal {R1:.0f} m from the centre to the inner radius R1 take {R1 / (v * c) * 1e6:.3f} microseconds of "
          f"far-away time, {R1 / (v * c) * np.sqrt(N0 ** 2 + v ** 2) * 1e6:.3f} of its own (uniform cavity assumed; as built, see below)")
    print(f"   energy per unit mass of that observer, E = -u_t = {np.sqrt(N0 ** 2 + v ** 2):.4f}: below 1, so it cannot leave the shell; "
          f"leaving needs a speed of {np.sqrt(1 - N0 ** 2):.3f} c in the cavity")
    print(f"   frame in which the observer at rest in the shell has u_x = 0: the shell moves at w = v / N0^2 = {v / N0 ** 2:.5f} c in it")
    # the construction as built: its smoothed wall reaches into the nominal cavity. Where does the eq. (8) observer,
    # released at the centre along the shift, meet matter, and how far would it get if it passed through matter freely?
    r, N, B, S, rho = p["r"], p["N"], p["B"], p["S"], p["rho"] / p["rho0"]
    E = np.sqrt(N0 ** 2 + v ** 2)                                  # conserved energy per unit mass; the motion stays on the axis
    D = N ** 2 * B + v ** 2 * S ** 2
    root = v ** 2 * S ** 2 * E ** 2 + N ** 2 * (B * E ** 2 - D)    # vanishes where N = E: the turning point
    turn = int(np.argmax(root <= 0))
    px = (-v * S * E + np.sqrt(np.clip(root, 0, None))) / N ** 2
    speed = ((v * S * E + N ** 2 * px) / D) / ((B * E - v * S * px) / D)          # dx/dt on the axis
    t_of = lambda i: (np.trapezoid(1 / speed[:i + 1], r[:i + 1]) + r[0] / speed[0]) / c * 1e6
    print("   in the construction as built (smoothed wall), the eq. (8) observer released at the centre along the shift:")
    for level in (1e-6, 1e-3, 1e-2, 1e-1):
        i = int(np.argmax(rho > level))
        if i < turn:
            print(f"      reaches matter of density {level:g} rho0 at r = {r[i]:.2f} m after {t_of(i):.3f} microseconds of far-away time, "
                  f"moving at dx/dt = {speed[i]:.4f}")
        else:
            print(f"      does not reach matter of density {level:g} rho0 (at r = {r[i]:.2f} m)")
    print(f"      if it passed through the matter freely it would turn back at r = {r[turn]:.2f} m, where the lapse equals its energy "
          f"{E:.4f} (density there {rho[turn]:.3f} rho0); the metric is uniform to 1e-9 below r = {r[int(np.argmax(np.abs(N - N0) > 1e-9))]:.2f} m")


def figure_two():
    """The paper's Figure 2: the Alcubierre metric after a Lorentz boost with the bubble's own velocity (section 2.1,
    "a shift vector that is zero at r_s >> R and a non-zero shift vector inside the passenger volume"). Symbolic:
    the boosted components inside and outside the bubble, and the passenger of the original frame (u_i = 0 there,
    moving with the bubble) expressed in the boosted frame."""
    v, f = sp.symbols("v f", positive=True)
    gam = 1 / sp.sqrt(1 - v ** 2)
    g = sp.Matrix([[-1 + v ** 2 * f ** 2, -v * f], [-v * f, 1]])        # (t, x) block of the Alcubierre metric
    J = sp.Matrix([[gam, gam * v], [gam * v, gam]])                     # d(t, x) / d(t', x'):  t = gam (t' + v x'), x = gam (x' + v t')
    gp = (J.T * g * J).applyfunc(sp.factor)
    inside, outside = gp.subs(f, 1).applyfunc(sp.factor), gp.subs(f, 0).applyfunc(sp.simplify)
    print("   x - v t = x' / gamma: the boosted metric does not depend on t'")
    print(f"   outside the bubble (f = 0): g'_tt = {outside[0, 0]}, g'_tx = {outside[0, 1]}, g'_xx = {outside[1, 1]}")
    print(f"   inside the bubble  (f = 1): g'_tt = {inside[0, 0]}, g'_tx = {inside[0, 1]}, g'_xx = {inside[1, 1]}")
    u_up = sp.Matrix([1, v])                                            # the passenger of the original frame: u_i = 0, dx/dt = v
    u_dn = g.subs(f, 1) * u_up
    up_b = (J.inv() * u_up).applyfunc(sp.simplify)
    dn_b = (J.T * u_dn).applyfunc(sp.simplify)
    print(f"   the passenger of the original frame (u_i = 0, dx/dt = v): in the boosted frame u^x' = {up_b[1]}, u_x' = {sp.factor(dn_b[1])}")
    print("   so in the frame of Figure 2 the passengers are the observers with u^i = 0; the condition u_i = 0 selects other observers there")
    return inside, outside, up_b, dn_b


def main():
    print("1. symbolic, arbitrary shape function, constant v")
    symbolic()
    print("2. numeric, warpax's Alcubierre metric (R = 15, sigma = 0.5)")
    numeric()
    print("3. the warp shell: stationary by construction, Killing vector d/dt with norm g_tt = -N^2 < 0 everywhere")
    print("4. the cavity: its inertial coordinates, and the frame in which the observer at rest in the shell has no momentum")
    cavity_frames()
    print("5. the two free-falling observers in the cavity of the paper's shell (shift 0.02)")
    passenger()
    print("6. the paper's Figure 2: the Alcubierre metric after a Lorentz boost with the bubble's velocity")
    figure_two()


if __name__ == "__main__":
    main()
