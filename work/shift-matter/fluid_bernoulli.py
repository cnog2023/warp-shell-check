"""Can a perfect fluid enclose an empty cabin and carry the circulation of a shift? (note 19, section 8)

The theorem used. In a stationary spacetime with Killing vector xi, a perfect fluid in stationary flow has

    E = h * Gamma * Z      constant along every flow line,

with h = (rho + p) / n the enthalpy per unit rest mass, Z = sqrt(-xi.xi) the redshift factor (the rate of a
clock at rest against a far-away one) and Gamma >= 1 the Lorentz factor of the fluid relative to the observers
at rest, so that -u.xi = Gamma Z. This is the relativistic form of Bernoulli's theorem. Derivation: the current
T^a_b xi^b is conserved because xi is a Killing vector, and it equals n u^a (h u.xi) + p xi^a. With rest mass
conserved (div(n u) = 0) and the pressure unchanged along xi, its divergence is n u^a d_a (h u.xi) = 0. Along a
flow line dh = dp / n as long as the fluid element keeps its entropy, so h >= h0, its value at zero pressure,
wherever p >= 0. In the Newtonian limit the theorem reads h + u^2/2 + Phi = constant.

Where the axis meets the cabin's face. Take a perfect fluid (rho + p > 0, pressure never negative) in stationary
flow that is symmetric about the axis, around an empty cabin bounded by a free surface that is smooth where the
axis meets it. At that point P the pressure is zero and the fluid is at rest: a stationary free surface is not
crossed, and on the axis there is no sideways motion. On the flow line along the axis that starts or ends at P,
E = h0 Z(P), hence Z(Q) = Z(P) h0 / (h Gamma) <= Z(P) at every point Q of it. For fluid at rest next to P,
hydrostatic balance dp = -(rho + p) dln Z says the same: the pressure falls where Z rises. So if Z rises from P
into the wall, the fluid next to P would need a negative pressure, whether it moves or not.

A body made of fluid, symmetric about the axis, in steady flow without swirl (the steps came out of the two
independent checks of 18 December; note 19, sections 8 and 12, has them in full with their conditions):
 1. On the cabin's face p = 0, so Gamma Z is constant along each flow line of the face. Without swirl those are
    meridians; they end at points of rest, the poles among them. Hence Z <= Z(P) on the whole face.
 2. In the empty cabin the flux law of circulation.py gives D_j (N^3 f^ij) = 0. Without swirl, and with a
    regular axis, f = 0 there, and Z is harmonic in the cabin.
 3. A harmonic function is largest on the boundary, here at P, and at such a point of a smooth boundary it
    increases outward (Hopf's lemma) unless it is constant. Z has continuous first derivatives across a face
    without a surface layer, so Z rises from P into the wall and the fluid there would need a negative pressure.
 4. If Z is constant in the cabin (a flat cabin), its gradient vanishes on the face and
    D^2 Z = 4 pi Z [(rho + p)(2 Gamma^2 - 1) + 2p] - (Z^3 / 4) f_ij f^ij decides. For a liquid the density at
    the face is not zero and Z rises into the wall as 2 pi rho Z d^2. For fluid of one entropy at rest next
    to P, Hopf's lemma from the side of the wall gives a contradiction. For a gas in motion next to P this
    local route fails: a density that vanishes on the face can leave Z below Z(P) on the axis (part 7 has an
    example).
 5. A second route, which uses the whole body: Bernoulli's constant carries from P along the axis to the pole
    of the outer surface and over that surface, so Z <= Z(P) on the outer surface. If the matter term of the
    equation in 4 is nowhere below the twist term, Z is subharmonic inside the outer surface and cannot be as
    large at the interior point P as anywhere on that surface. In Newtonian gravity there is no twist term.

This script evaluates, for the paper's shell, from the 1D replica and from WarpFactory's exported slices
(two implementations): Z on the axis (in the paper's metric g_tt = -N(r)^2 whatever the shift, so Z = N(r));
the energy flux along the axis; the speed at which a fluid would have to move there; the stress along the axis
that the paper's own matter has; and the rise of Z through the wall at the four compactnesses. Part 7 checks
pieces of the steps above: the equation for Z (on the replica at zero shift, and symbolically on a rotating
frame), the size of its twist term in the paper's geometry, the example for step 4, and the two uses of the
maximum principle on explicit bodies in Newtonian gravity. It computes no fluid solution.

Run:  .venv/Scripts/python work/shift-matter/fluid_bernoulli.py
"""
import sys
from pathlib import Path

