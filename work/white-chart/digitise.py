"""Digitise the chart on slide 16 of White's 2013 deck (NTRS 20130011213) and measure how its six
curves are spaced.

Run from the repository root:

    .venv/Scripts/python.exe -I work/white-chart/digitise.py

Input : sources/papers/2013_white_warp_field_mechanics_102_energy_optimization_ntrs_20130011213.pdf
        (fetched by tools/fetch_sources.py; page 16 is one embedded image of 2420 x 1870 pixels)
Output: calibration.csv, markers.csv, columns.csv, offsets.csv, top_curve.csv, RESULTS.md, all in
        this folder and all regenerated on every run.

Nothing of the slide is copied into the repository: the outputs are measured coordinates and the
tables made from them. The method is described in README.md.
"""
from __future__ import annotations

import csv
import hashlib
import math
import sys
from pathlib import Path

import numpy as np
import pymupdf
import scipy
from scipy import integrate, ndimage, optimize

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PDF = ROOT / "sources" / "papers" / "2013_white_warp_field_mechanics_102_energy_optimization_ntrs_20130011213.pdf"
PAGE = 16
EXPECT_SIZE = (2420, 1870)

# Legend entry, marker as drawn, marker colour, and 1 - beta for beta = (dU/dt)/c.
# The colours are the default palette of Excel 2007 charts; the order is the legend's, top to bottom.
SERIES = [
    ("0c", "square", "red", (170, 70, 67), None),
    ("0.9c", "triangle", "green", (137, 165, 78), 1e-1),
    ("0.999c", "cross", "purple", (113, 88, 143), 1e-3),
    ("0.99999c", "star", "aqua", (65, 152, 175), 1e-5),
    ("0.9999999c", "circle", "orange", (219, 132, 61), 1e-7),
    ("0.999999999c", "diamond", "blue", (69, 114, 167), 1e-9),
]
COLOUR_TOL = 36.0          # largest RGB distance from a reference colour
X_MIN, X_MAX = 470, 1845   # left of 470 a dark-red arrow is drawn over the chart
Y_MIN, Y_MAX = 415, 1579   # below 1579 blue arrowheads and ring pictures are drawn over the chart
GAP = 14                   # rows; pixels of one series in one column closer than this are one marker
GATE = 12                  # px; a marker farther than this from its own curve's running median is not one
PAIR_TOL = 2.0             # px; markers of two series closer than this in x are the same abscissa

# The title of the chart: "10m diameter, v_apparent=10c"
RADIUS_M = 5.0
V_OVER_C = 10.0
C_SI = 299792458.0
C2_OVER_G = C_SI ** 2 / 6.67430e-11          # kg per metre of geometric mass
# Reference masses the deck prints: "Jupiter 1.9x10^27" (slide 16), Voyager 1 "0.722 t" (slide 2)
JUPITER_KG = 1.9e27
VOYAGER_KG = 722.0


def write_csv(path: Path, header: list[str], rows: list[list]) -> None:
    with open(path, "w", newline="\n", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(header)
        wr.writerows(rows)


def group_runs(idx) -> list[tuple[int, int]]:
    """Consecutive integers -> list of (first, last)."""
    out: list[tuple[int, int]] = []
    if len(idx) == 0:
        return out
    start = prev = int(idx[0])
    for v in idx[1:]:
        v = int(v)
        if v != prev + 1:
            out.append((start, prev))
            start = v
        prev = v
    out.append((start, prev))
    return out


def running_median(v: np.ndarray, half: int) -> np.ndarray:
    return np.array([np.median(v[max(0, i - half):i + half + 1]) for i in range(len(v))])


def load_image() -> tuple[np.ndarray, str]:
    data = PDF.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    doc = pymupdf.open(stream=data, filetype="pdf")
    page = doc[PAGE - 1]
    xref = max(page.get_images(full=True), key=lambda im: im[2] * im[3])[0]
    pix = pymupdf.Pixmap(doc, xref)
    if pix.n - pix.alpha != 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    if pix.alpha:
        pix = pymupdf.Pixmap(pix, 0)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).astype(np.int16)
    if (pix.width, pix.height) != EXPECT_SIZE:
        raise SystemExit(f"unexpected image size {pix.width} x {pix.height}")
    return img, sha


