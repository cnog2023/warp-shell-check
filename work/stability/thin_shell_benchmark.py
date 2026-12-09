"""
thin_shell_benchmark.py -- the thin-shell limit of the Fuchs shell, as a benchmark and a stability bound.

Idrissov (arXiv:2610.17629, 13 Oct 2026) solves exactly the thin shell that joins a flat interior to a
Schwarzschild exterior, "the simplest model of a subluminal warp drive". With s = sqrt(1 - 2M/a0), which
is also the rate of interior clocks relative to infinity (his section II), the Darmois-Israel junction
conditions give for a static perfect-fluid wall (his eq. 7, units G = c = M = 1)

    sigma0 = (1 - s)^2 (1 + s) / (8 pi),   p0 = (1 - s)^3 (1 + s) / (32 pi s),   p0/sigma0 = (1 - s)/(4 s),

and radial stability requires a wall stiffness (squared sound speed) above (his eq. 19)

    beta_crit^2(s) = (1 + s + s^2 - 3 s^3) / (4 s^2 (1 + 3 s)),

which reaches 1 at a_crit = 2.3703931 M (his eq. 25).

This script
  1. re-derives beta_crit^2 and a_crit numerically from the effective potential (his eq. 15) and the
     conservation law (his eqs. 9-10), without using eq. 19: an independent check of the paper;
  2. maps our thick shell (the validated 1D replica at the authors' configuration,
     work/shell/replicate_profiles.py) onto an equivalent thin shell through its measured cavity clock
     rate, and compares the thin-shell surface pressure over surface density with our integrated
     tangential pressure over integrated energy density;
  3. evaluates the radial-stability stiffness bound at that equivalent radius, at the shell's two faces
     and across the compactness scan, next to the strength law of work/shell/RESULTS.md section 6.

Usage: python thin_shell_benchmark.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "work" / "shell"))
import hoop_stress as hs  # noqa: E402
import replicate_profiles as rp  # noqa: E402

G, c = rp.G, rp.c
RHO_NUC = 2.3e17      # kg/m^3, nuclear saturation density (0.16 nucleons per fm^3), a textbook value


# ---------------------------------------------------------------- the paper's closed forms (M = 1)
def s_of_a(a):
    return np.sqrt(1.0 - 2.0 / a)


def sigma0(s):
    return (1 - s) ** 2 * (1 + s) / (8 * np.pi)


def p0(s):
    return (1 - s) ** 3 * (1 + s) / (32 * np.pi * s)


def beta_crit2_paper(s):
    return (1 + s + s ** 2 - 3 * s ** 3) / (4 * s ** 2 * (1 + 3 * s))


# ---------------------------------------------------------------- independent check from the potential
def beta_crit2_from_potential(a0):
    """Solve V''(a0) = 0 for beta^2, with V = 1 - [m_s/(2a) + M/m_s]^2 (eq. 15), m_s' = -8 pi a p (eq. 9)
    and m_s'' = -8 pi p + 16 pi beta^2 (sigma + p) (eq. 10). Units M = 1. V'' is linear in beta^2."""
    s = s_of_a(a0)
    sg, pp = sigma0(s), p0(s)
    ms = 4 * np.pi * a0 ** 2 * sg
    ms1 = -8 * np.pi * a0 * pp

    def Vpp(beta2):
        ms2 = -8 * np.pi * pp + 16 * np.pi * beta2 * (sg + pp)
        F = ms / (2 * a0) + 1.0 / ms
        F1 = ms1 / (2 * a0) - ms / (2 * a0 ** 2) - ms1 / ms ** 2
        F2 = ms2 / (2 * a0) - ms1 / a0 ** 2 + ms / a0 ** 3 - ms2 / ms ** 2 + 2 * ms1 ** 2 / ms ** 3
        return -2 * F1 ** 2 - 2 * F * F2, F, F1

    v0, F, F1 = Vpp(0.0)
    v1, _, _ = Vpp(1.0)
    # sanity: V(a0) = 0 means F = 1 (f_- = 1), V'(a0) = 0 means F' = 0
    return -v0 / (v1 - v0), abs(F - 1.0), abs(F1)


def causal_threshold():
    lo, hi = 2.05, 3.0          # beta_crit^2 falls with a; find where it crosses 1
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if beta_crit2_from_potential(mid)[0] > 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------- our thick shell
def thick_shell(factor=1.0 / 3.0, smoothFactor=4000):
    d = rp.build(smoothFactor=smoothFactor, factor=factor)
    prof = {k: d[k] for k in ("r_m", "rhosmooth_kg_m3", "Psmooth_Pa", "A_g00")}
    r, rho, Pr, Pt, _ = hs.identity_tangential(prof)          # rho, Pr, Pt in J/m^3 on r
    B = np.interp(r, d["r_m"], np.nan_to_num(d["B_grr"], nan=1.0))
    M_tot = d["M_kg"][-1]                                      # the exterior Schwarzschild mass
    s_cav = float(np.sqrt(-d["A_g00"][np.argmin(np.abs(d["r_m"] - 5.0))]))
    w = (r > 1.0) & (r < 29.0)
    dl = np.sqrt(B[w])                                         # proper radial length element per dr
    tz = np.trapezoid
    out = dict(M_tot=M_tot, m_geo=G * M_tot / c ** 2, s_cav=s_cav, rho0=rho[w].max(),
               Sigma=tz(rho[w] * dl, r[w]), Pi_t=tz(Pt[w] * dl, r[w]), Pi_r=tz(Pr[w] * dl, r[w]),
               Sigma_flat=tz(rho[w], r[w]), Pi_t_flat=tz(Pt[w], r[w]),
               Sigma_area=tz(rho[w] * dl * r[w] ** 2, r[w]), Pi_t_area=tz(Pt[w] * dl * r[w] ** 2, r[w]),
               proper_mass=tz(4 * np.pi * r[w] ** 2 * rho[w] * dl, r[w]) / c ** 2,
               Pt_peak=Pt[w].max(), compactness=2 * G * d["m"] / (20.0 * c ** 2))
    return out


def figure(t, s, a_eq_M, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    a = np.linspace(2.02, 12.0, 800)
    sa = s_of_a(a)
    r1, r2 = 10.0 / t["m_geo"], 20.0 / t["m_geo"]
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.8))
    ax[0].plot(a, (1 - sa) / (4 * sa), color="C0", lw=2, label="thin shell, junction conditions: $p_0/\\sigma_0 = (1-s)/4s$")
    ax[0].plot([a_eq_M], [t["Pi_t"] / t["Sigma"]], "o", color="C3", ms=9, label=f"our thick shell: integrated hoop stress / integrated energy density = {t['Pi_t'] / t['Sigma']:.4f}")
    ax[0].axvspan(r1, r2, color="0.9", label="our wall, R1 to R2")
    ax[0].axvline(25 / 12, color="k", ls=":", lw=1); ax[0].text(25 / 12 + 0.07, 0.30, "dominant condition\nfails inside 25M/12", fontsize=8, va="top")
    ax[0].set_ylim(0, 0.5); ax[0].set_xlim(2, 12)
    ax[0].set_xlabel("shell radius a / M   (M = GM/c$^2$)"); ax[0].set_ylabel("tangential pressure / energy density, integrated over the wall")
    ax[0].set_title("The hoop stress: thin-shell formula against our measurement"); ax[0].legend(fontsize=8, loc="upper right"); ax[0].grid(alpha=0.3)
    ax[1].semilogy(a, beta_crit2_paper(sa), color="C0", lw=2, label="radial stability needs a wall stiffer than this (Idrissov 2026, eq. 19)")
    ax[1].axhline(1.0, color="k", lw=1); ax[1].text(8.2, 1.15, "speed of light: no causal wall above this line", fontsize=8)
    ax[1].axvline(2.3703931, color="k", ls=":", lw=1); ax[1].text(2.42, 0.012, "no stable shell\ninside 2.37 M", fontsize=8)
    ax[1].axvspan(r1, r2, color="0.9")
    for lab, am, col in (("inner face", r1, "C1"), ("equivalent radius", a_eq_M, "C3"), ("outer face", r2, "C2")):
        b = beta_crit2_paper(s_of_a(am))
        ax[1].plot([am], [b], "o", color=col, ms=9, label=f"our shell, {lab}: sound speed above {np.sqrt(b):.2f} c")
    ax[1].set_ylim(0.01, 5); ax[1].set_xlim(2, 12)
    ax[1].set_xlabel("shell radius a / M"); ax[1].set_ylabel("minimum squared sound speed of the wall, in units of c$^2$")
    ax[1].set_title("Radial stability of the thin-shell analogue"); ax[1].legend(fontsize=8, loc="upper right"); ax[1].grid(alpha=0.3, which="both")
    fig.tight_layout(); fig.savefig(png, dpi=130)
    print(f"   figure written: {png}")


def main():
    print("1. Independent check of the paper's radial-stability formulas (from the effective potential)")
    print(f"   {'a0/M':>6s} {'s':>8s} {'beta_crit^2 (potential)':>24s} {'eq. (19)':>10s} {'difference':>11s} {'|F-1|':>9s} {'|F_prime|':>9s}")
    worst = 0.0
    for a0 in (2.2, 2.3703931, 2.5, 3.0, 5.0, 10.0, 25.0, 100.0):
        b, e0, e1 = beta_crit2_from_potential(a0)
        ref = beta_crit2_paper(s_of_a(a0))
        worst = max(worst, abs(b - ref))
        print(f"   {a0:6.3f} {s_of_a(a0):8.5f} {b:24.7f} {ref:10.7f} {b - ref:+11.1e} {e0:9.1e} {e1:9.1e}")
    ac = causal_threshold()
    print(f"   causal threshold from the potential: a_crit = {ac:.7f} M (paper: 2.3703931 M); s* = {s_of_a(ac):.7f} (paper: 0.3952950)")
    print(f"   paper's quoted values beta_crit^2 = 0.366, 0.123, 0.0465, 0.0162 at 3M, 5M, 10M, 25M: ours "
          + ", ".join(f"{beta_crit2_from_potential(a)[0]:.4f}" for a in (3, 5, 10, 25)) + f"; worst difference to eq. (19): {worst:.1e}")
    print("   weak field: beta_crit^2 -> (3/16) x (2M/a0); at a0 = 1000 M: "
          f"{beta_crit2_from_potential(1000.0)[0]:.3e} against {3 / 16 * 2 / 1000:.3e}")

    print("\n2. Our thick shell as an equivalent thin shell (live-script smoothing, compactness 1/3)")
    t = thick_shell()
    s = t["s_cav"]
    a_eq_M = 2.0 / (1.0 - s ** 2)
    a_eq = a_eq_M * t["m_geo"]
    print(f"   exterior mass {t['M_tot']:.4e} kg (GM/c^2 = {t['m_geo']:.4f} m); cavity clock rate s = {s:.4f}")
    print(f"   equivalent thin-shell radius, from s = sqrt(1 - 2M/a): a_eq = {a_eq_M:.3f} M = {a_eq:.2f} m (the wall spans 10 to 20 m; R1 = {10 / t['m_geo']:.2f} M, R2 = {20 / t['m_geo']:.2f} M)")
    thin_ratio = (1 - s) / (4 * s)
    sig_SI = c ** 2 * (1 - s) / (4 * np.pi * G * a_eq)                 # kg/m^2
    print(f"   thin shell: surface density {sig_SI:.3e} kg/m^2; surface pressure / surface energy density p0/sigma0 = (1 - s)/(4s) = {thin_ratio:.4f}")
    print(f"   thick shell: integral of rho over proper thickness = {t['Sigma'] / c ** 2:.3e} kg/m^2 ({t['Sigma'] / c ** 2 / sig_SI:.3f} of the thin-shell value)")
    print(f"   thick shell: integrated tangential pressure / integrated energy density = {t['Pi_t'] / t['Sigma']:.4f} (proper length), "
          f"{t['Pi_t_flat'] / t['Sigma_flat']:.4f} (coordinate r), {t['Pi_t_area'] / t['Sigma_area']:.4f} (area-weighted)")
    print(f"   thick shell: integrated radial pressure / integrated energy density = {t['Pi_r'] / t['Sigma']:.4f}; peak P_t / rho0 = {t['Pt_peak'] / t['rho0']:.4f}")
    print(f"   proper mass (energy density over proper volume) of the thick shell {t['proper_mass']:.4e} kg = {t['proper_mass'] / t['M_tot']:.4f} of its gravitational mass; "
          f"thin shell m_s/M = a(1 - s)/M = {a_eq_M * (1 - s):.4f}")
    print(f"   density: peak {t['rho0'] / c ** 2:.3e} kg/m^3 = {t['rho0'] / c ** 2 / RHO_NUC:.2e} times nuclear saturation density ({RHO_NUC:.1e} kg/m^3)")

    print("\n3. The radial-stability stiffness bound for our shell (thin-shell analogue)")
    for label, a_m in (("equivalent radius", a_eq), ("outer face R2 = 20 m", 20.0), ("inner face R1 = 10 m", 10.0)):
        aM = a_m / t["m_geo"]
        b = beta_crit2_paper(s_of_a(aM))
        print(f"   {label:22s}: a = {aM:5.2f} M, beta_crit^2 = {b:.4f}, sound speed above {np.sqrt(b):.3f} c; a / a_crit = {aM / 2.3703931:.2f}")
    if "--png" in sys.argv:
        figure(t, s, a_eq_M, sys.argv[sys.argv.index("--png") + 1])
    print("   across the compactness scan (same geometry, mass scaled; equivalent radius from each shell's own cavity clock rate):")
    print(f"   {'compactness':>11s} {'s (cavity)':>10s} {'a_eq/M':>8s} {'a_eq [m]':>8s} {'beta_crit^2':>11s} {'c_s min / c':>11s} {'beta_crit^2 / C':>15s} {'0.76 C (strength law)':>21s}")
    for f in (1 / 3, 1 / 10, 1 / 30, 1 / 100, 1e-3, 1e-4):
        q = thick_shell(factor=f)
        sq = q["s_cav"]; aM = 2.0 / (1.0 - sq ** 2); b = beta_crit2_paper(sq)
        print(f"   {q['compactness']:11.4g} {sq:10.6f} {aM:8.1f} {aM * q['m_geo']:8.2f} {b:11.3e} {np.sqrt(b):11.3e} {b / q['compactness']:15.3f} {0.76 * q['compactness']:21.3e}")


if __name__ == "__main__":
    main()
