# Note 18: White's 2013 chart digitised, and the three papers behind it

18 December 2026. Request from Carlos, in his words: "go for the read of the white 2013 chart", the item
left open since note 13: read White 2003, White and Davis 2006 and Chung and Freese 2000, and digitise the
chart on slide 16 of White's 2013 deck "to confirm the division-by-γ⁴ reading". Text files are in
`sources/papers-text/`; "l. N" is a line of the named file; the equations of the 2006 paper and the slides
were read from rendered pages and are cited by printed page or slide. Every number about the chart comes
from `work/white-chart/RESULTS.md` ("R §N" below), which `work/white-chart/digitise.py` regenerates.
Judgements are marked **[mine]**.

| Source | How we hold it | Read |
|---|---|---|
| White, "A Discussion of Space-Time Metric Engineering", Gen. Relativ. Gravit. 35, 2025-2033 (2003) | Closed access: the publisher sells the PDF for 39,95 € (`sources/web/springer_white_2003_metric_engineering_abstract.md` l. 52); OpenAlex and Semantic Scholar listed no open copy on 18 Dec 2026; not on NTRS. The publisher's page is stored: abstract l. 38, references l. 76-84, affiliation l. 86 | **Abstract and reference list only. The paper itself was not read.** |
| White and Davis, "The Alcubierre Warp Drive in Higher Dimensional Spacetime", STAIF 2006, AIP Conf. Proc. 813, pp. 1382-1389 | The publisher's copy is closed; the co-author's institute hosts the paper, added to `PDFS` in `tools/fetch_sources.py`; `2006_white_davis_alcubierre_warp_drive_higher_dimensional_spacetime_staif` | All eight pages |
| Chung and Freese, "Can Geodesics in Extra Dimensions Solve the Cosmological Horizon Problem?", Phys. Rev. D 62, 063513 (2000), arXiv:hep-ph/9910235 | Manifest row; `2000_chung_freese_geodesics_extra_dimensions_horizon_problem_hep-ph_9910235` | All |
| White, "Warp Field Mechanics 102: Energy Optimization" (2013), NTRS 20130011213 | Held since note 13 | Slides 9, 12 and 14 re-read from rendered pages; slide 16 measured in `work/white-chart/` |

## 1. The answer for Carlos

**The reading is confirmed.** On the chart, every lower curve is the top curve multiplied by
(1 − (dU/dt)²/c²)², which is the same as dividing by γ⁴ with γ = 1/√(1 − (dU/dt)²/c²). Measured two ways
on the slide's image, the five lower curves lie 1.46, 5.40, 9.39, 13.39 and 17.39 decades (powers of ten)
below the top one; the rule gives 1.44, 5.40, 9.40, 13.40 and 17.40. Four curves agree within 0.01 decade
and the fifth within 0.03, at every wall thickness. The other rules tried miss by half a decade or more
(§2 and R §3).

**Where the factor comes from [mine].** Slide 12 gives the speed at which a light ray advances along our
three dimensions when it also moves into the extra one, dX/dt = (c e^(kU)/a(t)) √(1 − (dU/dt)²/c²). Slide
14 sets U = 0, lets dU/dt approach c so that dX/dt goes to zero, and says this "Reduces stiffness of
spacetime!"; slide 9 had called the stiffness c⁴/8πG. Put the slowed speed (at U = 0, a = 1) in place of
c in c⁴/8πG and it falls by exactly (1 − (dU/dt)²/c²)², the factor measured. The deck does not write this step down, and I
found no other route to the measured spacing.

**None of the three papers supplies that step** (§4). Chung and Freese is a cosmology paper about signals
taking a shortcut through an extra dimension in the early universe; it says nothing about warp bubbles or
about the energy needed to curve space. White and Davis 2006 draws "a parallel" between the two metrics,
uses the opposite limit (far from our brane light advances faster, not slower), and contains no formula in
which dU/dt enters an energy or a mass. White 2003, by its abstract and its four references, is about the
"boost" and cites nothing on extra dimensions; its full text is behind a paywall and was not read.

**Scale.** "Jupiter to Voyager" is 24.4 decades by the masses the deck prints, 1.9e27 kg and 722 kg
(slides 16 and 2). The chart's own end points are 24.6 decades apart: 7.2 are the top curve falling as the
wall goes from thinnest to thickest, and 17.4 are the factor above at dU/dt = 0.999999999c (R §3, §4, §6).

