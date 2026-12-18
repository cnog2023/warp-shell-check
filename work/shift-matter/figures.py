"""
figures.py -- the pictures of this folder, from its result files and formulas.

    circulation.png    the flow of energy that the paper's shift requires (exact formula of circulation.py)
    strength_law.png   tension in the matter's rest frame against shift, and what a material allows
    best_profile.png   the paper's shift profile and the optimised ones, and the ceilings they reach
    light_time.png     one-way light travel time across the shell, with and without the shift
    swarm_orbits.png   the flow that mixtures of free-fall orbits deliver, against what the shift requires
    fluid_bernoulli.png  clock rates along the axis of the paper's shell against what Bernoulli's theorem allows a fluid

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\figures.py [name ...]
A figure whose input file is missing is skipped with a message. Colours: one blue ramp for ordered series,
three validated hues for unordered ones; text in ink, never in a series colour.
"""
import csv
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

INK, INK2, GRID, AXIS, SURFACE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ffffff"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
RAMP = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]            # ordered series, light to dark
WASH = LinearSegmentedColormap.from_list("wash", [SURFACE, "#cce3fd", "#9dc8f7"])

plt.rcParams.update({
    "font.family": ["Segoe UI", "DejaVu Sans"], "axes.titleweight": "semibold", "font.size": 10.5, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.linewidth": 0.8,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "legend.frameon": False, "legend.fontsize": 9.5,
})


def titled(fig, title, subtitle, top=0.86):
    fig.text(0.035, 0.955, title, fontsize=14, fontweight="semibold", color=INK, va="top")
    fig.text(0.035, 0.955 - 0.062, subtitle, fontsize=10.5, color=INK2, va="top")
    fig.subplots_adjust(top=top)


def sci(x):
    """1.1e-06 -> '1 x 10^-6' with a real multiplication sign and superscripts."""
    m, e = f"{x:.0e}".split("e")
    return f"{m} \u00d7 10" + str(int(e)).translate(str.maketrans("-0123456789", "\u207b\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079"))


def read_csv(name):
    path = HERE / name
    if not path.exists():
        return None
    return list(csv.DictReader(open(path, encoding="utf-8")))