import numpy as np
from scipy.special import ellipk

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from circulation import (FACTORS, flux, load_slice, matter_velocity, profile, static_flux,  # noqa: E402
                         wf_eulerian_matrix)

SHIFT = 0.02          # the paper's point, slice b5 of run-fine at C = 1/3


def edges(p, floor=1e-3):
    """Inner and outer radius of the matter: density above floor times the peak."""
    k = np.flatnonzero(p["rho"] > floor * p["rho0"])
    return p["r"][k[0]], p["r"][k[-1]]


def speed_for_flux(q, rho, pr):
    """Speed u (share of c) of the frame in which a radial energy flux q vanishes, given the energy density and
    the radial stress measured at rest: u / (1 + u^2) = q / (rho + pr). For a perfect fluid this is its speed."""
    with np.errstate(divide="ignore", invalid="ignore"):
        y = np.clip(np.where(rho + pr > 0, q / (rho + pr), 0.0), 0, 0.5)
        return np.where(y > 1e-12, (1 - np.sqrt(1 - 4 * y ** 2)) / (2 * y), y)


def stress_along_x(s, row):
    """Stress along x over energy density in the frame in which no energy flows, for one row of cells of a slice:
    eigenvalues of the solver's T^mu_nu; the timelike eigenvector carries minus the energy density, the spacelike
    one with the largest x-part the stress along the axis. nan where the stress-energy is negligible."""
    g, T = s["g"][:, row], s["T"][:, row]
    M = wf_eulerian_matrix(g)
    Tm = np.einsum("nia,nab,njb,njk->nik", M, T, M, g)
    lam, vec = np.linalg.eig(Tm)
    lam, V = lam.real, vec.real.transpose(0, 2, 1)
    norms = np.einsum("nki,nij,nkj->nk", V, g, V)
    out = np.full(len(g), np.nan)
    for i in np.flatnonzero(((norms < 0).sum(axis=1) == 1) & (np.abs(T).max(axis=(1, 2)) > 1e-3 * s["rho0"])):
        t = int(np.argmax(norms[i] < 0))
        k = max((j for j in range(4) if j != t), key=lambda j: abs(V[i, j, 1]) / np.sqrt(abs(norms[i, j])))
        out[i] = lam[i, k] / -lam[i, t]
    return out


# ------------------------------------------------------------------ Newtonian bodies for part 7
def shell_potential(r, m=1.0, r1=1.0, r2=2.0):
    """Uniform shell between r1 and r2 (G = 1): constant inside, -m/r outside."""
    rho = m / (4 * np.pi / 3 * (r2 ** 3 - r1 ** 3))
    rr = np.maximum(r, 1e-300)
    wall = -(4 * np.pi * rho / 3) * (r ** 2 - r1 ** 3 / rr) - 2 * np.pi * rho * (r2 ** 2 - r ** 2)
    return np.where(r <= r1, -2 * np.pi * rho * (r2 ** 2 - r1 ** 2), np.where(r <= r2, wall, -m / rr))


def body_potential(w, z, mc, bc, ac, mr, ar):
    """Shell of mass 1 around a cabin of radius 1, two caps (uniform balls of mass mc and radius ac on the axis
    at +-bc) and a thin ring (mass mr, radius ar, equatorial plane). w is the distance from the axis."""
    out = shell_potential(np.hypot(w, z))
    for sgn in (1, -1):
        d = np.hypot(w, z - sgn * bc)
        out = out - mc * np.where(d >= ac, 1 / np.maximum(d, 1e-300), (3 * ac ** 2 - d ** 2) / (2 * ac ** 3))
    d2 = (w + ar) ** 2 + z ** 2
    return out - mr * (2 / np.pi) * ellipk(4 * ar * w / d2) / np.sqrt(d2)


