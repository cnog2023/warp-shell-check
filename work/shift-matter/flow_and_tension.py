"""
flow_and_tension.py -- what the matter of the warp shell has to do to carry the shift.

Input: the central-plane slices exported by matlab/shift_matrix.m (work/matrix/run-fine, run-coarse):
the Eulerian stress-energy T^ab in an orthonormal frame, for four compactnesses C and eleven (six)
shifts. At every active cell the script finds the matter's own rest frame (the timelike eigenvector
of T^a_b) and reads off there

  speed     the speed of that rest frame relative to the Eulerian observer;
  p_min     the smallest principal pressure: negative means the matter is under tension;
  p_max     the largest principal pressure (compression);

and applies the complete test for a swarm of free particles. A stress-energy is a sum of particle
streams, T^ab = sum of w p^a p^b with w > 0 and p^a causal, if and only if the matrix T^ab is positive
semidefinite AND its trace condition -T^a_a >= 0 holds (the set is the dual cone of the
S-lemma cone {Q : Q + s eta >= 0}). Where the matter has a rest frame, positive semidefinite means:
energy density and all three principal pressures are non-negative, and the trace condition reads
rho - sum p_i >= 0. Part 1 (analyse_matrix.py, type_and_swarm) asked for a rest frame and for the
trace condition in it; this script adds the missing half.

Four shares of the active cells are printed for every case:
  trace alone             -T^a_a >= 0, from the components as exported (needs no rest frame);
  rest frame and trace    the test of Part 1;
  complete                rest frame, trace, and no negative principal pressure;
  complete, second way    the matrix T^ab positive semidefinite (its smallest eigenvalue, no rest frame
                          asked for) and the trace alone. Positive semidefiniteness is a property of the
                          tensor, so this is the same test computed differently.

Ratios to the local rest energy density are taken only where it exceeds RHO_MIN of rho0, so that the
thin smoothed skin of the shell does not decide them; absolute numbers are fractions of rho0.

Usage (repository root):
  .venv\\Scripts\\python work\\shift-matter\\flow_and_tension.py work\\matrix\\run-fine
  .venv\\Scripts\\python work\\shift-matter\\flow_and_tension.py work\\matrix\\run-coarse
Writes flow_cases_<run>.csv next to this file.
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "matrix"))
from analyse_matrix import ETA, NOISE, eulerian_tensor  # noqa: E402

EDGE = 2
RHO_MIN = 0.05      # local rest energy density, fraction of rho0, below which ratios are not quoted


def rest_frame(T):
    """Per cell: is there a rest frame; its energy density, sorted principal pressures, 3-velocity."""
    lam, vec = np.linalg.eig(T @ ETA)                       # T^a_b
    scale = np.abs(lam.real).max(axis=1) + 1e-300
    real = np.all(np.abs(lam.imag) < 1e-8 * scale[:, None], axis=1)
    V = vec.real.transpose(0, 2, 1)
    norms = np.einsum("nki,ij,nkj->nk", V, ETA, V)
    ok = real & ((norms < 0).sum(axis=1) == 1)
    n = T.shape[0]
    rho = np.full(n, np.nan)
    p = np.full((n, 3), np.nan)
    v = np.full((n, 3), np.nan)
    idx = np.where(ok)[0]
    if idx.size:
        t = np.argmax(norms[idx] < 0, axis=1)
        k = np.arange(idx.size)
        rho[idx] = -lam.real[idx][k, t]
        mask = np.ones((idx.size, 4), bool)
        mask[k, t] = False
        p[idx] = np.sort(lam.real[idx][mask].reshape(-1, 3), axis=1)
        U = V[idx][k, t]
        v[idx] = U[:, 1:] / U[:, :1]
    return ok, rho, p, v


def analyse(path):
    s = loadmat(path, squeeze_me=True)
    rho0 = float(s["rho0"])
    T = eulerian_tensor(s, EDGE) / rho0
    x = np.asarray(s["x"])[EDGE:-EDGE]
    y = np.asarray(s["y"])[EDGE:-EDGE]
    X, Y = np.meshgrid(x, y, indexing="ij")
    r = np.hypot(X, Y).ravel()
    active = np.abs(T).max(axis=(1, 2)) > 1e-6
    Ta = T[active]
    ok, rho, p, v = rest_frame(Ta)
    ra = r[active]
    xa, ya = X.ravel()[active], Y.ravel()[active]
    speed = np.linalg.norm(v, axis=1)
    trace = rho - p.sum(axis=1)                            # in the rest frame; nan where there is none
    trace_inv = Ta[:, 0, 0] - Ta[:, 1, 1] - Ta[:, 2, 2] - Ta[:, 3, 3]   # -T^a_a from the exported components
    solid = ok & (rho > RHO_MIN)
    push_only = ok & (p[:, 0] >= -NOISE)                   # no tension anywhere
    swarm_old = ok & (rho > 0) & (trace >= -NOISE)         # the test of Part 1: a rest frame, and the trace there
    swarm = swarm_old & push_only                          # the complete test
    psd = np.linalg.eigvalsh(Ta).min(axis=1) >= -NOISE     # the matrix T^ab positive semidefinite
    swarm_psd = psd & (trace_inv >= -NOISE)                # the complete test a second way, no rest frame asked for
    C = 2 * 6.67430e-11 * float(s["M_kg"]) / (20.0 * 2.99792458e8 ** 2)
    ten = np.where(solid, -p[:, 0] / rho, -np.inf)
    com = np.where(solid, p[:, 2] / rho, -np.inf)
    spd = np.where(solid, speed, -np.inf)
    it, ic, iv = int(np.argmax(ten)), int(np.argmax(com)), int(np.argmax(spd))
    j = np.linalg.norm(Ta[:, 0, 1:], axis=1)
    ij = int(np.argmax(j))
    return dict(case=path.stem, C=C, beta=float(s["beta"]), beta_over_C=float(s["beta"]) / C,
                cells=int(active.sum()), no_rest_frame=int((~ok).sum()),
                trace_alone=float((trace_inv >= -NOISE).mean()), trace_fails_with_rest_frame=int((ok & (trace_inv < -NOISE)).sum()),
                rest_frame_and_trace=float(swarm_old.mean()), swarm_complete=float(swarm.mean()),
                swarm_complete_second_way=float(swarm_psd.mean()),
                p_min_rho0=float(np.nanmin(p[:, 0])),
                max_speed=float(spd[iv]), r_speed=float(ra[iv]),
                max_tension=float(ten[it]), r_tension=float(ra[it]), x_tension=float(xa[it]), y_tension=float(ya[it]),
                max_compression=float(com[ic]), r_compression=float(ra[ic]),
                max_j_rho0=float(j[ij]), r_j=float(ra[ij]), T00_at_j=float(Ta[ij, 0, 0]))


def main():
    run = Path(sys.argv[1])
    rows = []
    for path in sorted(run.glob("slice_f*_b*.mat"), key=lambda q: [int(i) for i in re.findall(r"\d+", q.stem)]):
        rows.append(analyse(path))
        d = rows[-1]
        print(f"{d['case']:>13s} C={d['C']:.4f} b/C={d['beta_over_C']:.3f} | no rest frame {d['no_rest_frame']:5d} | "
              f"trace alone {100 * d['trace_alone']:6.2f} %, rest frame and trace {100 * d['rest_frame_and_trace']:6.2f} %, "
              f"swarm test complete {100 * d['swarm_complete']:6.2f} % (second way {100 * d['swarm_complete_second_way']:6.2f} %) | "
              f"p_min {d['p_min_rho0']:+.4f} rho0 | speed {d['max_speed']:.3f} c at {d['r_speed']:.1f} m | "
              f"tension {d['max_tension']:+.4f} at {d['r_tension']:.1f} m | compression {d['max_compression']:.4f} | "
              f"max j {d['max_j_rho0']:.3f} (T00 there {d['T00_at_j']:.3f}) at {d['r_j']:.1f} m", flush=True)
    out = HERE / f"flow_cases_{run.name.replace('run-', '')}.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("written:", out.name)
    # the static construction itself, from its 1D profiles (no solver involved): where it is under tension
    sys.path.insert(0, str(HERE))
    from circulation import FACTORS, profile
    print("static shell, 1D construction: where the tangential pressure is negative (tension), inside the matter (density above 1e-3 rho0)")
    for fac in FACTORS.values():
        p = profile(fac)
        m = (p["pt"] < 0) & (p["rho"] > 1e-3 * p["rho0"])
        i = int(np.argmin(np.where(m, p["pt"], 0.0)))
        with np.errstate(divide="ignore", invalid="ignore"):
            k = int(np.argmax(np.where(m, -p["pt"] / p["rho"], 0.0)))
        print(f"   C={p['C']:.4f}: between {p['r'][m].min():.2f} and {p['r'][m].max():.2f} m; most negative {p['pt'][i] / p['rho0']:+.5f} rho0 "
              f"at {p['r'][i]:.2f} m; largest tension over local energy density {-p['pt'][k] / p['rho'][k]:.4f} at {p['r'][k]:.2f} m "
              f"(where the density is {p['rho'][k] / p['rho0']:.3f} rho0)")


if __name__ == "__main__":
    main()