# ------------------------------------------------------------------ 1. the smoke ring
def fig_circulation():
    from circulation import abeam_speed, flux, profile
    p = profile(1 / 3)
    qr, qt, _ = flux(p)
    # The flow is divergence-free and symmetric about the axis, so it has a stream function: the energy that flows
    # through the cap of the sphere of radius r out to the polar angle theta. Its contours are the flow lines, and the
    # same amount of energy flows between any two neighbouring ones. The polar component must then obey
    # d/dr (N^2 r^2 q_r) = -2 N^2 sqrt(B) r q_theta; printed as a check that the two components belong together.
    stream = p["N"] ** 2 * p["r"] ** 2 * qr
    lhs, rhs = np.gradient(stream, p["r"]), -2 * p["N"] ** 2 * np.sqrt(p["B"]) * p["r"] * qt
    print("stream function: d/dr (N^2 r^2 q_r) against -2 N^2 sqrt(B) r q_theta, largest difference over largest value "
          f"{np.abs(lhs - rhs).max() / np.abs(rhs).max():.1e}")
    x = np.linspace(-27, 27, 721)
    X, Y = np.meshgrid(x, x)
    r = np.hypot(X, Y) + 1e-9
    psi = np.interp(r, p["r"], stream) * (Y / r) ** 2 / stream.max()
    rho = np.interp(r, p["r"], p["rho"]) / p["rho0"]
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 5.6), gridspec_kw={"width_ratios": [1.12, 1]})
    a = ax[0]
    a.grid(False)
    im = a.pcolormesh(x, x, rho, cmap=WASH, vmin=0, vmax=1, shading="auto", rasterized=True)
    levels = [0.1, 0.3, 0.5, 0.7, 0.9]
    a.contour(x, x, psi, levels=levels, colors=INK, linewidths=1.1)
    top = int(np.argmax(stream))
    for lev in levels:                                         # arrowheads where each line crosses the line abeam
        inner = np.interp(lev, stream[:top + 1] / stream.max(), p["r"][:top + 1])
        outer = np.interp(lev, stream[top:][::-1] / stream.max(), p["r"][top:][::-1])
        for rad, way in ((inner, 1), (outer, -1)):
            for side in (1, -1):
                a.annotate("", xy=(0.9 * way, side * rad), xytext=(-0.9 * way, side * rad),
                           arrowprops=dict(arrowstyle="-|>", color=INK, lw=0, mutation_scale=11, shrinkA=0, shrinkB=0))
    a.set_aspect("equal")
    a.set_xlim(-27, 27); a.set_ylim(-27, 27)
    a.set_xlabel("along the shift, m"); a.set_ylabel("across, m")
    a.text(0, 0, "cavity", ha="center", va="center", color=INK2, fontsize=10)
    a.annotate("", xy=(9, 24.6), xytext=(-9, 24.6), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
    a.text(0, 25.3, "direction of the shift", ha="center", va="bottom", color=INK2, fontsize=9.5)
    cb = fig.colorbar(im, ax=a, fraction=0.035, pad=0.02, ticks=[0, 0.5, 1])
    cb.outline.set_visible(False)
    cb.set_label("energy density, share of its peak", color=INK2)

    b = ax[1]
    rr, u = abeam_speed(1, 5)                                  # read from the authors' solver output, case f1_b5
    b.axvspan(10, 20, color="#f4f4f4", lw=0)
    b.text(10.25, 0.475, "nominal wall, 10 to 20 m", ha="left", va="top", color=INK2, fontsize=9.5)
    b.axhline(0, color=AXIS, lw=0.8)
    b.plot(rr, u, color=BLUE, lw=2, solid_capstyle="round")
    i, j = int(np.nanargmax(u)), int(np.nanargmin(u))
    for k_, text, off in ((i, f"forward at {u[i]:.2f} of light speed\n({rr[i]:.1f} m from the centre)", (14, 2)),
                          (j, f"back at {-u[j]:.2f}\n({rr[j]:.1f} m)", (12, -4))):
        b.plot([rr[k_]], [u[k_]], "o", ms=7.5, color=BLUE, mec=SURFACE, mew=1.5)
        b.annotate(text, xy=(rr[k_], u[k_]), xytext=off, textcoords="offset points", color=INK, fontsize=9.5, va="center")
    b.set_xlim(5, 26); b.set_ylim(-0.36, 0.5)
    b.set_xlabel("distance from the centre, at right angles to the shift, m")
    b.set_ylabel("speed of the matter relative to the shell,\nshare of light speed")
    titled(fig, "What a shift of 0.02 asks of the shell's matter: to circulate like a smoke ring",
           "Left: paths of the energy flow in a plane through the axis (the same amount flows between any two neighbouring lines), "
           "from an exact formula\nthat matches the authors' solver to 1 part in 100,000. Right: how fast the matter then moves, "
           "read from the authors' solver output.", top=0.82)
    fig.subplots_adjust(left=0.07, right=0.97, bottom=0.11, wspace=0.42)
    fig.savefig(HERE / "circulation.png", dpi=150)
    print("written: circulation.png")


# ------------------------------------------------------------------ 2. strength
def fig_strength():
    from strength_law import F, MATERIALS, STATIC_LAW, WEAK_CEILING, C_LIGHT
    rows = read_csv("strength_law.csv")
    if rows is None:
        return print("skipped strength_law.png: run strength_law.py first")
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 5.2))
    a = ax[0]
    comps = sorted({float(r["compactness"]) for r in rows}, reverse=True)
    names = {1 / 3: "1/3 (the paper)", 0.1: "1/10", 1 / 30: "1/30", 0.01: "1/100"}
    xs = np.linspace(0, 0.0985, 300)
    a.plot(xs, F(xs / WEAK_CEILING), color=INK2, lw=1.2)
    a.annotate("formula for matter\nwith no pressure", xy=(0.083, float(F(0.083 / WEAK_CEILING))), xytext=(0.052, 0.44),
               color=INK2, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    for C, col in zip(comps, RAMP[::-1]):
        sel = [r for r in rows if abs(float(r["compactness"]) - C) < 1e-6]
        label = next(n for c0, n in names.items() if abs(c0 - C) < 1e-3)
        a.plot([float(r["shift_over_C"]) for r in sel], [float(r["tension_over_rest_energy_measured"]) for r in sel],
               "-o", color=col, lw=2, ms=6.5, mec=SURFACE, mew=1.3, label=f"compactness {label}")
    a.set_xlim(0, 0.1); a.set_ylim(0, 0.75)
    a.set_xticks([0.02, 0.04, 0.06, 0.08, 0.10])
    a.set_xlabel("shift, in units of the compactness")
    a.set_ylabel("tension the matter must hold,\nshare of its own energy density")
    a.legend(loc="upper left", title="measured in the solver's output", title_fontsize=9.5, alignment="left")

    b = ax[1]
    k = 2 * WEAK_CEILING / STATIC_LAW
    s = np.logspace(-13, -8.6, 100)
    b.loglog(s, k * s ** 1.5 * C_LIGHT, color=BLUE, lw=2)
    b.loglog(s, 0.13 * s * C_LIGHT, color=INK2, lw=1.5, ls=(0, (6, 4)))
    b.text(2.5e-13, 0.13 * 2.5e-13 * C_LIGHT * 2.2, "our earlier statement (static stress only)", color=INK2, fontsize=9.5, rotation=20,
           rotation_mode="anchor")
    for name, sv in MATERIALS:
        vv = k * sv ** 1.5 * C_LIGHT
        b.plot([sv], [vv], "o", ms=7.5, color=BLUE, mec=SURFACE, mew=1.5)
        up = name == "graphene"                                  # graphene and diamond sit close: one label above, one below
        b.annotate(f"{name}\n{sci(vv)} m/s", xy=(sv, vv), xytext=(-7, 6) if up else (7, -4), textcoords="offset points",
                   va="bottom" if up else "top", ha="right" if up else "left", fontsize=9.5, color=INK)
    b.set_xlim(1e-13, 3e-9); b.set_ylim(1e-12, 1e2)
    b.set_xlabel("strength of the material, share of its energy density")
    b.set_ylabel("largest shift the shell can carry, m/s")
    b.grid(True, which="major")
    titled(fig, "The matter has to hold itself together while it circulates",
           "Left: the stress along the flow turns into a tension that grows with the square of the shift. "
           "Right: what that leaves for real materials,\nonce the shell must also hold its own weight "
           f"(shift at most {k:.2f} \u00d7 strength to the power 1.5).", top=0.81)
    fig.subplots_adjust(left=0.09, right=0.975, bottom=0.12, wspace=0.3)
    fig.savefig(HERE / "strength_law.png", dpi=150)
    print("written: strength_law.png")


# ------------------------------------------------------------------ 3. best profile
def fig_best_profile():
    rows = read_csv("ceiling_3d.csv")
    if rows is None or not (HERE / "best_profile_strict.csv").exists():
        return print("skipped best_profile.png: run best_profile.py and local_solver.py ceiling first")
    from best_profile import load_best, shift_function, two_piece
    from circulation import profile
    p = profile(1 / 3)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 5.0), gridspec_kw={"width_ratios": [1, 1.05]})
    a = ax[0]
    r = np.linspace(5, 25, 2000)
    a.axvspan(10, 20, color="#f4f4f4", lw=0)
    a.plot(r, np.interp(r, p["r"], p["S"]), color=BLUE, lw=2, label="the paper's")
    for tag, col, lab in (("strict", ORANGE, "best between 10 and 20 m"), ("wide", AQUA, "best between 8.5 and 21.5 m")):
        (lo, hi), comp, pred, coef = load_best(tag)
        a.plot(r, shift_function(lo, hi, coef[:, 0])(r), color=col, lw=2, label=lab)
    a.text(10.3, 0.03, "nominal wall,\n10 to 20 m", ha="left", va="bottom", color=INK2, fontsize=9.5)
    a.set_xlim(5, 25); a.set_ylim(-0.03, 1.08)
    a.set_xlabel("distance from the centre, m"); a.set_ylabel("shift profile (1 = full shift)")
    a.legend(loc="upper right", bbox_to_anchor=(1.0, 0.97), title="shift profile", title_fontsize=9.5, alignment="left")

    b = ax[1]
    first = {r_["interval"]: r_ for r_ in rows if abs(float(r_["compactness"]) - 1 / 3) < 1e-3}
    bars = [("the paper's shift, as published", 0.06, RAMP[1]),
            ("the paper's profile at its limit", float(first["strict"]["paper_S_ceiling_over_C"]), RAMP[1]),
            ("best profile, 10 to 20 m", float(first["strict"]["optimised_S_ceiling_over_C"]), RAMP[1]),
            ("best profile, 8.5 to 21.5 m", float(first["wide"]["optimised_S_ceiling_over_C"]), RAMP[1]),
            ("density profile free as well\n(upper bound, weak gravity)", 2.0 / two_piece(2.0)[0], RAMP[1])]
    yy = np.arange(len(bars))[::-1]
    for (name, val, col), y0 in zip(bars, yy):
        b.barh(y0, val, height=0.42, color=col, lw=0)
        b.text(val + 0.006, y0, f"{val:.3f}".rstrip("0") if val != 0.06 else "0.06", va="center", color=INK, fontsize=10)
    b.set_yticks(yy); b.set_yticklabels([n for n, _, _ in bars], color=INK)
    b.set_xlim(0, 0.42); b.set_ylim(-0.6, len(bars) - 0.4)
    b.grid(axis="y", visible=False)
    b.set_xlabel("largest shift before an energy condition fails,\nin units of the compactness")
    titled(fig, "How much a better design buys: a factor of two to six, not orders of magnitude",
           "Left: shift profiles for the paper's shell. Right: the shift each can carry before an energy condition fails "
           "(compactness 1/3;\nmiddle three checked on the full 3D stress-energy with a second toolkit).", top=0.81)
    fig.subplots_adjust(left=0.07, right=0.975, bottom=0.15, wspace=0.62)
    fig.savefig(HERE / "best_profile.png", dpi=150)
    print("written: best_profile.png")