def pole_and_face(mc, bc, ac, mr, ar, th=np.linspace(0, np.pi / 2, 181), e=1e-6):
    """Potential at the pole of the cabin's face (r = 1) minus its largest value on that face, its slope at the
    pole into the wall, and the potential at that pole minus its largest value on the sphere r = 2, the outer
    surface of the shell (caps and ring may reach beyond it)."""
    face = body_potential(np.sin(th), np.cos(th), mc, bc, ac, mr, ar)
    outer = body_potential(2 * np.sin(th), 2 * np.cos(th), mc, bc, ac, mr, ar)
    z = np.array([1 + e, 1 - e])
    out, ins = body_potential(np.zeros(2), z, mc, bc, ac, mr, ar)
    return face[0] - face.max(), (out - ins) / (2 * e), face[0] - outer.max()


def symbolic_checks():
    """Two pieces of algebra for part 7, with sympy. Returns the residual of the equation for Z on a frame
    rotating at angular velocity Om in flat space, D^2 Z and f_ij f^ij there, and for the example of step 4 the
    Laplacian of w = 6 b^2 d^3 - d^5 (b the distance from the axis, d the depth below a flat face), its value
    and slope on the face and its value on the axis. The example is from the third independent check; the one
    used before it, b^2 d^2 / 2 - d^4 / 6, has a Laplacian that vanishes on the axis and not on the face."""
    import sympy as sp
    b, d, Om = sp.symbols("b d Omega", positive=True)
    Z = sp.sqrt(1 - Om ** 2 * b ** 2)                 # ds^2 = -Z^2 (dt - w dphi)^2 + db^2 + (b^2 / Z^2) dphi^2 + dz^2
    w_phi = Om * b ** 2 / Z ** 2
    root_h = b / Z
    f2 = sp.simplify(2 * sp.diff(w_phi, b) ** 2 * Z ** 2 / b ** 2)
    lap_Z = sp.simplify(sp.diff(root_h * sp.diff(Z, b), b) / root_h)
    resid = sp.simplify(lap_Z + Z ** 3 * f2 / 4)
    w = 6 * b ** 2 * d ** 3 - d ** 5
    lap_w = sp.factor(sp.diff(b * sp.diff(w, b), b) / b + sp.diff(w, d, 2))
    return resid, sp.simplify(lap_Z * Z ** 3), sp.simplify(f2 * Z ** 6), lap_w, w.subs(d, 0), sp.diff(w, d).subs(d, 0), w.subs(b, 0)