**The top curve is not the textbook curve either (§3) [mine].** For thick walls it has the shape of the
standard total energy of the Alcubierre bubble but lies 8.5 decades, a factor of about 3e8, below it for
the parameters in the chart's title. For thin walls it rises as one over the thickness squared where the
standard total rises as one over the thickness; the "Jupiter" value at the thin end is almost entirely that
extra term. The deck gives no formula for the curve, so I can report the difference but not its cause.

**My judgement [mine].** The 17 decades rest on one substitution, the speed at which a light ray advances
along our space put in place of the constant c in the coupling between matter and curvature, which the deck
does not state and none of its sources derives. In Chung and Freese's model that speed is zero on the legs
where the signal travels straight out of our brane and straight back; it says where the ray is going, not
how hard space is to bend. Their shortcut also needs a second brane, they report finding no continuous
path that returns beyond the ordinary horizon, and they require that it "must not be accessible today"
(§4.1). The deck presents the scenario as something still to be established: "How can this scenario be
physically established?" (slide 14). I would not use any number from the five lower curves, and I would quote the top curve only
with the two differences of §3 attached.

**For our shell nothing changes.** The chart concerns the negative energy of the Alcubierre bubble; note 13
§4 "Relevance" stands. This reading changes nothing in `REPORT.md`, `CLAIMS.md` or the wiki.

## 2. The chart, measured (`work/white-chart/`)

Page 16 of the deck is one raster image of 2420 x 1870 px. Both axes are calibrated on the chart's own
grid lines: 45.352 px per decade of mass with residuals of at most 1.28 px (0.028 decade), 271.685 px per
decade of thickness fraction with at most 1.64 px (R §1). The six curves are told apart by marker colour;
the legend gives dU/dt = 0c, 0.9c, 0.999c, 0.99999c, 0.9999999c, 0.999999999c. Method A pairs isolated
markers of two curves at the same abscissa; method B compares the two curves' midpoints in every pixel
column clear of the red annotations. Offsets below the dU/dt = 0 curve, in decades, mean ± scatter of the
single differences, with the number of pairs or columns (R §3), against three rules with b = (dU/dt)/c:

| dU/dt | A: markers | B: columns | (1 − b²)² | (1 − b²) | (1 − b)² |
|---|---|---|---|---|---|
| 0.9c | −1.457 ± 0.013 (21) | −1.473 ± 0.022 (857) | −1.442 | −0.721 | −2.000 |
| 0.999c | −5.395 ± 0.025 (9) | −5.397 ± 0.020 (699) | −5.398 | −2.699 | −6.000 |
| 0.99999c | −9.392 ± 0.014 (26) | −9.395 ± 0.018 (693) | −9.398 | −4.699 | −10.000 |
| 0.9999999c | −13.389 ± 0.014 (18) | −13.395 ± 0.015 (861) | −13.398 | −6.699 | −14.000 |
| 0.999999999c | −17.393 ± 0.016 (18) | −17.395 ± 0.017 (687) | −17.398 | −8.699 | −18.000 |

- The exponent n for which (1 − b²)^n reproduces each offset is 1.9986 to 1.9997 for the four lower curves
  by both methods, and 2.02 (A) and 2.04 (B) for the 0.9c curve (R §3). That curve's markers are triangles,
  whose coloured core sits below their centre; its 0.015 to 0.03 decade is 0.7 to 1.4 px.
- The offset is the same along the whole axis: by decade of thickness fraction, method B varies by at most
  0.011 decade on any curve (R §3, last table). Each lower curve is the top curve times one number.
- Check of the vertical scale without the grid: the slide draws a red dot on the first point of the top
  curve, joined to a picture of Jupiter, and one on the last point of the bottom curve, joined to a picture
  of a Voyager probe. The upper dot's centre reads 1.81e27 kg at thickness fraction 2.0e-5; the slide
  prints "Jupiter 1.9x10^27". The lower dot's centre reads 613 kg; the deck gives Voyager 1 as "0.722 t"
  (slide 2). The bottom curve's last point is under that dot; the top curve's last point, 1.2e20 kg at
  thickness fraction 1.93, with the factor for 0.999999999c puts it at 479 kg (R §6).
