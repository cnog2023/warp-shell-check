"""The thin-shell benchmark of note 16, across our compactness scan.

For the Fuchs construction at each compactness: the tangential pressure integrated over proper
thickness, over the energy density integrated the same way, next to the thin-shell junction value
(1 - s)/(4s) at the shell's own cavity clock rate s. Added on 14 December 2026 after Le's elastic
shell turned out to sit at 0.84 of its junction value (note 17).

Usage (repository root):  .venv\\Scripts\\python work\\stability\\thin_shell_scan.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thin_shell_benchmark as tb  # noqa: E402


def main():
    print("compactness | cavity clock rate s | integrated Pt/rho | thin shell (1-s)/(4s) | ours / thin | ours / compactness")
    for f in (1 / 3, 1 / 10, 1 / 30, 1 / 100, 1e-3, 1e-4):
        t = tb.thick_shell(f)
        s = t["s_cav"]
        ratio = t["Pi_t"] / t["Sigma"]
        thin = (1 - s) / (4 * s)
        C = float(t["compactness"])
        print(f"{C:.4e} | {s:.8f} | {ratio:.5e} | {thin:.5e} | {ratio / thin:.3f} | {ratio / C:.3f}")


if __name__ == "__main__":
    main()
