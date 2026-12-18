"""Figure for the measurement of slide 16 of White's 2013 deck (NTRS 20130011213).

Left : the six curves as measured (columns.csv, method B), with the top curve moved down by the rule
       (1 - (dU/dt)^2/c^2)^2 drawn over each lower one.
Right: the top curve against the standard total energy for the parameters in the chart's title
       (Pfenning and Ford 1997 eq. 26 with Alcubierre's tanh wall, as in RESULTS.md section 4).

Run from the repository root, after digitise.py:

    .venv/Scripts/python.exe -I work/white-chart/plot_chart.py

Input : columns.csv in this folder (written by digitise.py); the constants and the function for the
        standard total are imported from digitise.py.
Output: chart_measured.png in this folder.

The figure is drawn from measured coordinates; nothing of the slide's image is in it.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))          # -I does not put the script's folder on the path

import matplotlib                       # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt         # noqa: E402

from digitise import JUPITER_KG, SERIES, VOYAGER_KG, tanh_profile_kg  # noqa: E402

MEASURED = "#257de0"    # what was read off the slide
STANDARD = "#f47230"    # the standard total
INK = "#191919"
INK2 = "#666666"
GRID = "#e9e9e9"
AXIS = "#b5b5b5"
GAP_PX = 20.0           # two neighbouring 8 px bins farther apart than this: the curve is covered between


def load_columns() -> dict[str, np.ndarray]:
    """series -> array of (x_px, log10 thickness fraction, log10 mass in kg), sorted along the axis."""
    out: dict[str, list] = {}
    with open(HERE / "columns.csv", newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            out.setdefault(row["series_dU_dt"], []).append(
                (float(row["x_px_mean"]), float(row["log10_thickness_fraction"]), float(row["log10_mass_kg"])))
    return {k: np.array(sorted(v)) for k, v in out.items()}


def broken(arr: np.ndarray) -> tuple[np.ndarray, np.ndarray, int]:
    """x and mass for plotting, with a break wherever the curve is covered on the slide."""
    x_px, lx, ly = arr.T
    brk = np.where(np.diff(x_px) > GAP_PX)[0] + 1
    return 10.0 ** np.insert(lx, brk, np.nan), 10.0 ** np.insert(ly, brk, np.nan), len(brk)


def style(ax, title: str) -> None:
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(8e-6, 2.6)
    ax.set_xticks([1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1e0])
    ax.minorticks_off()
    ax.grid(True, which="major", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=10.5, length=3, color=AXIS)
    ax.set_xlabel("shell thickness fraction (the slide's horizontal axis)", color=INK, fontsize=11)
    ax.set_title(title, loc="left", color=INK, fontsize=12, fontweight="bold", pad=31)


def main() -> None:
    cols = load_columns()
    top = cols["0c"]
    grid_lx = np.linspace(top[:, 1].min(), top[:, 1].max(), 800)
    top_ly = np.interp(grid_lx, top[:, 1], top[:, 2])

    fig = plt.figure(figsize=(13, 5.7))
    ax1 = fig.add_axes([0.062, 0.155, 0.385, 0.72])
    ax2 = fig.add_axes([0.612, 0.155, 0.375, 0.72])

    # ---- left: the six curves and the rule --------------------------------------------------------
    style(ax1, "The slide's six curves, measured from its image")
    ax1.set_ylim(10 ** -0.6, 10 ** 28.6)
    ax1.set_yticks([10.0 ** k for k in range(0, 29, 4)])
    ax1.set_ylabel("total exotic mass, kg (the slide's vertical axis)", color=INK, fontsize=11)

    for kg, name, x_text, ha in ((JUPITER_KG, "Jupiter, 1.9 × 10$^{27}$ kg", 2.2, "right"),
                                 (VOYAGER_KG, "Voyager 1, 722 kg", 1.1e-5, "left")):
        ax1.axhline(kg, color=INK2, linewidth=1.2, dashes=(6, 4))
        ax1.annotate(name, xy=(x_text, kg), xytext=(0, 5), textcoords="offset points",
                     ha=ha, va="bottom", color=INK2, fontsize=10)

    gaps = {}
    for label, _marker, _colour, _rgb, one_minus_beta in SERIES:
        x, m, n_gaps = broken(cols[label])
        gaps[label] = n_gaps
        ax1.plot(x, m, color=MEASURED, linewidth=3.4, solid_capstyle="round",
                 label="read off the slide" if one_minus_beta is None else None)
        if one_minus_beta is not None:
            rule = 2.0 * np.log10(one_minus_beta * (2.0 - one_minus_beta))      # log10 of (1 - beta^2)^2
            ax1.plot(10.0 ** grid_lx, 10.0 ** (top_ly + rule), color=INK, linewidth=0.9,
                     label="the top curve × (1 − (dU/dt)$^2$/c$^2$)$^2$" if label == "0.9c" else None)
        # name each curve at its right end: where the top curve ends, moved down by the rule
        end_m = 10.0 ** (top_ly[-1] + (0.0 if one_minus_beta is None else rule))
        text = "dU/dt = 0" if one_minus_beta is None else label.replace("c", " c")
        ax1.annotate(text, xy=(2.6, end_m), xytext=(7, 0), textcoords="offset points",
                     ha="left", va="center", color=INK, fontsize=10.5, annotation_clip=False)
    ax1.legend(loc="lower left", bbox_to_anchor=(-0.012, 1.0), ncol=2, frameon=False, fontsize=10.5,
               labelcolor=INK, handlelength=2.2, borderaxespad=0.25, columnspacing=1.8)

    # ---- right: the top curve against the standard total -------------------------------------------
    style(ax2, "The top curve against Pfenning and Ford's total")
    ax2.set_ylim(10 ** 19.2, 10 ** 34.3)
    ax2.set_yticks([10.0 ** k for k in range(20, 35, 2)])
    ax2.set_ylabel("total exotic mass, kg", color=INK, fontsize=11)
    ax2.text(0.0, 1.028, "for the chart's title: 10 m diameter, apparent speed 10 c",
             transform=ax2.transAxes, ha="left", va="bottom", color=INK2, fontsize=10.5)

    xs = np.logspace(np.log10(2e-5), np.log10(2.0), 160)
    std = np.log10([tanh_profile_kg(float(v)) for v in xs])
    in_range = (top[:, 1] >= np.log10(0.05)) & (top[:, 1] <= 0.0)
    shift = float(np.mean(np.interp(top[in_range, 1], np.log10(xs), std) - top[in_range, 2]))

    ax2.plot(xs, 10.0 ** std, color=STANDARD, linewidth=2.4, solid_capstyle="round")
    ax2.plot(xs, 10.0 ** (std - shift), color=INK2, linewidth=1.2, dashes=(6, 4))
    x, m, _ = broken(top)
    ax2.plot(x, m, color=MEASURED, linewidth=3.4, solid_capstyle="round")

    ax2.annotate("Pfenning and Ford's formula for a radius of 5 m\nand a speed of 10 c: falls as 1/thickness",
                 xy=(2.4, 10 ** 28.15), ha="right", va="top", color=INK, fontsize=10.5)
    ax2.annotate("the slide's top curve, dU/dt = 0:\nfalls as 1/thickness$^2$ for thin walls",
                 xy=(1.2e-3, 10 ** 23.8), xytext=(10, 12),
                 textcoords="offset points", ha="left", va="bottom", color=INK, fontsize=10.5)
    y_dashed = float(np.interp(np.log10(1.5e-4), np.log10(xs), std)) - shift
    ax2.annotate(f"the formula's curve moved\ndown by {shift:.2f} powers of ten",
                 xy=(1.5e-4, 10 ** y_dashed), xytext=(1.3e-5, 10 ** 21.9), textcoords="data",
                 ha="left", va="top", color=INK2, fontsize=10.5,
                 arrowprops=dict(arrowstyle="-", color=INK2, linewidth=0.8, shrinkA=2, shrinkB=3,
                                 relpos=(0.45, 1.0)))

    fig.text(0.062, 0.022, "Measured from the image on slide 16 of White, \"Warp Field Mechanics 102\" (2013), "
             "NTRS 20130011213. Drawn by work/white-chart/plot_chart.py from columns.csv.",
             color=INK2, fontsize=8.5, ha="left", va="bottom")

    out = HERE / "chart_measured.png"
    fig.savefig(out, dpi=130, facecolor="white")
    print("wrote", out.name)
    print("breaks where the curve is covered:", gaps)
    print(f"standard total minus top curve, mean over 0.05 <= x <= 1: {shift:.3f} decades "
          f"({int(in_range.sum())} bins)")


if __name__ == "__main__":
    main()