def calibrate(img: np.ndarray) -> dict:
    """Axis scales from the grid lines: pixel = a + b * log10(value) on both axes."""
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    grey = (np.abs(r - g) < 12) & (np.abs(g - b) < 12) & (r > 110) & (r < 215)
    row_frac = grey[:, 420:1800].mean(axis=1)
    col_frac = grey[440:1680, :].mean(axis=0)
    ys = [0.5 * (a + z) for a, z in group_runs(np.flatnonzero(row_frac > 0.6)) if 400 < a < 1710]
    xs = [0.5 * (a + z) for a, z in group_runs(np.flatnonzero(col_frac > 0.6)) if 390 < a < 1845]
    # y: labelled lines every two decades from 1.00E+28 (top) to 1.00E+00 (bottom)
    logm = [28.0 - 2.0 * i for i in range(15)]
    # x: lines at 1..9 times each decade from 1.00E-05 to 1.00E+00, and the right border at 2
    logx = [math.log10(m) + n for n in range(-5, 0) for m in range(1, 10)] + [0.0, math.log10(2.0)]
    if len(ys) != len(logm) or len(xs) != len(logx):
        raise SystemExit(f"grid lines found: {len(ys)} horizontal, {len(xs)} vertical; expected 15 and 47")
    by, ay = np.polyfit(logm, ys, 1)
    bx, ax = np.polyfit(logx, xs, 1)
    res_y = np.array(ys) - (ay + by * np.array(logm))
    res_x = np.array(xs) - (ax + bx * np.array(logx))
    return dict(ax=ax, bx=bx, ay=ay, by=by, xs=xs, ys=ys, logx=logx, logm=logm, res_x=res_x, res_y=res_y)