- What the two methods share is the decoded image, the calibration, the colour test and a gate that drops
  pixels more than 12 px from a curve's own running median (letters of the captions); they differ in what
  is taken as a marker's centre and in which stretches of the curves they use (`work/white-chart/README.md`).

## 3. The top curve, dU/dt = 0 [mine throughout]

The horizontal axis is labelled "Shell Thickness Fraction (2*R/S)" and runs from 1e-5 to 2, where the
slide notes "no flat space left in bubble"; the deck does not define S. I read it as wall thickness over
radius, x = 2/(Rσ) with σ the parameter of Alcubierre's shape function, for three reasons: a wall centred
on the radius R with thickness 2R leaves no flat interior; the points are evenly spaced in 1/x (reduced to
one decade, 1/x of the isolated markers advances in steps of 0.0126 ± 0.0004, R §5), as they would be if
σ had been stepped evenly; and with that reading the curve flattens toward x = 2 as the standard total
does. The standard total is Pfenning and Ford's
(`1997_pfenning_ford_unphysical_nature_of_warp_drive_gr-qc_9702026.txt`): E = −(1/12) v_b² ∫ r² (df/dr)² dr
(their eq. 26, l. 375-376), which for a piecewise-linear wall of thickness Δ is −(1/12) v_b² (R²/Δ + Δ/12)
(eq. 28, l. 388-389), with Δ ≃ 2/σ for a thin tanh wall (eq. 5, l. 166-169). Evaluated for the title's
"10m diameter, v_apparent=10c" as R = 5 m, v_b = 10 c, in kg (R §4):

| x | chart, log10 kg | eq. 26, tanh wall, log10 kg | difference | slope of the chart's curve in this decade |
|---|---|---|---|---|
| 5e-5 | 26.51 | 32.87 | 6.37 | −1.99 (1e-5 to 1e-4) |
| 2e-4 | 25.31 | 32.27 | 6.96 | −2.00 (1e-4 to 1e-3) |
| 1e-3 | 23.94 | 31.57 | 7.64 | |
| 5e-3 | 22.71 | 30.87 | 8.16 | −1.61 (1e-3 to 1e-2) |
| 0.02 | 21.89 | 30.27 | 8.39 | |
| 0.05 | 21.41 | 29.87 | 8.46 | −1.18 (1e-2 to 1e-1) |
| 0.1 | 21.07 | 29.57 | 8.50 | |
| 0.2 | 20.78 | 29.27 | 8.49 | |
| 0.5 | 20.37 | 28.88 | 8.51 | −0.95 (1e-1 to 1) |
| 1 | 20.18 | 28.64 | 8.46 | −0.17 (1 to 2) |

- **Shape.** For x ≤ 0.2 the chart's curve is A/x + B/x² with log10 A = 20.045, log10 B = 17.891,
  B/A = 7.0e-3, residuals 0.026 decade rms and 0.098 at most (R §4). The standard total has only the 1/x
  term there. At x = 2e-5 the fitted form gives 10^27.29 kg, the "Jupiter" value, of which the B/x² term
  is 99.7 %; at x = 0.05 it is 12 %. Across the chart the top curve falls 7.2 decades (27.29 to 20.08,
  R §4 and §6) where the standard total falls 4.7 (33.27 to 28.58, `work/white-chart/top_curve.csv`).
- **Level.** From x = 0.05 to 1, where the B/x² term is small, the chart's curve follows the standard
  total at a constant 8.46 to 8.51 decades below it; the thin-wall coefficient A is 8.53 decades below
  the standard one (R §4). The piecewise-linear form, eq. 28, is another 0.18 decade higher. I could not
  reproduce this level from the title's parameters. The deck gives no formula and no value of the bubble
  speed that went in; White's 2011 paper gives no totals and mentions "a corresponding reduction in total
  energy when converted from geometric units (G=c=1) to SI units"
  (`2011_white_warp_field_mechanics_101_ntrs_20110015936.txt` l. 333-334). The difference is within about
  0.05 decade of log10 of c in m/s, 8.48; whether that is a coincidence, a convention, or a different
  input speed cannot be told from the slide.
- **Correction to note 13 §4.** I wrote there that the top curve's seven decades are "the E proportional
  to 1/w of the Alcubierre integral". They are not: 1/w over this range gives 4.7 decades, and the curve
  has a second term.

## 4. The three papers

### 4.1 Chung and Freese 2000 (`2000_chung_freese_geodesics_extra_dimensions_horizon_problem_hep-ph_9910235.txt`)

