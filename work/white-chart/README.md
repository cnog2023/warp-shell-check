# work/white-chart: the chart on slide 16 of White's 2013 deck, digitised

Question (Carlos, 18 December 2026, left open in `work/notes/13-flattened-shell.md` §4): the chart behind
the "Jupiter to Voyager" figure draws six curves of "Total exotic mass (kg)" for six values of a "Bulk
Velocity, dU/dt", and the deck gives no formula for how that velocity enters the mass. Is each curve the
top one divided by gamma^4, that is, multiplied by (1 - (dU/dt)^2/c^2)^2? Write-up:
`work/notes/18-white-chart-reading.md`; numbers: `RESULTS.md`.

| File | What |
|---|---|
| `digitise.py` | Reads the image on page 16 of the deck, calibrates both logarithmic axes on the chart's own grid lines, finds the markers of the six curves by colour, measures how far each curve lies below the top one by two methods, tabulates the top curve against the standard total energy, and writes every file below |
| `RESULTS.md` | Generated. Calibration, markers found, offsets against five candidate rules, the top curve, where the points sit, the two red dots |
| `calibration.csv` | Every grid line used: axis value, pixel found, pixel of the straight-line fit, residual |
| `markers.csv` | Method A: the centre of every single marker, in pixels and in axis units |
| `columns.csv` | Method B: the midpoint of each curve per pixel column, binned to 8 px |
| `offsets.csv` | Offset below the top curve for each curve, method and decade of the horizontal axis, with the candidate rules |
| `top_curve.csv` | The dU/dt = 0 curve at round abscissae, with Pfenning and Ford 1997 eq. 28 and eq. 26 |
| `plot_chart.py` | Draws the figure from `columns.csv`: the six curves as measured with the top one moved down by (1 - (dU/dt)^2/c^2)^2 over each lower one, and the top curve against the standard total |
| `chart_measured.png` | The figure, used in the wiki (Findings, section 16) |

Nothing of the slide is copied here: the outputs are measured coordinates, tables made from them, and a
figure drawn from them.

## Reproduce

From the repository root:

    .venv/Scripts/python.exe tools/fetch_sources.py
    .venv/Scripts/python.exe -I work/white-chart/digitise.py
    .venv/Scripts/python.exe -I work/white-chart/plot_chart.py

The first line is needed only if the deck is not yet in `sources/papers/` (it is one of the `PDFS` of the
fetch script; it skips what is already there). The second takes about 15 seconds, needs PyMuPDF, NumPy
and SciPy from `.venv`, and rewrites the six output files; two runs give identical files. `-I` because the
input is a downloaded file. `RESULTS.md` records the SHA-256 of the deck and the library versions. The
third line needs Matplotlib as well, reads `columns.csv`, takes the standard total from `digitise.py`
and rewrites `chart_measured.png`; it prints the mean distance between the standard total and the top
curve for thickness fractions from 0.05 to 1, 8.49 decades.

## Method

1. **Image.** Page 16 of the deck is a single embedded JPEG of 2420 x 1870 px with an OCR text layer;
   there are no vector curves to read. It is decoded once with PyMuPDF.
2. **Axes.** Grid lines are found as rows and columns that are grey over more than 60 % of the plot's
   extent: 15 horizontal ones, the labelled values 1.00E+28 to 1.00E+00 every two decades, and 47 vertical
   ones, 1 to 9 times each decade from 1.00E-05 to 1.00E+00 plus the right border, which falls where 2
   would be. A straight line pixel = a + b log10(value) is fitted to each set; the residuals are in
   `calibration.csv` (at most 1.3 px vertically, 1.6 px horizontally; one pixel is 0.022 decade of mass).
3. **Curves.** A pixel belongs to a curve if its colour is within an RGB distance of 36 of that curve's
   marker colour, the six default colours of an Excel 2007 chart, which the script confirms by printing the
   median colour found. The legend assigns the colours: red square 0c, green triangle 0.9c, purple cross
   0.999c, aqua star 0.99999c, orange circle 0.9999999c, blue diamond 0.999999999c.