# ------------------------------------------------------------------ 4. light time
def fig_light_time():
    from circulation import c, profile
    from light_time import axis_times
    p = profile(1 / 3)
    L = 20.0
    ns = 1e9 / c
    t0 = axis_times(p, 0.0, L)[0] * ns
    f, bk = (t * ns for t in axis_times(p, 0.02, L))
    bars = [("empty space", 2 * L * ns, AXIS), ("through the shell, no shift", t0, RAMP[1]),
            ("with the shift, along it", f, RAMP[1]), ("with the shift, against it", bk, RAMP[1])]
    fig, a = plt.subplots(figsize=(9.6, 3.9))
    yy = np.arange(len(bars))[::-1]
    for (name, val, col), y0 in zip(bars, yy):
        a.barh(y0, val, height=0.42, color=col, lw=0)
        a.text(val + 2, y0, f"{val:.1f} ns", va="center", color=INK, fontsize=10.5)
    a.axvline(2 * L * ns, color=INK2, lw=1.5, ls=(0, (6, 4)))
    a.set_yticks(yy); a.set_yticklabels([n for n, _, _ in bars], color=INK)
    a.set_xlim(0, 215); a.set_ylim(-0.6, len(bars) - 0.4)
    a.grid(axis="y", visible=False)
    a.set_xlabel("time for light to cross 40 m through the centre, nanoseconds on a far-away clock")
    titled(fig, "Light through the shell arrives later than through empty space, with the shift or without",
           f"The shift moves the crossing time by {(bk - f) / 2:.1f} ns either way; the shell's mass delays it by {t0 - 2 * L * ns:.1f} ns.", top=0.80)
    fig.subplots_adjust(left=0.24, right=0.97, bottom=0.17)
    fig.savefig(HERE / "light_time.png", dpi=150)
    print("written: light_time.png")


