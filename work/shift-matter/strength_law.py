"""
strength_law.py -- how strong the matter of the shell has to be to carry a given shift.

flow_and_tension.py finds, in every exported case, the rest frame of the matter at each cell and the
stresses in that frame. Where the shift makes the matter flow, the stress along the flow turns into a
tension. This script puts a formula next to those measurements and draws the consequence for materials.

The formula ("rope law"). Take matter that, for the observers at rest in the shell, has energy density
rho, momentum density j along one direction and no stress along that direction. In its own rest frame it
has then

    energy density   rho_r = ( rho + sqrt(rho^2 - 4 j^2) ) / 2
    tension          tau   = ( rho - sqrt(rho^2 - 4 j^2) ) / 2

so tau / rho_r = F(x) = (1 - sqrt(1 - x^2)) / (1 + sqrt(1 - x^2)) with x = 2 j / rho, which is the shift
divided by the largest shift the null energy condition allows at that point (circulation.py). For small x,
F = x^2 / 4. A compression p already present along the flow lowers the tension by about p / rho.

Consequence. A material that holds a tension of s times its energy density carries at most x = 2 sqrt(s)
of the energy-condition ceiling (for small s). With the paper's profiles the ceiling is 0.0988 times the
compactness in weak field, and holding the static shell up needs a compactness below s / 0.76
(work/shell/RESULTS.md section 6), so the shift is at most about 0.26 s^1.5. The law is one of weak
gravity: the tension is of second order in the shift and competes with the static stresses, which are
of the order of the compactness (within 0.018 of the measurement at C = 1/100; at C = 1/3 the measured
tension is 0.46 to 0.70 of the law's from 0.04 C upward, and above it at 0.02 C).

Usage (repository root):  .venv\\Scripts\\python work\\shift-matter\\strength_law.py
Reads flow_cases_fine.csv (written by flow_and_tension.py); writes strength_law.csv.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C_LIGHT = 299792458.0
# strength over rho c^2: the reference ratios of work/shell/RESULTS.md section 6
MATERIALS = (("steel", 7e-13), ("carbon fibre", 4e-11), ("diamond", 4e-10), ("graphene", 6e-10))
STATIC_LAW = 0.76          # required compressive strength over energy density = 0.76 x compactness (work/shell)
WEAK_CEILING = 0.0988      # energy-condition ceiling over compactness, paper's profiles, compactness 1/100 (work/matrix)


def F(x):
    x = np.clip(x, 0.0, 1.0)
    return (1 - np.sqrt(1 - x * x)) / (1 + np.sqrt(1 - x * x))


def main():
    rows = list(csv.DictReader(open(HERE / "flow_cases_fine.csv", encoding="utf-8")))
    out = []
    print("1. measured in the exported cases (flow_cases_fine.csv) against the rope law")
    print("   compactness | shift / C | fastest flow, c | largest 2 j / T00 | tension / rest energy: measured | rope law | where, m")
    for r in rows:
        C, b = float(r["C"]), float(r["beta_over_C"])
        if b == 0 or int(r["no_rest_frame"]) > 0:
            continue
        x = 2 * float(r["max_j_rho0"]) / float(r["T00_at_j"])
        meas, pred = float(r["max_tension"]), float(F(x))
        out.append((C, b, float(r["max_speed"]), x, meas, pred, float(r["r_tension"])))
        print(f"   {C:.4f} | {b:.2f} | {float(r['max_speed']):.3f} | {x:.3f} | {meas:.4f} | {pred:.4f} | {float(r['r_tension']):.1f}")
    with open(HERE / "strength_law.csv", "w", encoding="utf-8", newline="\n") as f:
        f.write("compactness,shift_over_C,fastest_flow_c,largest_2j_over_T00,tension_over_rest_energy_measured,rope_law,radius_of_largest_tension_m\n")
        for row in out:
            f.write(",".join(f"{t:.6g}" for t in row) + "\n")
    weak = [o for o in out if abs(o[0] - 0.01) < 1e-9]
    worst = max(abs(o[4] - o[5]) for o in weak)
    print(f"   at compactness 1/100 the rope law is within {worst:.4f} of the measured ratio at every shift;")
    print("   at 1/3 the measured tension is lower, by the compression the static shell already has along the flow")
    print("   (and at the two lowest shifts the largest tension sits at the outer wall, where the static shell has it at zero shift)")

    print("2. what a material allows")
    print("   tension it holds, over its energy density: s  ->  shift at most 2 sqrt(s) of the energy-condition ceiling")
    print(f"   paper's profiles in weak field: ceiling {WEAK_CEILING} x compactness; static shell: compactness below s / {STATIC_LAW}")
    k = 2 * WEAK_CEILING / STATIC_LAW
    print(f"   together: shift at most {k:.3f} s^1.5 (if the material is as strong in tension as in compression)")
    print("   material | s | largest compactness | largest shift, c | in metres per second")
    for name, s in MATERIALS:
        v = k * s ** 1.5
        print(f"   {name:13s} | {s:.0e} | {s / STATIC_LAW:.1e} | {v:.1e} | {v * C_LIGHT:.1e}")
    print("   the statement this replaces (REPORT.md 4.4 before 18 December 2026): a shift of about 0.13 s, 2.5 cm/s for graphene,")
    print("   which counted the static hoop stress only and not the stress the circulating matter needs")


if __name__ == "__main__":
    main()