def classify(img: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Series index per pixel (-1: none) inside the plot region, and the mask of the drawn-over red."""
    h, wd, _ = img.shape
    cls = np.full((h, wd), -1, dtype=np.int8)
    sub = img[Y_MIN:Y_MAX + 1, X_MIN:X_MAX + 1].astype(np.float32)
    refs = np.array([s[3] for s in SERIES], dtype=np.float32)
    dist = np.sqrt(((sub[:, :, None, :] - refs[None, None, :, :]) ** 2).sum(axis=3))
    k = dist.argmin(axis=2)
    cls[Y_MIN:Y_MAX + 1, X_MIN:X_MAX + 1] = np.where(dist.min(axis=2) < COLOUR_TOL, k, -1)
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    overlay = (r > 200) & (g < 110) & (b < 110)          # the bright-red boxes, lines and dots
    overlay = ndimage.binary_dilation(overlay, structure=np.ones((7, 7), bool))
    cls[overlay] = -1                                    # the red's own fringe is no marker
    return cls, overlay


def column_profiles(cls: np.ndarray, overlay: np.ndarray) -> tuple[list[dict], list[tuple]]:
    """Method B: in every pixel column, the top and bottom of each series' pixels; midpoint kept.

    Letters of the chart's captions and the head of the dark-red arrow leave pixels of a series' colour
    far from its curve. A first pass takes the largest group of pixels in each column; the running median
    of those midpoints over 81 columns is the curve's track; the second pass keeps, per column, the group
    nearest the track, and drops the column if that group is more than GATE pixels away."""
    prof: list[dict] = []
    tracks: list[tuple] = []
    for k in range(len(SERIES)):
        mask = cls == k
        groups: dict[int, list[tuple[int, int, int]]] = {}
        for x in range(X_MIN, X_MAX + 1):
            rows = np.flatnonzero(mask[:, x])
            if rows.size < 3:
                continue
            brk = np.flatnonzero(np.diff(rows) > GAP)
            starts = np.r_[0, brk + 1]
            ends = np.r_[brk, rows.size - 1]
            g = [(int(rows[a]), int(rows[z]), int(z - a + 1)) for a, z in zip(starts, ends) if z - a + 1 >= 3]
            if g:
                groups[x] = g
        xs = np.array(sorted(groups))
        largest = [max(groups[int(x)], key=lambda c: c[2]) for x in xs]
        track = running_median(np.array([0.5 * (c[0] + c[1]) for c in largest]), 40)
        d: dict[int, tuple] = {}
        dropped = 0
        for x, t in zip(xs, track):
            top, bot, n = min(groups[int(x)], key=lambda c: abs(0.5 * (c[0] + c[1]) - t))
            if abs(0.5 * (top + bot) - t) > GATE:
                dropped += 1
                continue
            occ = bool(overlay[max(top - 8, 0):bot + 9, int(x)].any())
            d[int(x)] = (top, bot, n, occ)
        prof.append(d)
        tracks.append((xs, track, dropped))
    return prof, tracks


def find_markers(cls: np.ndarray, overlay: np.ndarray, tracks: list[tuple]) -> list[dict]:
    """Method A: connected blobs of one colour; the ones of single-marker size, clear of the red
    drawn over the chart and within GATE pixels of the curve's track, are kept."""
    st = np.ones((3, 3), bool)
    out: list[dict] = []
    for k in range(len(SERIES)):
        mask = ndimage.binary_closing(cls == k, structure=st)
        lab, n = ndimage.label(mask, structure=st)
        areas = ndimage.sum_labels(mask, lab, index=np.arange(1, n + 1))
        blobs = []
        for i, sl in enumerate(ndimage.find_objects(lab)):
            y0, y1 = sl[0].start, sl[0].stop - 1
            x0, x1 = sl[1].start, sl[1].stop - 1
            occ = bool(overlay[max(y0 - 3, 0):y1 + 4, max(x0 - 3, 0):x1 + 4].any())
            blobs.append(dict(series=k, x=0.5 * (x0 + x1), y=0.5 * (y0 + y1), w=x1 - x0 + 1, h=y1 - y0 + 1,
                              area=int(areas[i]), occluded=occ, single=False))
        txs, tys, _ = tracks[k]
        small = [b for b in blobs if b["area"] >= 15 and b["w"] <= 20 and b["h"] <= 20 and not b["occluded"]
                 and abs(b["y"] - float(np.interp(b["x"], txs, tys))) <= GATE]
        w_nom = float(np.median([b["w"] for b in small]))
        h_nom = float(np.median([b["h"] for b in small]))
        for b in small:
            b["single"] = abs(b["w"] - w_nom) <= 2 and abs(b["h"] - h_nom) <= 2
        for b in blobs:
            b["w_nom"], b["h_nom"] = w_nom, h_nom
        out.extend(b for b in blobs if b["area"] >= 15)
    return out


def anchor_dots(img: np.ndarray) -> list[tuple[float, float, float]]:
    """Centres and radii of the round red dots drawn on the slide (largest inscribed circles)."""
    r, g, b = img[..., 0], img[..., 1], img[..., 2]
    dt = ndimage.distance_transform_edt((r > 200) & (g < 80) & (b < 80))
    lab, n = ndimage.label(dt >= 10.0)
    dots = []
    for i in range(1, n + 1):
        m = lab == i
        peak = float(dt[m].max())
        ys, xs = np.nonzero(m & (dt >= peak - 1.0))
        dots.append((float(xs.mean()), float(ys.mean()), peak))
    return dots


def hypotheses(deficit: float) -> dict[str, float]:
    """log10 of the factor by which a curve would lie below the dU/dt = 0 curve; beta = 1 - deficit."""
    one_minus_b2 = deficit * (2.0 - deficit)
    return {
        "(1-b^2)^2": 2.0 * math.log10(one_minus_b2),
        "(1-b^2)": math.log10(one_minus_b2),
        "(1-b^2)^(1/2)": 0.5 * math.log10(one_minus_b2),
        "(1-b)^2": 2.0 * math.log10(deficit),
        "(1-b)": math.log10(deficit),
    }


def stats(v: np.ndarray) -> tuple[int, float, float, float]:
    """n, median, mean, standard deviation."""
    if v.size == 0:
        return 0, float("nan"), float("nan"), float("nan")
    return int(v.size), float(np.median(v)), float(v.mean()), float(v.std(ddof=1)) if v.size > 1 else 0.0


def pf_eq28_kg(x: float) -> float:
    """Pfenning and Ford 1997 eq. 28, magnitude, in kg, for a wall of thickness Delta = x * R."""
    delta = x * RADIUS_M
    return C2_OVER_G * V_OVER_C ** 2 / 12.0 * (RADIUS_M ** 2 / delta + delta / 12.0)


def tanh_profile_kg(x: float) -> float:
    """Pfenning and Ford 1997 eq. 26, magnitude, in kg, by quadrature for Alcubierre's tanh shape
    function with sigma = 2 / (x * R): the axis label "2*R/S" read as 2 / (R * sigma)."""
    big_r = RADIUS_M
    sigma = 2.0 / (x * big_r)
    norm = 2.0 * math.tanh(sigma * big_r)

    def integrand(r: float) -> float:
        a = 1.0 / math.cosh(min(sigma * (r + big_r), 350.0)) ** 2
        b = 1.0 / math.cosh(min(abs(sigma * (r - big_r)), 350.0)) ** 2
        fp = sigma * (a - b) / norm
        return r * r * fp * fp

    span = 40.0 / sigma
    lo, hi = max(0.0, big_r - span), big_r + span
    pts = sorted({lo, big_r, hi})
    total = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        total += integrate.quad(integrand, a, b, limit=400, epsabs=0.0, epsrel=1e-10)[0]
    # below lo (only when sigma * R > 40) the integrand is smaller than exp(-160) of its peak
    return C2_OVER_G * V_OVER_C ** 2 / 12.0 * total


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    img, sha = load_image()
    cal = calibrate(img)
    ax, bx, ay, by = cal["ax"], cal["bx"], cal["ay"], cal["by"]

    def log_x(px):
        return (np.asarray(px, dtype=float) - ax) / bx

    def log_m(py):
        return (np.asarray(py, dtype=float) - ay) / by

    cls, overlay = classify(img)
    prof, tracks = column_profiles(cls, overlay)
    blobs = find_markers(cls, overlay, tracks)
    dots = [d for d in anchor_dots(img) if 400 < d[0] < 1900 and 400 < d[1] < 1700 and 11.0 <= d[2] <= 17.0]
    names = [s[0] for s in SERIES]

    # ---- calibration.csv
    rows = [["x", f"{10 ** lv:.6g}", f"{p:.1f}", f"{ax + bx * lv:.2f}", f"{r:+.2f}"]
            for lv, p, r in zip(cal["logx"], cal["xs"], cal["res_x"])]
    rows += [["y", f"1e{int(lv)}", f"{p:.1f}", f"{ay + by * lv:.2f}", f"{r:+.2f}"]
             for lv, p, r in zip(cal["logm"], cal["ys"], cal["res_y"])]
    write_csv(HERE / "calibration.csv", ["axis", "value", "line_px", "fit_px", "residual_px"], rows)

    # ---- markers.csv (method A)
    singles = [[b for b in blobs if b["series"] == k and b["single"]] for k in range(6)]
    for s in singles:
        s.sort(key=lambda b: b["x"])
    write_csv(HERE / "markers.csv",
              ["series_dU_dt", "x_px", "y_px", "width_px", "height_px", "log10_thickness_fraction", "log10_mass_kg"],
              [[names[k], f"{b['x']:.1f}", f"{b['y']:.1f}", b["w"], b["h"], f"{float(log_x(b['x'])):.4f}",
                f"{float(log_m(b['y'])):.4f}"] for k in range(6) for b in singles[k]])

    # ---- columns.csv (method B), binned to 8 px
    crow = []
    for k in range(6):
        good = sorted(x for x, v in prof[k].items() if not v[3])
        for b0 in range(X_MIN, X_MAX + 1, 8):
            xs = [x for x in good if b0 <= x < b0 + 8]
            if len(xs) < 3:
                continue
            mids = [0.5 * (prof[k][x][0] + prof[k][x][1]) for x in xs]
            xm, ym = float(np.mean(xs)), float(np.median(mids))
            crow.append([names[k], f"{xm:.1f}", f"{ym:.1f}", len(xs), f"{float(log_x(xm)):.4f}",
                         f"{float(log_m(ym)):.4f}"])
    write_csv(HERE / "columns.csv",
              ["series_dU_dt", "x_px_mean", "y_px_median_of_midpoints", "columns", "log10_thickness_fraction",
               "log10_mass_kg"], crow)

    # ---- offsets below the dU/dt = 0 curve
    segs = [("all", -9.0, 9.0)] + [(f"1e{n} to 1e{n + 1}", float(n), float(n + 1)) for n in range(-5, 0)] \
        + [("1 to 2", 0.0, 9.0)]
    red_x = np.array([b["x"] for b in singles[0]])
    red_y = np.array([b["y"] for b in singles[0]])
    off_rows = []
    summary = {}
    for k in range(1, 6):
        # A: single markers paired with the single marker of the top curve at the same abscissa
        pa = []
        for b in singles[k]:
            if red_x.size == 0:
                break
            j = int(np.argmin(np.abs(red_x - b["x"])))
            if abs(red_x[j] - b["x"]) <= PAIR_TOL:
                pa.append((b["x"], b["y"] - red_y[j]))
        pa = np.array(pa) if pa else np.zeros((0, 2))
        # B: columns clean in both series
        common = sorted(x for x in prof[k] if x in prof[0] and not prof[k][x][3] and not prof[0][x][3])
        pb = np.array([(x, 0.5 * (prof[k][x][0] + prof[k][x][1]) - 0.5 * (prof[0][x][0] + prof[0][x][1]))
                       for x in common]) if common else np.zeros((0, 2))
        hyp = hypotheses(SERIES[k][4])
        for method, arr in (("A markers", pa), ("B columns", pb)):
            for name, lo, hi in segs:
                lx = log_x(arr[:, 0]) if arr.size else np.zeros(0)
                sel = arr[(lx >= lo) & (lx < hi), 1] if arr.size else np.zeros(0)
                n, med, mean, sd = stats(sel)
                if n == 0:
                    continue
                off_rows.append([names[k], method, name, n, f"{med:.2f}", f"{mean:.2f}", f"{sd:.2f}",
                                 f"{med / by:.3f}", f"{mean / by:.3f}", f"{sd / abs(by):.3f}"]
                                + [f"{hyp[h]:.3f}" for h in hyp])
                if name == "all":
                    summary[(k, method)] = (n, med / by, mean / by, sd / abs(by))
    write_csv(HERE / "offsets.csv",
              ["series_dU_dt", "method", "thickness_fraction_range", "n", "median_px", "mean_px", "sd_px",
               "median_dex", "mean_dex", "sd_dex"] + [f"rule {h}" for h in hypotheses(0.1)], off_rows)

    # ---- the dU/dt = 0 curve
    targets = [m * 10.0 ** n for n in range(-5, 1) for m in (1, 2, 5) if 2e-5 <= m * 10.0 ** n <= 2.0]
    targets = sorted(set(targets + [2.5e-5]))
    top = []
    good0 = {x: v for x, v in prof[0].items() if not v[3]}
    for t in targets:
        px = ax + bx * math.log10(t)
        cols = [x for x in good0 if abs(x - px) <= 4.0]
        if len(cols) < 3:
            top.append((t, None))
            continue
        top.append((t, float(log_m(np.median([0.5 * (good0[x][0] + good0[x][1]) for x in cols])))))
    write_csv(HERE / "top_curve.csv",
              ["thickness_fraction", "log10_mass_kg_chart", "log10_mass_kg_PF_eq28", "log10_mass_kg_PF_eq26_tanh"],
              [[f"{t:g}", "" if v is None else f"{v:.3f}", f"{math.log10(pf_eq28_kg(t)):.3f}",
                f"{math.log10(tanh_profile_kg(t)):.3f}"] for t, v in top])
    gx = np.array(sorted(good0))
    glx = log_x(gx)
    glm = log_m(np.array([0.5 * (good0[x][0] + good0[x][1]) for x in gx]))
    slopes = []
    for name, lo, hi in segs:
        sel = (glx >= lo) & (glx < hi)
        if sel.sum() >= 10:
            slopes.append((name, int(sel.sum()), float(np.polyfit(glx[sel], glm[sel], 1)[0])))

    # two-term form A/x + B/x^2 fitted to the thin-wall part (x <= 0.2) of the chart's curve
    thin = glx <= math.log10(0.2)

    def two_term(lx, la, lb):
        return np.log10(10.0 ** (la - lx) + 10.0 ** (lb - 2.0 * lx))

    (la, lb), _ = optimize.curve_fit(two_term, glx[thin], glm[thin], p0=(20.0, 18.0))
    fit_res = glm[thin] - two_term(glx[thin], la, lb)
    # thin-wall coefficient of the standard total for the tanh wall: (c^2/G) (v/c)^2 R^2 sigma / 36, sigma = 2/(x R)
    la_std = math.log10(C2_OVER_G * V_OVER_C ** 2 * 2.0 * RADIUS_M / 36.0)

    # ---- where the abscissae sit: 1/x of the single markers, reduced to one decade
    recip = []
    for k in range(6):
        for b in singles[k]:
            u = 10.0 ** (-float(log_x(b["x"])))
            u /= 10.0 ** math.floor(math.log10(u / 0.045))      # into 0.045 .. 0.45
            recip.append(u)
    recip.sort()
    clusters: list[list[float]] = []
    for u in recip:
        if clusters and u - clusters[-1][-1] < 0.004:
            clusters[-1].append(u)
        else:
            clusters.append([u])
    clusters = [c for c in clusters if len(c) >= 5]

    # ---- measured colours
    colours = []
    for k in range(6):
        px = img[cls == k]
        colours.append(tuple(int(v) for v in np.median(px, axis=0)) if px.size else (0, 0, 0))

    # ---- RESULTS.md
    L: list[str] = []
    L.append("# Slide 16 of White's 2013 deck, digitised: results")
    L.append("")
    L.append("Generated by `digitise.py`; do not edit by hand. Every number below is computed by that script from")
    L.append("the image on page 16 of the deck; the method and the commands are in `README.md`.")
    L.append("")
    L.append("## 1. Input and calibration")
    L.append("")
    L.append(f"- Deck PDF SHA-256 `{sha}`; page {PAGE}; embedded image {EXPECT_SIZE[0]} x {EXPECT_SIZE[1]} px.")
    L.append(f"- Decoded with PyMuPDF {pymupdf.VersionBind}; NumPy {np.__version__}; SciPy {scipy.__version__}.")
    L.append(f"- Vertical axis: 15 labelled grid lines, 1e28 to 1e0 kg; {abs(by):.3f} px per decade; residuals of the")
    L.append(f"  straight-line fit at most {np.abs(cal['res_y']).max():.2f} px (rms {cal['res_y'].std():.2f} px), that is")
    L.append(f"  {np.abs(cal['res_y']).max() / abs(by):.3f} decade at most.")
    L.append(f"- Horizontal axis: 47 grid lines, 1e-5 to 2; {bx:.3f} px per decade; residuals at most")
    L.append(f"  {np.abs(cal['res_x']).max():.2f} px (rms {cal['res_x'].std():.2f} px). The right border of the plot sits at 2")
    L.append(f"  (residual {cal['res_x'][-1]:+.2f} px), so the axis runs from 1e-5 to 2.")
    L.append("")
    L.append("## 2. Markers found")
    L.append("")
    L.append("| dU/dt (legend) | marker | reference colour | median colour found | box of a single marker's core (px) "
             "| single markers | clean columns | columns dropped by the gate |")
    L.append("|---|---|---|---|---|---|---|---|")
    for k, s in enumerate(SERIES):
        nb = next((b for b in blobs if b["series"] == k), None)
        box = f"{nb['w_nom']:.0f} x {nb['h_nom']:.0f}" if nb else "-"
        ncol = sum(1 for v in prof[k].values() if not v[3])
        L.append(f"| {s[0]} | {s[1]}, {s[2]} | {s[3]} | {colours[k]} | {box} | {len(singles[k])} | {ncol} | "
                 f"{tracks[k][2]} |")
    L.append("")
    L.append("## 3. How far each curve lies below the dU/dt = 0 curve")
    L.append("")
    L.append("Decades (log10 of the mass ratio), over the whole horizontal range. Method A pairs single markers at the")
    L.append("same abscissa; method B compares the midpoints of the two curves in every pixel column that is clean in")
    L.append("both. `sd` is the scatter of the individual differences. Here b = (dU/dt)/c.")
    L.append("")
    hnames = list(hypotheses(0.1))
    L.append("| dU/dt | A: n | A: median | A: mean | A: sd | B: n | B: median | B: mean | B: sd | "
             + " | ".join(f"rule {h}" for h in hnames) + " |")
    L.append("|---|---|---|---|---|---|---|---|---|" + "---|" * len(hnames))
    for k in range(1, 6):
        a = summary.get((k, "A markers"), (0, float("nan"), float("nan"), float("nan")))
        b = summary.get((k, "B columns"), (0, float("nan"), float("nan"), float("nan")))
        hyp = hypotheses(SERIES[k][4])
        L.append(f"| {names[k]} | {a[0]} | {a[1]:.3f} | {a[2]:.3f} | {a[3]:.3f} | {b[0]} | {b[1]:.3f} | {b[2]:.3f} | "
                 f"{b[3]:.3f} | " + " | ".join(f"{hyp[h]:.3f}" for h in hnames) + " |")
    L.append("")
    L.append("The exponent n for which (1 - b^2)^n reproduces each measured offset:")
    L.append("")
    L.append("| dU/dt | log10(1 - b^2) | n from A (mean) | n from B (mean) |")
    L.append("|---|---|---|---|")
    n_a, n_b = [], []
    for k in range(1, 6):
        base = hypotheses(SERIES[k][4])["(1-b^2)"]
        a = summary.get((k, "A markers"))
        b = summary.get((k, "B columns"))
        na = a[2] / base if a else float("nan")
        nb_ = b[2] / base if b else float("nan")
        n_a.append(na)
        n_b.append(nb_)
        L.append(f"| {names[k]} | {base:.4f} | {na:.4f} | {nb_:.4f} |")
    L.append("")
    L.append(f"Mean exponent over the five curves: {np.nanmean(n_a):.4f} (A), {np.nanmean(n_b):.4f} (B).")
    L.append("")
    L.append("Offsets by decade of the horizontal axis (method B, mean, decades): a constant row means the lower")
    L.append("curve is the top curve times one number.")
    L.append("")
    L.append("| dU/dt | " + " | ".join(name for name, _, _ in segs[1:]) + " |")
    L.append("|---|" + "---|" * (len(segs) - 1))
    for k in range(1, 6):
        cells = []
        for name, _, _ in segs[1:]:
            hit = [r for r in off_rows if r[0] == names[k] and r[1] == "B columns" and r[2] == name]
            cells.append(f"{hit[0][8]} ({hit[0][3]})" if hit else "-")
        L.append(f"| {names[k]} | " + " | ".join(cells) + " |")
    L.append("")
    L.append("(number of columns in brackets)")
    L.append("")
    L.append("## 4. The dU/dt = 0 curve")
    L.append("")
    L.append("Chart values from method B (median midpoint of the clean columns within 4 px of the abscissa; `covered`")
    L.append("where the curve is under something drawn over it). The next two columns are the standard total for the")
    L.append(f"parameters in the chart's title (radius {RADIUS_M:g} m, speed {V_OVER_C:g} c): Pfenning and Ford 1997 eq. 28")
    L.append("(piecewise-linear wall of thickness x R), and their eq. 26 integrated numerically for Alcubierre's tanh")
    L.append("shape function with sigma = 2 / (x R), which is their eq. 5 for a thin wall.")
    L.append("")
    L.append("| thickness fraction x | chart, log10 kg | eq. 28, log10 kg | eq. 26 tanh, log10 kg | eq. 26 tanh minus chart |")
    L.append("|---|---|---|---|---|")
    for t, v in top:
        e28 = math.log10(pf_eq28_kg(t))
        e26 = math.log10(tanh_profile_kg(t))
        L.append(f"| {t:g} | {'covered' if v is None else f'{v:.2f}'} | {e28:.2f} | {e26:.2f} | "
                 f"{'-' if v is None else f'{e26 - v:.2f}'} |")
    L.append("")
    L.append(f"For comparison, log10 of the speed of light in m/s is {math.log10(C_SI):.3f}.")
    L.append("")
    L.append("Slope d log10(mass) / d log10(x) of the chart's curve, least squares over clean columns:")
    L.append("")
    L.append("| range of x | columns | slope |")
    L.append("|---|---|---|")
    for name, n, sl in slopes:
        L.append(f"| {name} | {n} | {sl:.3f} |")
    L.append("")
    L.append(f"Two-term form mass = A/x + B/x^2 fitted to the clean columns with x <= 0.2 ({int(thin.sum())} columns):")
    L.append(f"log10 A = {la:.3f}, log10 B = {lb:.3f}, B/A = {10 ** (lb - la):.2e}; residuals rms {fit_res.std():.3f}, largest")
    L.append(f"{np.abs(fit_res).max():.3f} decade. The thin-wall coefficient of the standard total for the tanh wall,")
    L.append(f"(c^2/G) (v/c)^2 (2 R / 36), has log10 = {la_std:.3f}: {la_std - la:.3f} decades above A.")

    def fitted(xv: float) -> tuple[float, float]:
        """log10 of the fitted mass at xv, and the share of the B/x^2 term in it."""
        t1, t2 = 10.0 ** la / xv, 10.0 ** lb / xv ** 2
        return math.log10(t1 + t2), t2 / (t1 + t2)

    f1, s1 = fitted(2e-5)
    f2, s2 = fitted(0.05)
    L.append(f"At x = 2e-5, where the slide's dot covers the first point, the fitted form gives log10 mass = {f1:.2f}, of")
    L.append(f"which the B/x^2 term is {100 * s1:.1f} %; at x = 0.05 that term is {100 * s2:.0f} % of the fitted mass.")
    L.append("")
    L.append("## 5. Where the points sit on the horizontal axis")
    L.append("")
    if clusters:
        means = [float(np.mean(c)) for c in clusters]
        d = np.diff(means)
        L.append("1/x of the single markers of all six curves, reduced to one decade, falls into these groups")
        L.append("(mean, number of markers): " + "; ".join(f"{m:.4f} ({len(c)})" for m, c in zip(means, clusters)) + ".")
        if d.size:
            L.append(f"Steps between neighbouring groups: mean {d.mean():.4f}, standard deviation {d.std():.4f}. The points are")
            L.append("evenly spaced in 1/x, and the same positions repeat in every decade.")
    L.append("")
    L.append("## 6. The two red dots the slide draws on the curves")
    L.append("")
    L.append("The slide joins a picture of Jupiter to the first point of the top curve and a picture of a Voyager probe")
    L.append("to the last point of the bottom curve, each with a red line ending in a round dot. Their centres (largest")
    L.append("inscribed circle), read on the axes calibrated above, against the masses the deck prints (slide 16:")
    L.append("\"Jupiter 1.9x10^27\"; slide 2: Voyager 1 \"0.722 t\"):")
    L.append("")
    L.append("| dot centre (px) | radius (px) | x at the centre | log10 mass (kg) | mass (kg) | deck's figure, log10 kg |")
    L.append("|---|---|---|---|---|---|")
    for dx, dy, rad in sorted(dots):
        lm = float(log_m(dy))
        ref = math.log10(JUPITER_KG) if lm > 15 else math.log10(VOYAGER_KG)
        L.append(f"| {dx:.1f}, {dy:.1f} | {rad:.1f} | {10 ** float(log_x(dx)):.3g} | {lm:.3f} | {10 ** lm:.3g} | {ref:.3f} |")
    L.append("")
    if singles[0]:
        end = singles[0][-1]
        ex, em = 10 ** float(log_x(end["x"])), float(log_m(end["y"]))
        rule = hypotheses(SERIES[5][4])["(1-b^2)^2"]
        L.append(f"The last point of the top curve is a single marker at x = {ex:.2f}, log10 mass = {em:.2f}. The last point of")
        L.append("the bottom curve is under the dot; the top curve's value with the offset of section 3 for the rule")
        L.append(f"(1-b^2)^2, {rule:.3f}, puts it at log10 mass = {em + rule:.2f}, that is {10 ** (em + rule):.0f} kg.")
    L.append("")
    with open(HERE / "RESULTS.md", "w", newline="\n", encoding="utf-8") as fh:
        fh.write("\n".join(L))

    # ---- console summary
    print(f"calibration: {abs(by):.3f} px/decade vertical (max residual {np.abs(cal['res_y']).max():.2f} px), "
          f"{bx:.3f} px/decade horizontal (max residual {np.abs(cal['res_x']).max():.2f} px)")
    for k in range(6):
        nb = next((b for b in blobs if b["series"] == k), None)
        print(f"{names[k]:>14}: {len(singles[k]):3d} single markers, box {nb['w_nom']:.0f} x {nb['h_nom']:.0f}, "
              f"{sum(1 for v in prof[k].values() if not v[3]):4d} clean columns, {tracks[k][2]:2d} dropped, "
              f"colour {colours[k]}")
    for k in range(1, 6):
        a = summary.get((k, "A markers"))
        b = summary.get((k, "B columns"))
        hyp = hypotheses(SERIES[k][4])
        print(f"{names[k]:>14}: A {a[2]:8.3f} +- {a[3]:.3f} (n={a[0]})  B {b[2]:8.3f} +- {b[3]:.3f} (n={b[0]})  "
              f"(1-b^2)^2 {hyp['(1-b^2)^2']:8.3f}  (1-b^2) {hyp['(1-b^2)']:8.3f}  (1-b)^2 {hyp['(1-b)^2']:8.3f}")
    for dx, dy, rad in sorted(dots):
        print(f"dot at ({dx:.1f}, {dy:.1f}) r={rad:.1f}: x = {10 ** float(log_x(dx)):.3g}, "
              f"log10 M = {float(log_m(dy)):.3f}")
    print(f"top curve, x <= 0.2: log10 A = {la:.3f}, log10 B = {lb:.3f}, B/A = {10 ** (lb - la):.2e}, "
          f"rms {fit_res.std():.3f}; standard thin-wall coefficient {la_std:.3f}")
    print("wrote calibration.csv, markers.csv, columns.csv, offsets.csv, top_curve.csv, RESULTS.md")


if __name__ == "__main__":
    main()