# ------------------------------------------------------------------ 5. free orbits
def fig_swarm():
    summary, bins = read_csv("swarm_orbits_summary.csv"), read_csv("swarm_orbits_bins.csv")
    if summary is None or bins is None or "supplied_in_sample" not in summary[0]:
        return print("skipped swarm_orbits.png: run swarm_orbits.py first")
    near = lambda r_, C, voc: abs(float(r_["compactness"]) - C) < 1e-3 and abs(float(r_["shift_over_C"]) - voc) < 1e-6
    steps = next(int(r_["steps"]) for r_ in summary if r_["orbits"].startswith("random first"))   # the main case has the sub-samples
    main = [r_ for r_ in summary if near(r_, 1 / 3, 0.06) and int(r_["steps"]) == steps and r_["sample_seed"] == "1" and r_["case"] == "shift on"]
    sized = sorted(((int(r_["orbits_kept"]), r_) for r_ in main if r_["orbits"] != "all"), key=lambda t: t[0])
    big = sized[-1][1]
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 5.0), gridspec_kw={"width_ratios": [1.15, 1]})

    a = ax[0]                                                      # where the flow is needed, and where the best mixture delivers it
    rows = [r_ for r_ in bins if near(r_, 1 / 3, 0.06) and int(r_["steps"]) == steps and r_["sample_seed"] == "1"
            and r_["case"] == "shift on" and r_["orbits"] == big["orbits"]]
    mid = np.array([0.5 * (float(r_["r_from_m"]) + float(r_["r_to_m"])) for r_ in rows])
    need = 100 * np.array([float(r_["required_flow_share"]) for r_ in rows])
    got = 100 * np.array([float(r_["supplied_fit_flow_share_out_of_sample"]) for r_ in rows])
    wid = 0.36 * (mid[1] - mid[0])
    a.bar(mid - 0.55 * wid, need, width=wid, color=AXIS, lw=0, label="needed by the shift")
    a.bar(mid + 0.55 * wid, got, width=wid, color=BLUE, lw=0, label="delivered by the best mixture of orbits")
    a.axhline(0, color=AXIS, lw=0.8)
    worst = int(np.argmin(got))
    if got[worst] < -1:                                            # flow against the required direction, where none is needed
        a.annotate("against the\nrequired direction", xy=(mid[worst], got[worst]), xytext=(-9, 2),
                   textcoords="offset points", color=INK2, fontsize=9.5, va="bottom", ha="right")
    a.set_xlim(4, 26); a.set_ylim(top=1.25 * need.max())
    a.set_xlabel("distance from the centre, m")
    a.set_ylabel("flow of energy around the ring,\n% of the total the shift needs")
    a.grid(axis="x", visible=False)
    a.legend(loc="upper left")

    b = ax[1]                                                      # does the answer still grow with the number of orbits offered?
    n = np.array([k for k, _ in sized])
    hi = 100 * np.array([float(r_["supplied_in_sample"]) for _, r_ in sized])
    lo = 100 * np.array([float(r_["supplied_out_of_sample"]) for _, r_ in sized])
    b.axhline(100, color=INK2, lw=1.5, ls=(0, (6, 4)))
    b.text(n[0], 96.5, "needed: 100 %", color=INK2, fontsize=9.5, va="top")
    b.fill_between(n, lo, hi, color="#e4f0fd", lw=0)
    b.plot(n, hi, "-o", color=BLUE, lw=2, ms=6.5, mec=SURFACE, mew=1.3, label="weights chosen and scored on the same run (too high)")
    b.plot(n, lo, "-o", color=ORANGE, lw=2, ms=6.5, mec=SURFACE, mew=1.3, label="chosen on one half of each orbit's run,\nscored on the other (too low)")
    b.annotate(f"{hi[-1]:.0f} %", xy=(n[-1], hi[-1]), xytext=(7, 5), textcoords="offset points", color=INK, fontsize=10, va="center")
    b.annotate(f"{lo[-1]:.0f} %", xy=(n[-1], lo[-1]), xytext=(7, -5), textcoords="offset points", color=INK, fontsize=10, va="center")
    b.set_xscale("log")
    b.set_xticks(n); b.set_xticklabels([f"{k:,}".replace(",", " ") for k in n]); b.minorticks_off()
    b.set_xlim(n[0] * 0.8, n[-1] * 1.45); b.set_ylim(0, 108)
    b.set_xlabel("orbits offered to the mixture")
    b.set_ylabel("flow delivered where it is needed,\n% of what the shift needs")
    b.legend(loc="center left", bbox_to_anchor=(0.0, 0.62))
    count = f"{n[-1]:,}".replace(",", " ")
    titled(fig, "Particles in free fall carry about a tenth of the flow the shift needs",
           f"The paper's shell and shift. Left: the flow by distance from the centre, for the best mixture of {count} "
           "free-fall orbits that never\nputs more energy anywhere than the shell has there. "
           f"Right: with sixteen times more orbits offered, the answer stays between {lo.min():.0f} and {hi.max():.0f} %.", top=0.81)
    fig.subplots_adjust(left=0.085, right=0.965, bottom=0.12, wspace=0.3)
    fig.savefig(HERE / "swarm_orbits.png", dpi=150)
    print("written: swarm_orbits.png")