- **What it is.** "We demonstrate a non-inflationary solution to the cosmological horizon problem in
  scenarios in which our observable universe is confined to three spatial dimensions (a three-brane)
  embedded in a higher dimensional space. A signal traveling along an extra-dimensional null geodesic may
  leave our three-brane, travel into the extra dimensions, and subsequently return to a different place on
  our three-brane in a shorter time than the time a signal confined to our three-brane would take"
  (abstract, l. 43-50).
- **The metric.** ds² = dt² − [e^(−2ku) a²(t) dh² + du²], "with our observable brane located at u = 0"
  (eq. 3, l. 177-179).
- **The path.** Three patched legs (eqs 4-5, l. 184-190): "a signal originating on our observable 3-brane
  at u = 0 travels away from our brane on a path A perpendicular to the 3-brane. Once it arrives at u = L,
  it follows a trajectory B with constant u. Subsequently it returns to our brane via trajectory C, again
  perpendicular to our brane" (l. 198-202). The gain is all on leg B, at the second, "hidden sector" brane
  (l. 165, l. 250): h(1,2) = e^(kL) ∫ dt/a (eq. 8, l. 219), and "as long as kL ∼ ln(10⁵)" the 10⁵ patches
  of the surface of last scattering "can have all been in contact with one another" (l. 226-232). On legs
  A and C, where the signal moves along u at the speed of light, it does not advance along the brane at
  all (eqs 4-5: h constant).
- **Its own limits.** "However we have not found continuous paths which return to our brane at a point
  more distant than our naive 'horizon'" (l. 243-245). "In order for the apparent causality violation to be
  hidden today while still solving the horizon problem, the geodesic through the extra dimension must not
  be accessible today" (l. 470-473). "... we have a fine tuned solution" (l. 505-506).
- **Not in it.** The words warp, Alcubierre, stiff and oscillat- do not occur. "Energy" occurs for the
  cosmological energy density and its fluctuations and for the brane and bulk stress-energy that support
  the metric (l. 474-572); nowhere does a gravitational coupling depend on du/dt.

### 4.2 White and Davis 2006 (`2006_white_davis_alcubierre_warp_drive_higher_dimensional_spacetime_staif.txt`)

- **Aim.** "A parallel with the Chung-Freese spacetime metric is drawn to demonstrate that the spacetime
  expansion boost can be considered a 3 + 1 on-brane simplification for higher dimensional geometric
  effects" (abstract, l. 12-13); "That still leaves the negative energy issue to be more formally
  addressed. It is this issue that will be tackled in this paper by means of comparison with higher
  dimensional metrics and the canonical Alcubierre metric" (l. 37-39).
- **The boost.** γ = cosh[0.5 ln|1 − (v_s/c)² f²(r_s)|], attributed to White 2003 (eq. 4, p. 1384), and
  "the boost can be thought of as a scalar multiplier acting on an initial velocity (v_ini):
  v_s ≈ γ · v_ini" (p. 1384).
- **The parallel.** The Chung-Freese metric is written ds² = −c²dt² + (a²(t)/e^(2kU)) dX² + dU² (eq. 5,
  p. 1385) with k "assumed to be one (this choice is arbitrary)" (l. 224-225); its null rays obey
  dX/dt = (c e^(kU)/a(t)) √(1 − dU²/(c²dt²)) (eq. 6, p. 1386), and the paper comments on one limit only:
  "Note that for large off-brane bulk coordinates (U >> 1), dX/dt can be made to be arbitrarily large"
  (l. 253). Then: "Conceptually, perhaps we can thus state that the boost of a 3 + 1 spacetime model is a
  scalar correction factor for higher dimensional geometric effects here on the brane. Or more simply
  put: γ ≈ e^U" (eq. 7, l. 267-268, p. 1386).
- **Its energy argument** is thermodynamic, not from the field equations: for the "warp sphere" expanded
  at constant boost, dE = −p_s dV (eq. 8) gives ρ_s = −p_s (eq. 9, p. 1386), read as "ρ_s is positive and
  so p_s is negative" (l. 322), "the equation of state for the cosmological vacuum energy" (l. 325-326);
  "a toroidal positive energy density could yield a spherical negative pressure region ... The short
  answer is that is what the math predicts" (l. 355-358).