4. **What is drawn over the chart.** Bright-red boxes, lines and dots cover parts of the curves; their
   pixels, grown by 3 px, are removed, and a marker or column touching them is not used. Left of pixel 470
   a dark-red arrow of nearly the top curve's colour is excluded, and below pixel row 1579 the blue
   arrowheads and ring pictures. The first point of the top curve and the last of the bottom curve are
   under the two red dots and are not measured directly.
5. **Method A, single markers.** Connected blobs of one colour whose box is within 2 px of the usual
   single-marker box are kept (16 to 39 per curve); the centre of the box is the point. Markers of two
   curves within 2 px in the horizontal are the same abscissa, and their vertical distance is one
   measurement of the offset.
6. **Method B, columns.** In every pixel column the top and bottom pixel of a curve are found and their
   midpoint taken; this also uses the stretches where markers overlap into a band. The offset is the
   difference of midpoints in every column that is clean in both curves (687 to 861 columns).
7. **The gate.** Letters of the chart's captions leave a few pixels of a curve's colour far from it. Each
   curve's track is the running median, over 81 columns, of the largest group of its pixels per column;
   groups and blobs farther than 12 px (0.26 decade) from their own curve's track are dropped. The track is
   the curve's own, so no assumption about the spacing enters.
8. **Candidate rules.** With b = (dU/dt)/c: (1 - b^2)^2, (1 - b^2), (1 - b^2)^(1/2), (1 - b)^2, (1 - b),
   and the exponent n for which (1 - b^2)^n reproduces each measured offset.
9. **The top curve.** Its values at round abscissae and its slope per decade; the two-term form
   A/x + B/x^2 fitted for x <= 0.2; and, for the parameters in the chart's title (10 m diameter, 10 c), the
   standard total of the Alcubierre energy density in two forms: Pfenning and Ford 1997 eq. 28 in closed
   form for a wall of thickness x R, and their eq. 26 by quadrature for Alcubierre's tanh shape function
   with sigma = 2 / (x R). The two forms differ by the shape of the wall, 0.18 decade for thin walls.
   A check of the normalisation against the paper's own example: for a radius of 100 m and a wall of
   1 m, eq. 28 with c^2/G = 1.3466e27 kg/m gives 1.12e30 kg per unit of (v/c)^2, 0.56 solar masses; the
   paper says "on the order of a quarter of a solar mass"
   (`sources/papers-text/1997_pfenning_ford_unphysical_nature_of_warp_drive_gr-qc_9702026.txt` l. 408-413).
10. **The dots.** The centres of the two round red dots the slide puts on the first and last points
    (largest inscribed circle of the red) are read on the calibrated axes and compared with the masses the
    deck itself prints for Jupiter and Voyager 1: a check of the vertical scale that does not use the
    grid.

## What the two methods share, and what limits the accuracy

Methods A and B share the decoded image, the axis calibration, the colour test and the gate. They differ
in what is taken as the centre of a marker and in which parts of a curve they use: A a few isolated
markers, B every column including the overlapping stretches. The scatter of single differences is 0.013 to
0.025 decade in A and 0.015 to 0.022 in B. The marker shapes matter at the level of a pixel: the green
triangle's coloured core sits lower than its centre, and the 0.9c curve reads 0.015 (A) to 0.03 (B)
decade below the rule that fits the other four to 0.01. The grid-line fit could be off by
its residual, 0.03 decade at most, and the upper dot reads 0.02 decade below the mass the slide prints
for it.

The comparison with the standard total (step 9) rests on a reading of the horizontal axis, labelled
"Shell Thickness Fraction (2*R/S)" on the slide, as wall thickness over radius, x = 2 / (R sigma). The
slide's note "no flat space left in bubble" at x = 2, the flattening of the curve there, and the even
spacing of the points in 1/x support it; the deck does not define S.
