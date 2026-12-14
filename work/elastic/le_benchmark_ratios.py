"""Stress ratios of Le's elastic-shell benchmark, for comparison with our numbers.

Reads the static profile that warpax's example 11 writes (elastic_static.csv; columns per
repos/warpax/results/elastic_shell/README.md, units G = c = 1) and prints

  - the compactness 2M/b and the cavity lapse (README normalisation of Phi);
  - peak tangential pressure over peak energy density, as a multiple of the compactness
    (our strength law for the Fuchs construction is 0.76 x compactness, work/shell/RESULTS.md 6);
  - tangential and radial pressure integrated over proper thickness, over the energy density
    integrated the same way, next to the thin-shell junction value (1 - s)/(4s) of note 16.

Usage:  .venv\\Scripts\\python work\\elastic\\le_benchmark_ratios.py [path to elastic_static.csv]
Default path: the file packaged with the local warpax clone (read only, never edited).
"""
import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "repos" / "warpax" / "results" / "elastic_shell" / "elastic_static.csv"


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
    rows = list(csv.DictReader(open(path)))
    r = [float(x["r"]) for x in rows]
    m = [float(x["m"]) for x in rows]
    rho = [float(x["rho"]) for x in rows]
    pt = [float(x["p_t"]) for x in rows]
    pr = [float(x["p_r"]) for x in rows]
    phi = [float(x["Phi_unnormalized"]) for x in rows]
    M, a, b = m[-1], r[0], r[-1]
    C = 2 * M / b
    s = math.exp(phi[0] - phi[-1] + 0.5 * math.log(1 - 2 * M / b))  # cavity lapse

    def integ(f):  # trapezoid over proper radial length
        tot = 0.0
        for j in range(1, len(r)):
            g0 = 1 / math.sqrt(1 - 2 * m[j - 1] / r[j - 1])
            g1 = 1 / math.sqrt(1 - 2 * m[j] / r[j])
            tot += 0.5 * (f[j - 1] * g0 + f[j] * g1) * (r[j] - r[j - 1])
        return tot

    i = max(range(len(pt)), key=lambda j: pt[j])
    dev = max(abs(x - y) for x, y in zip(pt, pr))
    it, ir, irho = integ(pt), integ(pr), integ(rho)
    thin = (1 - s) / (4 * s)
    print(f"file: {path}")
    print(f"faces a = {a:.6f}, b = {b:.6f}; mass M = {M:.8f}; compactness 2M/b = {C:.6e}")
    print(f"cavity lapse s = {s:.8f}; equivalent thin-shell radius 2M/(1 - s^2) = {2 * M / (1 - s * s):.3f}")
    print(f"peak p_t = {pt[i]:.4e} at r = {r[i]:.3f}; peak rho = {max(rho):.4e}; p_t range {min(pt):.3e} to {max(pt):.3e}")
    print(f"peak p_t / peak rho        = {pt[i] / max(rho):.4e} = {pt[i] / max(rho) / C:.3f} x compactness")
    print(f"peak |p_t - p_r| / peak rho = {dev / max(rho):.4e} = {dev / max(rho) / C:.3f} x compactness")
    print(f"integrated p_t / integrated rho = {it / irho:.4e} = {it / irho / C:.3f} x compactness")
    print(f"integrated p_r / integrated rho = {ir / irho:.4e} = {ir / irho / C:.3f} x compactness")
    print(f"thin-shell junction value (1 - s)/(4s) = {thin:.4e}; elastic shell / thin shell = {it / irho / thin:.3f}")


if __name__ == "__main__":
    main()