# ------------------------------------------------------------------ 6. a perfect fluid on the axis
def fig_fluid():
    from circulation import flux, profile
    from fluid_bernoulli import SHIFT, edges, speed_for_flux
    p = profile(1 / 3)
    r, N = p["r"], p["N"]
    r_in, r_out = edges(p)
    z = N / np.interp(r_in, r, N)                              # clock rate relative to the cabin's face
    q = SHIFT * flux(p)[0]
    q = q / q.max()
    allowed = np.sqrt(1 - speed_for_flux(SHIFT * flux(p)[0], p["rho"], p["pr"]) ** 2)   # 1 / Gamma
    on = np.flatnonzero(q > 1e-3)
    a0, a1 = r[on[0]], r[on[-1]]
    k = int(np.argmin(allowed))
    show = r <= 30.0
    fig, (top, low) = plt.subplots(2, 1, figsize=(9.6, 5.6), sharex=True, gridspec_kw={"height_ratios": [3.1, 1.0], "hspace": 0.12})
    span = (r >= a0) & (r <= a1)
    top.fill_between(r[span], allowed[span], z[span], color="#cce3fd", lw=0)
    top.plot(r[show], z[show], color=BLUE, lw=2)
    top.plot(r[span], allowed[span], color=ORANGE, lw=2)
    for x, lab, dy in ((r[k], f"{100 * (z[k] - 1):.1f} % faster where\nthe flow is fastest", 0.028), (a1, f"{100 * (np.interp(a1, r, z) - 1):.1f} % faster where\nthe flow ends", 0.030)):
        y = float(np.interp(x, r, z))
        top.plot([x], [y], "o", ms=8, color=BLUE, mec=SURFACE, mew=2)
        top.text(x - 0.5, y + dy, lab, ha="right", va="center", color=INK, fontsize=10)
    top.text(25.3, 1.158, "rate of a clock at rest,\nagainst one at the cabin's face", ha="right", va="top", color=INK, fontsize=10)
    top.text(a1 + 0.5, 0.9885, f"the most Bernoulli's theorem allows a fluid:\n1.000, and {allowed[k]:.3f} where the flow is fastest", ha="left", va="top", color=INK, fontsize=10)
    for x, lab in ((r_in, "inner edge\nof the matter"), (r_out, "outer edge\nof the matter")):
        top.axvline(x, color=AXIS, lw=1, ls=(0, (2, 3)))
        top.text(x + 0.3, 1.187, lab, ha="left", va="top", color=INK2, fontsize=9)
    top.text(0.6, 1.006, "cabin", ha="left", va="bottom", color=INK2, fontsize=9.5)
    top.set_ylim(0.955, 1.19); top.set_xlim(0, 30)
    top.set_ylabel("clock rate")
    low.fill_between(r[show], 0, q[show], color=RAMP[0], lw=0)
    low.plot(r[show], q[show], color=RAMP[2], lw=2)
    low.set_ylim(0, 1.15); low.set_yticks([0, 1]); low.set_yticklabels(["0", "largest"])
    low.set_ylabel("energy flow")
    low.text(0.6, 0.62, "energy the shift requires to flow\noutward along the axis", ha="left", va="center", color=INK, fontsize=10)
    low.set_xlabel("distance from the centre along the axis of motion, metres")
    titled(fig, "In the paper's shell a fluid would have to climb out of the cabin starting from rest",
           "Clock rates rise through the wall. Bernoulli's theorem lets a fluid that starts at rest and without pressure go only where they are lower.", top=0.83)
    fig.subplots_adjust(left=0.085, right=0.975, bottom=0.11)
    fig.savefig(HERE / "fluid_bernoulli.png", dpi=150)
    print("written: fluid_bernoulli.png")


FIGS = {"circulation": fig_circulation, "strength_law": fig_strength, "best_profile": fig_best_profile,
        "light_time": fig_light_time, "swarm_orbits": fig_swarm, "fluid_bernoulli": fig_fluid}

if __name__ == "__main__":
    for name in (sys.argv[1:] or FIGS):
        FIGS[name]()