def main():
    p = profile(1 / 3)
    r, N, rho = p["r"], p["N"], p["rho"] / p["rho0"]
    Z0 = N[0]
    r_in, r_out = edges(p)
    at = lambda R: float(np.interp(R, r, N))

    print("1. redshift factor Z = sqrt(-g_tt) of the paper's shell (C = 1/3), 1D replica")
    print(f"   cavity: Z = {Z0:.6f} at r = {r[0]:.2f} m")
    print("   r [m] | Z | Z / Z(cavity) - 1 | density / peak")
    for R in (3.4, r_in, 8.4, 10.0, 12.3, 15.0, 17.7, 20.0, 21.61, r_out, 30.0, 50.0):
        print(f"   {R:6.2f} | {at(R):.6f} | {at(R) / Z0 - 1:.3e} | {float(np.interp(R, r, rho)):.4f}")
    dZ = np.gradient(N, r)
    wall = (r >= r_in) & (r <= r_out)
    print(f"   matter (density above 0.001 of the peak) from {r_in:.2f} to {r_out:.2f} m; dZ/dr there between "
          f"{dZ[wall].min():.3e} and {dZ[wall].max():.3e} per metre: Z rises all the way")
    for tol in (1e-9, 1e-6, 1e-3):
        print(f"   Z exceeds the cavity value by {tol:.0e} from r = {r[np.argmax(N / Z0 - 1 > tol)]:.2f} m")
    print(f"   smallest dZ/dr over the whole table: {dZ.min():.2e} per metre (zero or rounding in the cavity)")

    print("2. the same from WarpFactory's exported slices (central plane, cells within 0.15 m of the axis)")
    print("   shift | cells | largest |sqrt(-g00) - Z(r) of the replica| | largest |g00 - g00 at zero shift|")
    s0 = load_slice(1, 1)
    for b in (1, 5, 8):
        s = load_slice(1, b)
        axis = np.abs(s["Y"]) < 0.15
        rr = np.hypot(s["X"], s["Y"])
        ok = axis & (rr <= r[-1])
        Zs = np.sqrt(-s["g"][..., 0, 0])
        d0 = np.abs(s["g"][..., 0, 0] - s0["g"][..., 0, 0]).max()
        print(f"   {s['beta']:.4f} | {int(ok.sum())} | {np.abs(Zs[ok] - np.interp(rr[ok], r, N)).max():.2e} | {d0:.2e}")
    s = load_slice(1, 5)
    rr = np.hypot(s["X"], s["Y"])
    Zs = np.sqrt(-s["g"][..., 0, 0])
    order = np.argsort(rr.ravel())
    zs, rs = Zs.ravel()[order], rr.ravel()[order]
    print(f"   whole plane at the paper's point: Z from {zs.min():.6f} (r = {rs[np.argmin(zs)]:.2f} m) to "
          f"{zs.max():.6f} (r = {rs[np.argmax(zs)]:.2f} m); largest drop of Z from one cell to the next in "
          f"radius: {max(0.0, float(-(np.diff(zs)).min())):.2e}")

    print(f"3. the energy flux along the axis at the paper's point (shift {SHIFT}), observers at rest in the shell")
    fl = flux(p)
    q_law, qt_law = SHIFT * fl[0], SHIFT * fl[1]     # q_r on the front axis (cos = 1) and q_theta / sin, 1/m^2
    qmax = q_law.max()
    on = np.flatnonzero(q_law > 1e-3 * qmax)
    r_end = r[on[-1]]
    print(f"   from the law (replica): outward at the front, largest at r = {r[np.argmax(q_law)]:.2f} m; above 0.001 of "
          f"the largest from {r[on[0]]:.2f} to {r_end:.2f} m, where Z is {at(r[on[0]]):.4f} and {at(r_end):.4f}; "
          f"smallest value anywhere {q_law.min() / qmax:.1e} of the largest (rounding: never inward)")
    q_r, q_t, rr, cth, sth = static_flux(s)
    axis = (np.abs(s["Y"]) < 0.15) & (rr > 1.0) & (rr < 29.0)
    law_here = np.interp(rr, r, q_law) * cth
    front, rear = axis & (s["X"] > 0), axis & (s["X"] < 0)
    print(f"   from WarpFactory's stress-energy, {int(axis.sum())} cells within 0.15 m of the axis ({int(front.sum())} at "
          f"the front, {int(rear.sum())} at the rear): largest |q_r - law| = {np.abs(q_r - law_here)[axis].max() / qmax:.1e} "
          f"of the largest flux; sideways part |q_theta| at most {np.abs(q_t)[axis].max() / qmax:.1e} in these cells, which "
          f"lie 0.1 m beside the axis, and within {np.abs(q_t - np.interp(rr, r, qt_law) * sth)[axis].max() / qmax:.1e} of the "
          f"law's value there (the law's sideways part is proportional to the sine of the polar angle and is zero on the axis)")
    big = np.abs(law_here) > 1e-3 * qmax
    print(f"   sign of q_r in the cells where the flux exceeds 0.001 of the largest: outward in {int((q_r > 0)[front & big].sum())} "
          f"of {int((front & big).sum())} such cells at the front, inward in {int((q_r < 0)[rear & big].sum())} of "
          f"{int((rear & big).sum())} at the rear")

    print("4. how fast a perfect fluid with the shell's energy density and radial stress would have to move along the axis, "
          "what Bernoulli allows, and the stress the paper's own matter has there")
    u_law = speed_for_flux(q_law, p["rho"], p["pr"])
    with np.errstate(divide="ignore", invalid="ignore"):
        st_law = (p["pr"] - u_law ** 2 * p["rho"]) / (p["rho"] - u_law ** 2 * p["pr"])   # stress / energy density, frame without flux
    speed, _, _ = matter_velocity(s)
    row = int(np.argmin(np.abs(s["Y"][0] - 0.1)))    # the line of cells 0.1 m beside the axis
    xs, us, st = s["X"][:, row], speed[:, row], stress_along_x(s, row)
    cell = lambda X: int(np.argmin(np.abs(xs - X)))
    print("   each row is one pair of cells, at +x and -x, and the law at the radius of those cells")
    print("   x [m] | r [m] | flux / largest | speed needed, from the law | speed of the matter in WarpFactory's stress-energy "
          "(front, rear) | Z / Z(inner face) - 1 | 1 / Gamma - 1 | stress along the axis over energy density in the frame "
          "without flux: from the law | in WarpFactory's stress-energy (front, rear)")
    for X in (6.1, 8.5, 10.1, 12.3, 14.3, 14.9, 15.1, 17.7, 20.1, 21.1):
        i, j = cell(X), cell(-X)
        R = float(np.hypot(xs[i], 0.1))
        u = float(np.interp(R, r, u_law))
        print(f"   {xs[i]:5.1f} | {R:7.4f} | {float(np.interp(R, r, q_law)) / qmax:.4f} | {u:.4f} | {us[i]:.4f}, {us[j]:.4f} | "
              f"{at(R) / at(r_in) - 1:+.4f} | {np.sqrt(1 - u ** 2) - 1:+.4f} | {float(np.interp(R, r, st_law)):+.4f} | "
              f"{st[i]:+.4f}, {st[j]:+.4f}")
    k = int(np.argmax(np.where(wall, u_law, 0)))
    gk = 1 / np.sqrt(1 - u_law[k] ** 2)
    print(f"   largest speed needed on the axis: {u_law[k]:.4f} c at r = {r[k]:.2f} m (Lorentz factor {gk:.4f}); there Z would "
          f"have to be at most {1 / gk:.4f} of its value at the inner face and is {at(r[k]) / at(r_in):.4f} of it; at the end "
          f"of the flow along the axis ({r_end:.2f} m) it is {at(r_end) / at(r_in):.4f} of it")
    h_k = at(r_in) / (gk * at(r[k]))
    h_e = np.sqrt(1 - u_law[on[-1]] ** 2) * at(r_in) / at(r_end)
    print(f"   the enthalpy Bernoulli would give a fluid that starts at rest and without pressure at the inner face, "
          f"h/h0 = Z(inner face) / (Gamma Z): {h_k:.4f} at {r[k]:.2f} m and {h_e:.4f} at {r_end:.2f} m; below one means a "
          f"negative pressure (for a liquid of fixed density, h/h0 - 1 is the pressure as a share of the rest energy density)")
    print(f"   of that shortfall a fluid at rest would have Z(inner face) / Z - 1 = {at(r_in) / at(r[k]) - 1:+.4f} at "
          f"{r[k]:.2f} m and {at(r_in) / at(r_end) - 1:+.4f} at {r_end:.2f} m; the motion adds "
          f"{h_k - at(r_in) / at(r[k]):+.4f} and {h_e - at(r_in) / at(r_end):+.4f}")
    print(f"   with the inner face taken at 10 m instead of {r_in:.2f} m: Z is {at(r[k]) / at(10.0):.4f} and "
          f"{at(r_end) / at(10.0):.4f} of its value there, h/h0 = {at(10.0) / (gk * at(r[k])):.4f} and "
          f"{np.sqrt(1 - u_law[on[-1]] ** 2) * at(10.0) / at(r_end):.4f}")
    m = (xs > r[on[0]]) & (xs < r_end)
    print(f"   the paper's own matter between {r[on[0]]:.2f} and {r_end:.2f} m on the front row: stress along the axis in the "
          f"frame without flux from {np.nanmin(st[m]):+.4f} to {np.nanmax(st[m]):+.4f} of the energy density there "
          f"(positive: compression); the rope-law term u^2 is at most {np.nanmax(us[m] ** 2):.4f}")

    print("5. the rise of Z through the wall at the four compactnesses (1D replica)")
    print("   C | Z(inner edge of the matter) | Z(10 m) | Z(20 m) | Z(outer edge) | Z(20 m)/Z(10 m) - 1 | "
          "Z(outer)/Z(inner) - 1 | smallest dZ/dr in the matter [1/m]")
    for f in sorted(FACTORS):
        pf = p if f == 1 else profile(FACTORS[f])
        a, b = edges(pf)
        z = lambda R: float(np.interp(R, pf["r"], pf["N"]))
        w = (pf["r"] >= a) & (pf["r"] <= b)
        print(f"   {pf['C']:.4f} | {z(a):.6f} | {z(10.0):.6f} | {z(20.0):.6f} | {z(b):.6f} | {z(20.0) / z(10.0) - 1:.5f} | "
              f"{z(b) / z(a) - 1:.5f} | {np.gradient(pf['N'], pf['r'])[w].min():.2e}")

    print("6. what a perfect fluid would need instead, in the paper's geometry")
    for a, b in ((r_in, r_out), (10.0, 20.0)):
        print(f"   equal Z at the two ends of the axis line through the wall: Z({a:.2f} m) = {at(a):.4f}, "
              f"Z({b:.2f} m) = {at(b):.4f}, ratio {at(b) / at(a):.4f}")
    lo, hi = at(20.0) / at(10.0), at(r_out) / at(r_in)
    print(f"   or a cavity that is not empty: an enthalpy at the inner face {lo:.3f} to {hi:.3f} times its zero-pressure "
          f"value before any motion is counted. For an ideal gas, h/h0 - 1 = (gamma/(gamma - 1)) p / (rest energy "
          f"density): a pressure of {(lo - 1) / 4:.3f} to {(hi - 1) / 4:.3f} of the rest energy density for index 4/3, "
          f"{(lo - 1) / 2:.3f} to {(hi - 1) / 2:.3f} for index 2, {lo - 1:.3f} to {hi - 1:.3f} for a liquid of fixed density")
    print(f"   or fluid that arrives at the wall already moving: a Lorentz factor of {lo:.3f} to {hi:.3f}, that is "
          f"{np.sqrt(1 - 1 / lo ** 2):.2f} to {np.sqrt(1 - 1 / hi ** 2):.2f} c")
    print(f"   the pull of part 4 against graphene's strength over rest energy, 6e-10 (work/shell/RESULTS.md section 6): "
          f"{(1 - h_k) / 6e-10:.1e} and {(1 - h_e) / 6e-10:.1e} times")

    print("7. checks of pieces of the general argument (note 19, section 8)")
    S = p["pr"] + 2 * p["pt"]
    sB = np.sqrt(p["B"])
    lap = np.gradient(r ** 2 * np.gradient(N, r) / sB, r) / (r ** 2 * sB)
    src = 4 * np.pi * N * (p["rho"] + S)
    inner = (r > 3.0) & (r < 28.0)
    print(f"   a. the equation for Z at zero shift on the replica, D^2 Z = 4 pi Z (rho + p_r + 2 p_t): largest difference "
          f"{np.abs(lap - src)[inner].max() / np.abs(src).max():.1e} of the largest value, between 3 and 28 m")
    resid, lap_rot, f2_rot, lap_w, w_face, dw_face, w_axis = symbolic_checks()
    print(f"   b. its twist term on a frame rotating at angular velocity Omega in flat space (symbolic): "
          f"D^2 Z + (Z^3 / 4) f_ij f^ij = {resid}, with D^2 Z = ({lap_rot}) / Z^3 and f_ij f^ij = ({f2_rot}) / Z^6")
    sp_ = np.gradient(p["S"] / N ** 2, r)
    with np.errstate(divide="ignore", invalid="ignore"):
        twist = np.where(wall, N ** 2 * SHIFT ** 2 * sp_ ** 2 / (8 * np.pi * p["B"] * (p["rho"] + S)), 0.0)
    kt = int(np.argmax(twist))
    print(f"   c. the twist term over the matter term in the paper's geometry at the paper's point, to leading order in the "
          f"shift, N^2 v^2 s'^2 sin^2(theta) / (8 pi B (rho + p_r + 2 p_t)) with s = S / N^2: largest abeam, "
          f"{twist[kt]:.4f} at r = {r[kt]:.2f} m; "
          f"zero on the axis; {float(np.interp(11.0, r, twist)):.1e} at 11.0 m, {float(np.interp(12.3, r, twist)):.1e} at 12.3 m; "
          f"it grows with the square of the shift")
    print(f"   d. a density that vanishes on the face and is positive below it (step 4): w = 6 b^2 d^3 - d^5, with b the "
          f"distance from the axis and d the depth below a flat face, has Laplacian {lap_w}, value {w_face} and slope "
          f"{dw_face} on the face, and is {w_axis} on the axis: the potential falls below its value on the face there")
    rho_s = 1.0 / (4 * np.pi / 3 * 7.0)
    e = 1e-4
    d2 = (shell_potential(np.array([1 + 2 * e]))[0] - 2 * shell_potential(np.array([1 + e]))[0] + shell_potential(np.array([1.0]))[0]) / e ** 2
    print("   e. the maximum principle on explicit bodies in Newtonian gravity, G = 1: a spherical cabin of radius 1 in a uniform "
          "shell (1 to 2, mass 1), two caps (uniform balls on the axis, outside the cabin) and a thin ring in the equatorial plane")
    print(f"   the shell alone: potential constant on the face, slope into the wall zero, second derivative just inside the "
          f"wall {d2:.4f} = 4 pi rho = {4 * np.pi * rho_s:.4f}")
    print("   caps: mass, centre, radius | ring: mass, radius | potential at the pole minus its largest value on the face | "
          "slope of the potential at the pole, into the wall | potential at the pole minus its largest value on the sphere r = 2")
    for mc, bc, ac, mr, ar in ((1.0, 1.5, 0.5, 0.0, 1.5), (0.3, 1.5, 0.5, 0.0, 1.5), (0.0, 1.5, 0.5, 1.0, 1.5),
                               (0.0, 1.5, 0.5, 0.3, 2.5), (1.0, 1.5, 0.5, 3.0, 1.5), (1.0, 2.0, 1.0, 1.0, 1.5)):
        gap, slope, gap_out = pole_and_face(mc, bc, ac, mr, ar)
        print(f"   {mc:.1f}, {bc:.1f}, {ac:.1f} | {mr:.1f}, {ar:.1f} | {gap:+.5f} | {slope:+.5f} | {gap_out:+.5f}")
    rng = np.random.default_rng(1)
    n_tot = 3000
    n_high = n_high_flat = n_fall = n_fall_high = n_other = n_above_outer = 0
    worst_slope, worst_gap, worst_out = np.inf, -np.inf, -np.inf
    for _ in range(n_tot):
        mc, mr = 10 ** rng.uniform(-3, 0.5), 10 ** rng.uniform(-1.5, 0.5)
        bc = rng.uniform(1.1, 2.5)
        ac = rng.uniform(0.02, bc - 1.0)
        ar = rng.uniform(1.2, 3.0)
        gap, slope, gap_out = pole_and_face(mc, bc, ac, mr, ar)
        high = gap >= -1e-12                    # the pole is the highest point of the face
        if high:
            n_high += 1
            n_high_flat += slope <= 0
            worst_slope = min(worst_slope, slope)
        if slope < 0:                           # the potential falls from the pole into the wall
            n_fall += 1
            n_fall_high += high
            worst_gap = max(worst_gap, gap)
        n_other += (not high) and slope >= 0
        n_above_outer += gap_out >= 0
        worst_out = max(worst_out, gap_out)
    print(f"   {n_tot} random mixtures, each with caps and ring (cap mass 0.001 to 3.2 and ring mass 0.03 to 3.2, uniform in "
          f"the logarithm; cap centre 1.1 to 2.5, any radius that keeps the caps outside the cabin; ring radius 1.2 to 3)")
    print(f"   Hopf's lemma at the pole (step 3): the pole is the highest point of the face in {n_high}; in {n_high_flat} of "
          f"those the potential fails to rise into the wall there (smallest slope {worst_slope:+.5f}). The potential falls from "
          f"the pole into the wall in {n_fall}; in {n_fall_high} of those the pole is the highest point of the face (it is below "
          f"the highest point by at least {-worst_gap:.5f}). In the other {n_other} the pole is not the highest point and the "
          f"potential rises")
    print(f"   the whole body (step 5): the potential at the pole of the cabin reaches its largest value on the sphere r = 2, "
          f"the shell's outer surface, in {n_above_outer} of the {n_tot} (it stays below by at least {-worst_out:.5f}); caps "
          f"and ring may reach beyond that sphere")

if __name__ == "__main__":
    main()