- **Experiment and conclusion.** A "modified Michelson-Morley Interferometer" with "a 1 cm diameter
  toroidal-ring of positive energy density", needing a boost "on the order of 1.0000001 to 1.0000002"
  (l. 362-368); "This led to the remarkable discovery that a spacecraft's spacetime expansion boost in the
  Alcubierre warp spacetime actually represents a movement of the spacecraft off our local brane"
  (l. 393-394).
- **Not in it.** The square root in eq. 6 is not discussed; the limit dU/dt → c at U = 0 is not taken;
  dU/dt enters no energy, mass or coupling; the words stiff and oscillat- do not occur. Of the three
  "Analogies to Alcubierre metric" that slide 12 of the 2013 deck attributes to this paper (γ ≈ e^U,
  φ ≈ U, dφ/dt ≈ dU/dt), only the first is in it.

### 4.3 White 2003, abstract only (`sources/web/springer_white_2003_metric_engineering_abstract.md`)

"It is shown that the underlying driving physical mechanism (at least in a mathematical sense) is not the
expansion/contraction of the space surrounding the spacecraft via the York Time T [2]. Rather, the driving
mechanism is a boost that serves as a multiplier of the ship's initial velocity. This effect can in
principle be likened to watching a movie in fast-forward" (l. 38). The reference list has four entries,
Alcubierre 1994, Ciufolini and Wheeler 1995, Pfenning and Ford 1997 and Rindler 2001 (l. 76-84): nothing
on extra dimensions. By these two things it is the source of the canonical form and of γ, as the 2006
paper says (eq. 4), and not of anything about the bulk. **[mine]** I do not expect the full text to bear
on the chart, but I have not read it and cannot say so from the text.

## 5. The chain as the deck presents it, and the step without a source

1. Slide 9: thicker walls lower the energy, "But space-time is really stiff: c⁴/8πG. Can we further
   reduce the energy required by reducing the stiffness? Maybe…but we need to engage higher dimensional
   models to do so" (`2013_white_warp_field_mechanics_102_energy_optimization_ntrs_20130011213.txt`
   l. 252-263).
2. Slides 11-12: the Chung-Freese metric and its null rays, with three remarks: "If U=0, dU/dt=0, then
   dX/dt=1c as expected", "If kU gets large, dX/dt>1 (hyperfast travel)", "If dU/dt=1, dX/dt=0 (light
   comes to a standstill)" (l. 322-329), and the analogies γ ≈ e^U, φ ≈ U, dφ/dt ≈ dU/dt (slide 12, image).
3. Slide 14: "Even though space-time is incredibly 'stiff', higher dimensional space-time model can be
   used to alleviate this using the following trick: dU/dt ⇒ 1, U = 0 ∴ dX/dt ⇒ 0", pointing to "Reduces
   stiffness of spacetime!"; "How can this scenario be physically established? dU/dt ≈ dφ/dt"; "if there
   needs to be large dU/dt with U=0, then there needs to be oscillation in dφ/dt so this will occur
   repeatedly" (l. 358-389 and the image). Slide 15: "Oscillate the bubble intensity" (l. 393).
4. Slide 16: the chart, whose curves are spaced as (1 − (dU/dt)²/c²)² (§2).

Between 3 and 4 the deck needs a rule turning "dX/dt ⇒ 0" into a number for the mass. The measured rule
is mass ∝ (dX/dt)⁴ at U = 0, a = 1. The deck does not state it, and §4 shows that neither paper it cites
for the higher-dimensional model contains it.

## 6. What stays open

- **White 2003 in full.** It can be bought from the publisher (39,95 €) or read through a library; that is
  Carlos's decision. From the abstract and references I expect no effect on §1 **[mine]**.
- **Where the top curve's second term and its level come from.** Only the author could say. Nothing is
  drafted and nothing is sent.
- **Not done:** no change to the wiki, `CLAIMS.md`, `PLAN.md` or `RESUME.md`. The index has the new rows
  (B6, C, D).

[Added later on 18 December 2026, at Carlos's word: the result is in the wiki, as Findings section 16 and
as a second side question on the page "What we are probing", where the October sentence about the chart
is corrected. One figure was drawn for it from the measured points, `work/white-chart/chart_measured.png`
(`plot_chart.py`); it shows the six curves with the rule over them and the top curve against the standard
total, whose mean distance for thickness fractions from 0.05 to 1 is 8.49 decades (printed by the
script).]
