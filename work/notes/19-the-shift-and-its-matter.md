# Note 19: the shift and its matter

17 to 18 December 2026. Carlos asked what to do next "to move space travel further" and left the
choice to me. This note takes the warp part of the Fuchs shell apart: what the matter of the wall has
to do to produce the shift, how much shift a better design could carry, and what a passenger gains
from it (register row C6, open since October). It also corrects three statements of our own.

Code and outputs: `work/shift-matter/` (commands in its `README.md`, tables in its `RESULTS.md`;
`logs/<script>.txt` is the printed output of each script and is what "log" means below). The paper:
Fuchs et al. 2024, `sources/papers-text/2024_fuchs_constant_velocity_physical_warp_drive_2405.02709.txt`
("l. N" is a line of that file; CC BY 4.0). The critique: Barzegar, Buchert and Vigneron 2026,
`sources/papers-text/2026_barzegar_buchert_vigneron_classification_demystification_2602.16495.txt`
("critique l. N"). Units G = c = 1 unless a unit is written; C is the compactness 2GM/(R2 c^2), rho0
the peak energy density of the shell, "the paper's point" is C = 1/3 with shift 0.02 (0.06 C).
Judgements are marked **[mine]**.

## 1. The answer for Carlos

- **Does this road lead to space travel? At constant velocity, no.** That is the only case the paper
  models and the only one we tested. There the shell's "warp" does not move anything: the shell with
  its shift is an object at rest (or in uniform motion, which is the same thing), its passengers sit
  still inside it and nothing arrives anywhere sooner. Light sent through it arrives later than
  through empty space, with the shift or without: about 47 nanoseconds later across 40 metres, and
  the shift changes that by 3.4 nanoseconds either way. A phase of acceleration is not modelled, by
  the paper or by us; our estimate of the scale (last point below) speaks against it **[mine]**.
- **What the shift is.** A dragging of space inside the cabin, produced by matter that flows inside
  the wall like a smoke ring: forward along the inner side, back along the outer side. For the
  paper's shift the flow moves the whole mass of the shell, 2.4 Jupiters, once around every two
  millionths of a second, at 0.39 of light speed forward and 0.27 back.
- **Matter at rest gives no shift at all.** This is exact for a body like this one (no horizon, a
  shift that dies out far away; the conditions are in section 4). The solid wall we were about to
  study can hold the shell up, but it cannot make it a warp shell.
- **No kind of matter we looked at does both jobs,** holding a hollow shell and carrying the flow. A
  solid at rest: no shift. A fluid: can flow, but we find no way for it to enclose an empty cabin
  that the axis of motion passes through. Where that axis meets the cabin's face the fluid stands
  still and has no pressure, and that point is the highest of the face in the body's own gravity,
  so the fluid beyond it has nothing to rest on; where that local argument does not reach, one over
  the whole body does (the highest point of the outside of a body lies higher than any point
  within it). This is
  derived for a perfect fluid in steady flow
  that is symmetric about the axis and does not rotate about it, at any speed of the flow. In
  Newtonian gravity the derivation is complete under its conditions. In general relativity it
  leaves one case open, a gas around an exactly flat and empty cabin in a very fast flow
  (Bernoulli's theorem and the maximum principle; added on 18 December, section 8, with the
  conditions and what is not covered). Particles in free fall: the best mixture of orbits we could
  find carries about a tenth of the flow, and less in a less compact shell. A frame with something
  pumped through it: the frame is pulled apart by the flow, and for graphene that allows about a
  micrometre per second.
- **A better design buys a factor of two to six, not the "orders of magnitude" the paper holds
  possible.** With the best possible shift profile the paper's shell carries 1.6 to 2.1 times more
  shift (checked on the full stress-energy). With the density free as well, the mass for the same
  shift and cabin could fall to about a sixth of the published one, and a factor 1.6 of that is
  margin the paper's design already has. The sixth is an estimate for weak gravity with the
  pressures of the static shell. Whatever the pressures, the dominant energy condition allows at
  most twice as much again: a twelfth to a thirteenth.
- **Three of our own statements were wrong and are corrected:** the test we used for "can a swarm of
  particles make this?" checked only half of what it should; the sentence about where the shell
  fails was off by a factor of two; and the "2.5 centimetres per second for graphene" left out the
  pull of the flow. It is about a micrometre per second.
- **On the dispute.** The paper is right that the shift cannot be removed by relabelling coordinates:
  it shows up in a measurable difference between the travel times of light along the shift and
  against it. We find that difference too: 6.84 nanoseconds for the paper's shift, against the 7.6
  the paper states, and 13.68 at the shift named in the caption of its table. We could not reproduce
  the 7.6. The critique is right that a spacetime of this kind contains no motion. Its statement
  that the Alcubierre metric cannot be brought to a time-independent form does not hold for a
  constant speed below that of light, which is the case the paper uses. And the observers that the
  paper's equation (8) follows are not at rest in the shell: they drift forward through the cabin at
  2.6 % of light speed and are inside the matter of the wall about a microsecond later.
- **The one thing the shift could be good for:** letting passengers fall along, weightless, while
  something else accelerates the shell. The paper says so itself in its discussion, and says there
  that the mass such a scheme needs "becomes quickly untenable". Known physics points the same way:
  the inside of an accelerated heavy shell is dragged along to some degree. The shell still needs
  ordinary thrust. What we add is a number **[mine]**: to drag the cabin by one metre per second, a
  fifth of Jupiter's mass must flow through the wall every second.

## 2. The claims, quoted and located

From the paper:

- P1, footnote 9 (l. 252), on the shift 0.02: "This is likely not an upper limit as optimizations
  could be considered."
- P2 (l. 255): the warp shell "has both positive and negative momentum density around
  r ≈ (R2 − R1)/2. This is indicative of a circulation pattern forming in the momentum flow of the
  shell."
- P3 (l. 297): "the shift vector distribution considered here is very conservative in terms of its
  magnitude since we keep the shell at a constant density. However, there are certainly ways to
  greatly improve this through optimizing the shift vector and energy density profiles to
  strategically place energy density where the momentum flux is highest."
- P4 (l. 306): "The metric construction process of smoothing can be replaced by a direct 1D
  optimization of the radial profiles for density, pressure, and shift vector, possibly reducing
  required mass by orders of magnitude."
- P5 (l. 132, 133): "The shell solution will be constructed in comoving coordinates in which the
  metric tensor does not depend on time."; "Performing the Lorentz transformation to the Alcubierre
  metric results in a shift vector that is zero at r_s ≫ R and a non-zero shift vector inside the
  passenger volume, as shown in Figure 2."
- P6 (l. 143, before eq. 8): "We will also let u_i = 0, just as we did for the case of Alcubierre
  metric, to consider possible solutions connected to some prior acceleration phase which maintained
  d u_i/dt = 0." Eq. (8) then gives the coordinate motion dx^i/dt = −β^i. (Index positions are lost
  in our text extraction; they are read here as the critique reads them, critique l. 1078.)
- P7 (l. 113): "if the warp drive is always at a constant velocity with its passengers having always
  existed comoving inside the warp drive, then no shift vector is needed since the passengers
  u i / u 0 = v s by definition."
- P8 (l. 266): the light-ray test sends "null geodesics through the center of the shell directed
  forward and backward along the direction of the shift vector" and records "the proper time δt for
  each photon to return as measured at the emitting points"; "the Warp Shell (from Section 4) has
  δt ≈ 7.6 ns and the Matter Shell (from Section 3) has δt = 0 ns." Footnote (l. 268): "Reference
  warp metrics are converted to a comoving frame using a Galilean transformation to their
  coordinates." Table 1 (l. 272): "Comparison of time delay between different warp models and the
  matter shell for v_warp = 0.04 c." The test is a closed loop: each beam returns to its emitter, and
  the caption of Figure 15 (l. 271) says "The return path of the two light beams can be anywhere
  outside of the shell."
- P9 (l. 270): "Since the photon travel time is a measurable quantity, the shift-vector modification
  of the shell metric cannot be reduced to a coordinate transformation."
- P10 (l. 298): the Shapiro delay "from B to A is still a delay compared to the propagation time in
  the corresponding flat region. This is in contrast to the Alcubierre metric, in which an advance is
  perceived."
- P11 (section 5.3, l. 301, 302): "a kind of rocket-like solution could be possible that cancels out
  the acceleration effects for passengers inside"; this "presents its own problems since the bubble
  likely requires large amounts of matter to cancel out acceleration inside, thus requiring an even
  larger ejection of mass to accelerate itself which becomes quickly untenable"; "conservation of
  the 4-momentum might be a key element"; "The key question in this regard is whether the 'spinning-up' of the warp drive results
  in the forward motion of the entire structure without the need for any energy ejection."
- P12 (l. 305): "the first constant velocity subluminal physical warp drive solution to date that is
  fully consistent with the geodesic transport properties of the Alcubierre metric. It provides
  geodesic transport of observers while also satisfying the NEC, WEC, DEC, and SEC."

From the critique (short quotes; the passages are longer):

- K1, Error 11 (ii) (critique l. 1064), which endorses a criticism made by Santiago et al.: if a warp
  model admits a global timelike Killing vector, the bubble is at rest for a static observer at
  infinity, "in other words there is no motion, let alone a superluminal one".
- K2, Error 11 (iii) (critique l. 1066), on Bobrick and Martire: the claim that the Alcubierre and
  Natário metrics admit a global timelike Killing vector "is clearly wrong".
- K3, Error 12 (critique l. 1073): Helmerich et al., sections 4.1 and 4.2, "made another wrong
  statement that the Alcubierre and Van Den Broeck metrics can be transformed to time-independent
  metrics, i.e., admitting global timelike Killing vector field", by a "Galilean transformation,"
  "hence dropping some time-derivatives in the calculation"; "Fuchs et al. [29] make the same mistake
  around which they build their central concept."
- K4, Error 13 (critique l. 1078 to 1082): the concept of a constant velocity warp drive "has no
  meaning as long as no distinction is made between" u_i and u^i; "the shift vector is a choice of
  coordinate system".

The statement of Helmerich et al. that K3 refers to
(`sources/papers-text/2024_helmerich_warpfactory_cqg_2404.03095.txt`, l. 276, 282): "To analyze the
metric, the commonly used Galilean transformation is applied"; "The metric being in a comoving frame
removes the necessity for time derivatives and reduces the computation required", with v_s = 0.1 c.

Our own earlier statements that this note tests are quoted in section 12.

## 3. A correction first: our swarm test checked half of the condition

Part 1 (`work/matrix/analyse_matrix.py`, function `type_and_swarm`) called a stress-energy
"swarm-realisable" when the matter has a rest frame and the sum of its principal pressures stays
below its energy density there (the trace condition). That is necessary and not sufficient. A sum of
particle streams, T^ab = Σ w p^a p^b with positive weights and causal momenta, exists if and only if
the trace condition holds **and** the matrix T^ab is positive semidefinite. Where the matter has a
rest frame, that means that the energy density and each of the three principal pressures is
non-negative: free particles push, they cannot pull. `flow_and_tension.py` applies the complete test
cell by cell to every exported case, once in the rest frame of the matter and once without asking
for one (the smallest eigenvalue of the matrix T^ab). The two agree to 0.02 % of the cells in every
case of the fine run and to 0.03 % in the coarse run (log `flow_and_tension_fine`,
`flow_cases_fine.csv`):

| C | shift / C | rest frame and trace (Part 1's test) | complete | most negative principal pressure |
|---|---|---|---|---|
| 1/3 | 0 (static shell) | 100 % of cells | 88.6 % | −0.0089 rho0 |
| 1/3 | 0.06 (the paper) | 100 % | 81.9 % | −0.056 rho0 |
| 1/3 | 0.09 | 100 % | 76.8 % | −0.33 rho0 |
| 1/3 | 0.10 | 99.2 % | 75.4 % | −0.40 rho0 |
| 1/100 | 0 | 100 % | 94.6 % | −0.0001 rho0 |
| 1/100 | 0.06 | 100 % | 60.8 % | −0.088 rho0 |

So Part 1's test does what our report said it does: it passes everywhere up to 0.09 C and starts to
fail at 0.10 C, in the same bracket as the null condition. What fails there is the rest frame, not
the trace: the cells that fail at 0.10 C are exactly the 456 in which the stress-energy has no rest
frame (0.8 % of the cells), and the same holds at the other three compactnesses. The trace
inequality itself, −T^a_a ≥ 0, which needs no rest frame, holds in every cell of every case up to
0.15 C; in the coarse run it first fails at shifts of 1.6 C and more, sixteen times the ceiling
(logs `flow_and_tension_fine` and `flow_and_tension_coarse`; column `trace_alone` of the two
files). The complete test fails long before, and already at zero shift: the static construction is under a slight tangential tension between 18.0 and
20.2 m (1D profiles, same log: −0.00886 rho0 at 19.08 m; this is the "slight tension" of
`work/shell/RESULTS.md` section 3, which we had measured and not connected). Consequences:

- The sentence in the report, that the construction's own stress state can be produced by a swarm
  "if and only if (P_r + 2 P_t)/rho < 1", is wrong as an "if". In the outer fifth of the wall no
  swarm produces it. Einstein's cluster of note 06 is unaffected: it is a different stress state on
  the same density, with no tension anywhere.
- "Swarm realisability" was not a third independent reading of the shift ceiling. What Part 1 saw
  fail at the ceiling was the existence of a rest frame, in the same bracket as the null condition.
  Two readings remain (WarpFactory's sampled check and the dense null check), and warpax's exact
  test of Part 2.
- With the shift on, the region that needs tension grows from 11 % of the cells to 18 % at the
  paper's point, and at low compactness to 39 %. Section 6 explains why.

## 4. What the shift requires: matter that circulates

**The law.** A stationary metric can be written ds^2 = −N^2 (dt − ω_i dx^i)^2 + h_ij dx^i dx^j.
Einstein's equations then give, exactly, the energy flux q^i that observers at rest in these
coordinates measure:

    q^i = −T^i_0 / N = −1/(16 π N^2) D_j ( N^3 f^ij ),      f = dω.

(`circulation.py`, docstring. The form is that of the problem to section 95 of Landau and Lifshitz,
*The Classical Theory of Fields*; I cite the book from memory, and the sign and normalisation used
here are fixed by the comparison with the solver below, not by the book.) For the paper's metric,
g_tx = −v S(r), with s = S/N^2 and to first order in v, in components along r and along the polar
angle θ measured from the direction of the shift:

    q_r = −(v / 8π) N s′ cos θ / (√B r),
    q_θ = +(v / 16π) sin θ / (N^2 √B r) · d/dr ( r N^3 s′ / √B ).

**Checked against WarpFactory** on the exported slices at shift 0.02 C, between 8 and 24 m (log
`circulation`, part 1): the root-mean-square difference is 1e-5 of the largest flux at each of the
four compactnesses (9.8e-6, 6.8e-6, 6.9e-6, 7.0e-6). Formula and solver are two implementations of
the same number.

**Two consequences, both exact.**

1. The flux has no divergence: it runs in closed loops. With Ψ(r, θ) = N^2 r^2 q_r(r) sin^2 θ as
   stream function (identity checked to 1e-13, log `figures`), the loops are the contours of Ψ:
   forward along the inner part of the wall, outward at the front, back along the outer part, inward
   at the rear. The flow turns at 15.3 m. The paper saw this (P2; its "r ≈ (R2 − R1)/2" is 5 m as
   written, and the turning radius is near the middle of the wall, (R1 + R2)/2 = 15 m). The law says
   it is not a feature of this shell but of any shift.
2. If the matter is at rest relative to the shell, q = 0 everywhere, then
   ∫ N^3 f^ij f_ij dV = 0 (multiply the law by ω_i and integrate by parts; the boundary term vanishes
   because the shift does), so f = 0: the shift is then a pure relabelling of time, t → t + χ, and
   has no measurable effect. **A shell whose matter does not flow has no shift.** The conditions:
   N > 0 everywhere, so no horizon and no ergoregion; a shift that dies out far away (ours is
   exactly zero beyond 21.6 m); a regular, simply connected space, so that f = 0 makes ω a gradient;
   and "at rest" in the sense that no energy flows relative to the shell, in the matter or in any
   other field.

**How much flows** (log `circulation`, parts 3 and 4), at the paper's point: 1.98e50 W, or
2.2e33 kg/s, crosses the plane at right angles to the motion going forward inside 15.3 m, and the
same amount comes back outside it; that is the shell's whole mass (4.57e27 kg in our replica) every
2.1 microseconds. The speed of the matter relative to the shell,
read from the timelike eigenvector of the solver's stress-energy: 0.39 c forward at 12.3 m and 0.27 c
back at 17.7 m. At the shift ceiling (0.09 C) it is 0.86 c forward. Figure: `circulation.png`.

## 5. The ceiling on the shift, from the law

The null energy condition at a point reads rho + p_n − 2 q·n ≥ 0 for every direction n. The flux is
proportional to the shift, so the largest shift a point allows is the minimum over n of
(rho + p_n) / (2 (q/v)·n), and the smallest value over the shell is the ceiling. From the 1D profiles
alone, against the threshold in the solver's own stress-energy (log `circulation`, part 2):

| C | predicted ceiling / C | solver / C | where |
|---|---|---|---|
| 1/3 | 0.0878 | 0.0911 | 12.3 m, at right angles to the motion |
| 1/10 | 0.0961 | 0.0970 | same |
| 1/30 | 0.0980 | 0.0983 | same |
| 1/100 | 0.0987 | 0.0988 | same |

This is the "tenth of the compactness" of Part 1, now derived instead of scanned: 0.0988 C in weak
field for the paper's profiles. It also corrects a sentence of ours. The shell fails where twice the
momentum density reaches the energy density plus the pressure along the flow, that is where the
momentum density reaches about **half** of the local energy density, not the energy density: 0.45
rho0 at the last passing shift and 0.50 rho0 at the first failing one, where the energy density is
0.89 rho0 (`flow_cases_fine.csv`, columns `max_j_rho0`, `T00_at_j`).

## 6. The pull along the flow, and what real materials allow

Take the stress-energy at a point of the wall along the direction of the flow: energy density rho,
momentum density j, and no stress along the flow beyond the static one (the paper's construction
keeps the static lapse and radial metric when it adds the shift, and those fix the stresses to first
order). In the frame in which the energy does not flow, the matter then has rest energy density
rho (1 + √(1 − x^2))/2 and a **tension** along the flow of rho (1 − √(1 − x^2))/2, with x = 2j/rho,
which in weak field is also the shift as a fraction of the ceiling. Their ratio,

    F(x) = (1 − √(1 − x^2)) / (1 + √(1 − x^2))  ≈  x^2 / 4,

is the "rope law": matter that streams at speed u and exerts no extra push on its surroundings must
be held together along its path by a tension rho u^2, like a rope running through a pulley. Measured
in the exported cases (log `strength_law`, part 1): at C = 1/100 the largest tension over rest energy
is 0.0086, 0.043, 0.072, 0.113, 0.171, 0.259, 0.415 at shifts of 0.02 to 0.09 C, within 0.018 of F(x)
at every one. The law is one of weak gravity: the tension is of second order in the shift and
competes with the static stresses, which are of the order of the compactness. At C = 1/3 the
measured tension is 0.46 to 0.70 of the law's from 0.04 C upward (0.072 at the paper's point,
against 0.155), because the static shell is already compressed along the flow, and slightly above
it at 0.02 C (0.0154 against 0.0133). Figure: `strength_law.png`.

A material that holds a tension of s times its own energy density therefore carries at most 2√s of
the ceiling. Together with the static requirement of Part 1, compactness below s/0.76:

    shift ≤ 2√s × 0.0988 × s / 0.76 = 0.26 s^1.5

(log `strength_law`, part 2; for a material as strong in tension as in compression, with the
reference ratios of strength to rho c^2 of `work/shell/RESULTS.md` section 6: steel 7e-13, carbon
fibre 4e-11, diamond 4e-10, graphene 6e-10). Steel: 5e-11 m/s. Carbon fibre: 2e-8 m/s. Diamond:
6e-7 m/s. Graphene: 1.1e-6 m/s. This replaces the report's 0.13 s and its 2.5 centimetres per second
for graphene (quoted in section 12), which counted the static stress only.

**[mine]** The tension belongs to the paper's ansatz, in which the static metric functions are kept
while the shift is added. A different solution, in which lapse and spatial metric respond to the flow
at second order, could let pressure gradients or gravity do part of the holding, the way the low
pressure in the core holds a vortex in a fluid. We have not built one. What the law does say: if a
solid frame is what keeps the circulating matter on its path, the frame needs this strength.
(Added on 18 December: with pressure and gravity alone, that is, with a perfect fluid, no steady
solution symmetric about the axis encloses an empty cabin that the axis crosses when the flow has
no swirl, apart from one case that section 8 leaves open. The argument turns on the two poles of
the cabin, not on the place where the tension of this section is largest. Section 8, with its
conditions.)

## 7. Can particles in free fall carry the circulation?

A swarm needs no strength, so it is the one matter model that could escape section 6. A swarm in a
stationary spacetime is a mixture of orbits, and its stress-energy is the same mixture of the orbits'
time averages. `swarm_orbits.py` asks how much of the required flow any mixture can supply without
putting more energy anywhere than the shell has there.

**Method.** The paper's metric with the shift on; a library of bound orbits that stay inside the
matter (4.2 to 25.8 m): pericentre and apocentre drawn uniformly, orientation random, plus a second
family near the orbits that close after one turn. Each orbit is followed for 60 km of its own time
(about two hundred turns: 5.6 to 7.4 per 2000 m for the eight orbits of the check below), and its
energy and energy flux are recorded as the observers at rest in the
shell measure them, on 16 × 8 bins in radius and polar angle, separately for the two halves of the
run. A linear programme then chooses the weights. Three measures, all with the mixture's energy below
the shell's in every bin, and with no condition at all on the pressures, which favours the swarm:

- *total*: the summed flow along the direction the required flux has at each point. Counts flow in
  places where hardly any is required.
- *supplied*: flow delivered where it is required, counted up to the required amount and no further;
  surplus is ignored, flow the wrong way is subtracted. The generous reading.
- *pattern*: one minus the distance between the mixture's flux and the required flux, bin by bin.
  The strict reading.

Each is given "in sample" (weights chosen and scored on the whole run) and "out of sample" (weights
chosen on one half of every orbit's history, scored on the other half). The true value for a given
library is expected to lie between the two: choosing among thousands of orbits also selects those
whose finite average happens to look good, which inflates the first number and deflates the second.
That is an expectation and not a bound, since the two halves of one orbit are not independent; the
readings do close in as the run lengthens (below).

**Why little is to be expected [mine].** In a static spherical field an orbit that does not close
is a rosette, and a rosette's average flow has no smoke-ring part. Only orbits that close after
exactly one turn carry one, and they exist only in the outer fringe of this shell (pericentres 18.8
to 21.7 m, log `swarm_orbits`); beyond 19.1 m only 5 % of the flow is required
(`swarm_orbits_bins.csv`). Everywhere else the flow has to
come from the way the shift itself bends the orbits, and that response is proportional to the shift
times the compactness: the swarm answers the shift with a fraction of the flow that would be needed
to produce it. Also exact: a swarm whose distribution depends only on the energy and on the angular
momentum about the axis of motion has no such flow at all, for any shift.

**Result at the paper's compactness and shift** (`swarm_orbits_summary.csv`, log `swarm_orbits`).
Share of the required flow in percent: in sample, and out of sample in brackets. "Kept" are the
orbits that stay inside the matter. The required flow corresponds to a mean speed of 0.121 c for all
the matter of the shell.

| Random orbits offered (kept) | total | supplied | pattern |
|---|---|---|---|
| 750 (731) | 7.7 (7.0) | 7.3 (7.0) | 5.2 (5.1) |
| 1,500 (1,456) | 8.5 (7.7) | 7.8 (7.3) | 5.6 (5.2) |
| 3,000 (2,916) | 8.9 (8.1) | 9.6 (9.0) | 7.2 (6.7) |
| 6,000 (5,841) | 11.1 (8.9) | 11.0 (9.8) | 8.4 (8.0) |
| 12,000 (11,668) | 12.6 (7.5) | 12.0 (6.9) | 8.7 (7.7) |
| 12,000 and 600 near the closed orbits (12,157) | 13.3 (6.9) | 12.6 (5.4) | 8.7 (7.7) |

**About a tenth.** With 12,000 orbits the two readings put the supplied share between 7 and 12 %
(between 5 and 13 % with the near-closed family included). For the first 3,000 orbits they nearly
meet, at 9.0 and 9.6 %, and for the same orbits followed twice as long they do, at 9.2 and 9.4 %
(below). A larger library can only do better than any part of it, so the out-of-sample reading of a
subset stands as a lower reading for the whole as well; the highest is 9.8 % (6,000 orbits). The
strict measure gives 7 to 9 %. The mixtures use 60 to 69 % of the shell's energy
(48 to 58 % for the pattern fit). The in-sample value still rises with the size of the library, by
about a point per doubling, and part of that is selection: with the shift off, where the true value
is zero for every orbit that does not close, the same procedure returns 2.0 % in sample and −3.1 %
out of sample at 12,000 orbits. A larger library would probably find somewhat more; nothing in these
numbers points to several times more.

**Controls** (random orbits only; 3,000 offered and 120,000 steps unless stated; with the shift off
the unit is the flow that the case's shift would require):

| Case | supplied, shift on | pattern, shift on | supplied, shift off | pattern, shift off |
|---|---|---|---|---|
| Main case: 12,000 orbits | 12.0 (6.9) | 8.7 (7.7) | 2.0 (−3.1) | 0.5 (−4.8) |
| Half the run: 60,000 steps | 10.4 (4.8) | 7.6 (5.4) | 0.9 (−1.8) | 0.3 (−1.4) |
| The first 3,000 of the main case | 9.6 (9.0) | 7.2 (6.7) | | |
| Twice the run: 240,000 steps | 9.4 (9.2) | 7.1 (7.0) | 0.4 (−0.8) | 0.1 (−0.6) |
| A second sample of orbits | 9.7 (4.9) | 7.2 (5.8) | 1.6 (−0.7) | 0.2 (−3.0) |
| Shift 0.02 C, a third of the paper's | 11.7 (9.2) | 6.7 (5.8) | 1.5 (−2.5) | 0.5 (−5.8) |
| Shift 0.09 C | 8.5 (8.3) | 6.4 (5.9) | 0.5 (−0.4) | 0.1 (−1.1) |
| Compactness 1/10 | 2.3 (2.1) | 1.8 (1.4) | 0.3 (−0.2) | 0.2 (−0.1) |
| Compactness 1/30 | 0.9 (0.7) | 0.6 (0.5) | 0.3 (0.1) | 0.2 (−0.1) |
| Compactness 1/100 | 0.3 (0.2) | 0.2 (0.1) | 0.1 (−0.1) | 0.1 (−0.1) |

- *Run length.* The same 3,000 orbits followed for 30, 60 and 120 km give 10.4 (4.8), 9.6 (9.0) and
  9.4 (9.2): the two readings close on 9.3 %. The gap between them is the noise of a finite average.
- *Another sample* gives the same upper reading, 9.7 %, and a lower one of 4.9 %: the lower reading
  scatters by several points from sample to sample at this run length.
- *Shift.* 11.7 (9.2), 9.6 (9.0) and 8.5 (8.3) at 0.02, 0.06 and 0.09 times the compactness: the
  share depends little on the shift, as a response proportional to the shift should, and falls
  slowly as the shift rises.
- *Compactness.* 9.6 (9.0), 2.3 (2.1), 0.9 (0.7) and 0.3 (0.2) at 1/3, 1/10, 1/30 and 1/100: the
  share is proportional to the compactness, about a quarter of it (0.28, 0.22, 0.24 and 0.25 from
  the mid values; at 1/100 the signal is twice the noise). This is the scaling expected above.
  **[mine]** If the proportion held all the way, a share of one would take a compactness near four,
  and a shell cannot reach one: free particles fall short by a factor that no choice of mass or
  size removes. That is an extrapolation of a law measured up to 1/3.
- *The orbits near the closed ones* raise the in-sample supplied share by 0 to 1.9 points (3.7 at
  the smallest shift) and lower the out-of-sample one in every case but one (the second sample, 5.0
  against 4.9; `work/shift-matter/RESULTS.md` section 8, all cases): no sign that they help.
- *Where.* 94 % of the required flow lies between 9.6 and 19.1 m. There the mixture delivers 0.4
  to 3.1 % of the required total per radial bin, out of sample; between 20.4 and 21.8 m, where next
  to nothing is required, it runs 4 % the wrong way (`swarm_orbits_bins.csv`).

Figure: `swarm_orbits.png`.

**Second implementation** (log `swarm_orbits_check`). The orbit integration (fixed-step Hamiltonian
form) was compared with warpax's geodesic integrator on eight orbits over 2000 m of proper time, six
to seven turns: the paths differ by at most 2.6e-6 m. The averaging was redone for 24 orbits in plain
NumPy on warpax's paths, from the four-dimensional definitions (the observer at rest in the shell,
the metric of that observer's rest space, volumes from determinants): the energy per bin agrees to
5e-9 and the flux per bin to 4e-4 of the largest entry, the size of the terms of second order in the
shift that the run's closed forms leave out. Each of the three linear programmes was solved a second
way through its dual, written out separately: the optima agree to 5e-8. One sensitivity came out of
this: the *total* measure needs the direction of the required flux at every point, and at the outer
edge, where that flux vanishes, the direction depends on how the profile is interpolated (10 % for
a test orbit that stays between 21.61 and 21.68 m). The *supplied* and *pattern* measures do not use
that direction. What has no second implementation is the experiment as a whole: the choice of
library, of bins and of run length.

## 8. Which matter could do both jobs? **[mine]**

- *An elastic solid at rest* (Le's shell, note 17) can hold the static shell. By section 4 it
  carries no shift. The elastic shell is therefore a model of the matter shell, not of the warp
  shell, however stable it turns out to be.
- *A perfect fluid* can circulate. Stationary relativistic stars with a circulation in the meridional
  plane have been computed (Birkl, Stergioulas and Müller 2011); they are filled balls. A fluid at
  rest cannot hold a hollow shell: at the free inner face the pressure is zero, and hydrostatic
  balance makes it fall from there outward, so it would have to be negative (`work/hollow-shell/`).
  A circulating one does not enclose an empty cabin on the axis either, under the conditions and
  with the one open case of the paragraphs after this list.
- *Free particles* can hold the static density (Einstein's cluster) but not the paper's stress state
  (section 3), and the best mixture of free orbits we found supplies about a tenth of the flow
  (section 7).
- *A frame with a circulating medium*: the frame carries the rope-law tension (section 6).

**A perfect fluid around an empty cabin: Bernoulli's theorem and the maximum principle.** Added on
18 December, after this note was first published. Script `fluid_bernoulli.py`, log `fluid_bernoulli`,
figure `fluid_bernoulli.png`. The argument is a derivation, not a computed solution. Three
independent checks of its drafts corrected it. The first two each supplied a step, the second
found a case that the argument does not close, and the third went over the repairs. What they found
is in section 12.

*The theorem.* A perfect fluid has the stress-energy (rho + p) u^a u^b + p g^ab and a conserved
rest-mass current n u^a. Let the spacetime be stationary with a Killing vector ξ that is timelike
everywhere, and let the flow be stationary as well. The current T^a_b ξ^b is then conserved. It
equals n u^a (h u·ξ) + p ξ^a, with h = (rho + p)/n the enthalpy per unit rest mass, and its
divergence is n u^a ∇_a (h u·ξ), because rest mass is conserved, ξ has no divergence and the
pressure does not change along ξ. Write −u·ξ = Γ Z,
with Z = √(−ξ·ξ) the rate of a clock at rest against a far-away one and Γ ≥ 1 the Lorentz factor of
the fluid for the observers at rest. Then **h Γ Z is constant along every flow line.** This is the
relativistic form of Bernoulli's theorem (treated in Gourgoulhon 2006; the derivation here does not
rest on that text). In the Newtonian limit it reads h + v^2/2 + Φ = constant, with v the speed of
the fluid and Φ the potential. A perfect fluid
conducts no heat, so a fluid element keeps its entropy and dh = dp/n along its path: h grows with
the pressure, and h ≥ h0, its value at zero pressure, wherever p ≥ 0. As an energy balance: a fluid
element gains height in the gravitational field (larger Z) or speed (larger Γ) only by giving up
pressure.

*At the pole of the cabin.* Let the wall be such a fluid, with rho + p > 0 and a pressure that is
nowhere negative, in steady flow symmetric about the axis, around an empty cabin. Let the cabin's
face be a free surface of the fluid, smooth where the axis meets it and without surface tension, and
let the velocity be continuous up to the face. At the point P where the axis meets the face the
pressure is zero and the fluid is at rest: a steady free surface is not crossed by the flow, and a
flow symmetric about the axis has no sideways motion on it. On the flow line along the axis that
starts or ends at P, h Γ Z = h0 Z(P), with h0 the zero-pressure enthalpy of the fluid on that line.
Since h ≥ h0 and Γ ≥ 1,

    Z(Q) ≤ Z(P)      at every point Q of that flow line.

Fluid that leaves the cabin's face along the axis is found only where clocks run slower than at that
face: it starts from rest with no pressure behind it and cannot climb. If the fluid next to P is at
rest instead, hydrostatic balance, dp = −(rho + p) d ln Z, makes the pressure fall wherever Z rises.
Either way: **if clocks run faster in the wall next to P than at P, the fluid there would need a
negative pressure.**

*The paper's geometry.* In the paper's metric g_tt = −N(r)^2 whatever the shift, so Z = N(r). From
the replica (log, part 1):

| r | cavity | 4.16 m, inner edge of the matter | 10 m | 15 m | 20 m | 25.84 m, outer edge of the matter |
|---|---|---|---|---|---|---|
| Z | 0.761735 | 0.761735 | 0.763119 | 0.779642 | 0.815460 | 0.858569 |

Z rises at every radius within the matter: dZ/dr lies between 2.7e-7 and 8.3e-3 per metre.
WarpFactory's g_tt in the 592 cells beside the axis gives the same Z to 1.1e-8 at shifts 0, 0.02
and 0.03, and does not change with the shift at all (log, part 2). So in this geometry no perfect
fluid adjoins an empty cabin on the axis, moving or not. The same holds at the other compactnesses
of Part 1 (log, part 5):

| C | Z at 10 m | Z at 20 m | rise from 10 to 20 m | rise from the inner to the outer edge of the matter |
|---|---|---|---|---|
| 1/3 | 0.763119 | 0.815460 | 6.9 % | 12.7 % |
| 1/10 | 0.934223 | 0.948283 | 1.5 % | 2.8 % |
| 1/30 | 0.978496 | 0.983054 | 0.47 % | 0.86 % |
| 1/100 | 0.993591 | 0.994946 | 0.14 % | 0.25 % |

*How far off, at the paper's point.* The energy flux of section 4 runs along the axis through the
wall, outward at the front and inward at the rear, and in a perfect fluid energy flows only where
the fluid itself moves: its flux is (rho + p) Γ^2 times its velocity. The law gives a flux on the
front axis that is nowhere inward, is largest at 14.3 m and exceeds a thousandth of its largest
value from 6.46 to 20.41 m. WarpFactory's stress-energy in the 560 cells beside the axis agrees
with the law to 1.8e-4 of the largest flux; of the 280 cells on each side, 140 carry more than a
thousandth of the largest flux, and in all of them it points outward at the front and inward at the
rear (log, part 3). A perfect fluid with the shell's energy density and radial stress would have to
move along the axis at up to 0.112 c, at 14.2 m; in the cells at 14.3 m the law gives 0.1118 c and
the rest frame of WarpFactory's stress-energy moves at 0.1114 c (log, part 4).

Take the inner face at the inner edge of the matter, 4.16 m. Where the flow along the axis is
fastest, clocks run 1.8 % faster than at the inner face, and Bernoulli would require them to run at
least 0.6 % slower. Where that flow ends, at 20.41 m, they run 7.5 % faster. Put as a pressure:
the enthalpy would have to be 0.976 and 0.930 of its zero-pressure value at these two places,
which for a liquid of fixed density is a pressure of −2.4 % and −7.0 % of its rest energy density.
That is a pull, and a fluid cannot pull. A fluid at rest would already need 1.8 % and 7.0 % of it;
the motion adds 0.6 % where the flow is fastest and nothing where it ends. (With the inner face
taken at 10 m the clocks run 1.65 % and 7.3 % faster, and the enthalpies are 0.978 and 0.932.) The
paper's own matter is not pulled along the axis. In the frame in which no energy flows, its stress
along the axis is a compression, between 0.05 % and 9.9 % of its energy density from 6.46 to
20.41 m; at 14.3 m it is 0.0497 of the energy density by the law and 0.0495 in WarpFactory's
stress-energy (log, part 4). It can be compressed there because its stress in the two directions
across the axis, the hoop stress of Part 1, differs from its stress along the axis. The stress of a
fluid is the same in all directions. The pull of section 6 is a different one: it grows with the
square of the speed, that square is at most 0.013 on the axis, and it is largest abeam. Figure:
`fluid_bernoulli.png`.

*A body made of fluid.* The paper's stress-energy is not that of a perfect fluid in any case, and a
body made of fluid has a geometry of its own. A fluid body is deformed by its own flow at the order
of the square of its speed over the depth of its field, and at the paper's point the matter moves
at 0.39 c (section 4), so the paper's geometry is no guide to it. What follows is for a body that is
symmetric about the axis, in steady flow without swirl: neither the fluid nor its field rotates
about the axis. The steps came out of the independent checks, and we re-derived each.

1. *The poles are the highest points of the face.* On the cabin's face the pressure is zero, so
   Γ Z is constant along each flow line of the face. Without swirl those lines are meridians, and
   they end at points of rest, the two poles among them. So Z = Z(P)/Γ ≤ Z(P) on the whole face,
   and Z is the same at both poles. This needs the whole face to be a free surface of the fluid.
2. *The cabin is static.* In the empty cabin the law of section 4 gives D_j (N^3 f^ij) = 0, with
   N = Z. Without swirl the twist f has one component, the one in the meridional plane. The law
   then makes N^3 f^rθ times the square root of the determinant of h_ij constant in the cabin, and
   the constant is zero because the axis is regular. So f = 0 in the cabin, and Z is harmonic
   there: D^2 Z = 0.
3. *A cabin that is not flat.* A harmonic function takes its largest value on the boundary, and by
   step 1 that is its value at P. At such a point of a smooth boundary it increases outward with a
   slope that is not zero, by Hopf's lemma, unless it is constant throughout. Z has continuous
   first derivatives across a face that carries no surface layer. So unless Z is constant in the
   cabin, clocks run faster in the wall next to P than at P, and by the statement in bold above the
   fluid there would need a negative pressure. This holds for any equation of state. It also holds
   for a cabin with matter at rest in it that does not touch the face, a ship for instance, if
   that matter has rho + S > 0, with S the sum of its three principal stresses: Z is then
   subharmonic in the cabin, both theorems still apply, and Z cannot be constant.
4. *A flat, empty cabin.* If Z is constant in the cabin, which is the flat cabin a design would aim
   at, its gradient vanishes on the face, the whole face is at rest by step 1, and the second
   derivative decides. The observers at rest follow a Killing vector: their expansion and shear
   vanish, their acceleration is the gradient of ln Z and their vorticity is (Z/2) f. The
   Raychaudhuri equation for them reads

       D^2 Z = 4π Z [ (rho + p)(2Γ^2 − 1) + 2p ] − (Z^3/4) f_ij f^ij.

   The first term, the matter term, is positive wherever there is fluid. The second, the twist
   term, is zero on the face and grows from there with the momentum of the fluid; at a depth d
   below the face it is smaller than the first by a factor of the order of 16π (rho + p) v^2 d^2,
   with v the typical speed of the fluid down to that depth. Three cases:
   - *A liquid*, whose density rho at the free surface is not zero. On the face the equation
     reduces to a second derivative along the normal of 4π rho Z. So Z rises into the wall as
     2π rho Z d^2 at every point of the face, P included, and the fluid next to P would need a
     negative pressure.
   - *Fluid at rest next to P*, with any equation of state and a single entropy in that zone. There
     h Z keeps the value h0 Z(P), and h ≥ h0 because the pressure is not negative, so Z stays at
     or below Z(P) in the fluid next to P. The twist vanishes there as it does in the cabin, so Z
     is subharmonic there and not constant, and Hopf's lemma, applied from the side of the wall,
     makes Z fall from P into the wall with a slope that is not zero. But the slope at P is zero.
   - *A gas in motion next to P*, that is, a fluid whose density falls to zero at its free surface
     and which is not at rest in a whole neighbourhood of P. Here the local argument fails: where
     the density vanishes on the face, a positive D^2 Z just inside the wall does not make Z rise
     along the axis. The function w = 6 ϖ^2 d^3 − d^5, with ϖ the distance from the axis and d the
     depth below a flat face, has the Laplacian 4 d (9 ϖ^2 + d^2), which is zero on the face and
     positive everywhere below it; w vanishes with its gradient on the face; and it is negative
     on the axis (log, part 7 d). This case needs step 5.
5. *The whole body.* This step came from the second check. We re-derived it, and the third check
   re-derived it on its own and tried to break it. On the two faces Γ Z keeps its value along
   each flow line, as in step 1, and on the axis h Γ Z does. These values carry across points of
   rest by continuity, across a zone of rest on a free face, where Z is constant because the
   pressure is, and across a zone of fluid at rest on the axis if that zone has a single entropy,
   since h Z is constant in it. So Z is the same at the pole of the outer surface as at P, and
   Z ≤ Z(P) on the whole outer surface. (If the outer surface is not free but carries a pressure,
   as it would against a hull, the inequality still holds, since h ≥ h0 there, provided that
   fluid at rest against the hull has a single entropy. With that proviso a hull around the
   outside changes nothing here.) Now suppose that the matter term is nowhere smaller than the
   twist term, and that the body has no further hollow away from the axis. (A further hollow on
   the axis is harmless: Γ Z carries over its face as in step 1, and the twist vanishes in it as
   in step 2.) Then D^2 Z ≥ 0 in the fluid and D^2 Z = 0 in the cabin, and since Z has continuous
   first derivatives across the inner face, Z is subharmonic, in the weak sense, in the whole
   region inside the outer surface. It is
   not constant there, because the twist vanishes on the axis and D^2 Z is positive where the
   axis crosses the fluid. Such a function is smaller at every interior point than its largest
   value on the boundary (the strong maximum principle). But P is an interior point, and Z(P) is
   at least as large as Z anywhere on the outer surface. So there is no such body. This route
   uses neither Hopf's lemma nor a smooth face nor anything about the density. In Newtonian
   gravity there is no twist: the first supposition holds, and the second is not needed. In
   general relativity the first limits the speed of the flow, and the second excludes a hollow
   in which the twist need not vanish. At the surfaces of a gas both terms vanish, the twist
   term faster (the twist is zero outside the body for the same reason as in the cabin), so the
   first supposition can hold for a gas. For scale: in the paper's geometry
   at the paper's point the twist term is at most 0.7 % of the matter term (log, part 7 c), and
   it grows with the square of the shift.

**So a perfect fluid in steady flow, symmetric about the axis and without swirl, encloses no empty
cabin that the axis crosses, at any speed of the flow, in Newtonian gravity. In general relativity
the same is shown for every liquid; for every fluid if the cabin is not exactly flat, or holds
matter at rest with rho + S > 0; and for a gas around a flat, empty cabin as long as the twist
term stays below the matter term. One case is open: a gas around an exactly flat and exactly empty
cabin in a flow so fast that the twist term exceeds the matter term somewhere in the body.** For a
gas around a flat, empty cabin the statement rests on step 5, or on the second case of step 4, and
with them on two further conditions, listed below: a single entropy in any zone of fluid at rest
on the axis, in Newtonian gravity too, and in general relativity no further hollow away from the
axis. We found no solution in the open case and could not exclude one.

In words: the fluid at the pole stands still and has no pressure, and the pole is the highest
point of the cabin's face in the body's own gravity. In most cases gravity at that point then
points into the cabin or vanishes, and the fluid beyond the pole has nothing to rest on. In the
remaining one, a gas around a flat cabin, the argument runs over the whole body: the pole of the
outer surface would have to lie exactly as high as the pole of the cabin, with no point of the
outer surface higher, while the highest point of the outside of a body lies above every point
within it.

A fluid wholly at rest needs none of the steps, and neither a symmetry nor an assumption about its
equation of state or its layering. A body wholly at rest has no twist (section 4, under the
conditions given there), so D^2 Z is 4π Z (rho + 3p) in the fluid and zero in the empty cabin. In
a fluid at rest, hydrostatic balance, dp = −(rho + p) d ln Z, makes Z fall wherever the pressure
rises. The pressure is zero on the cabin's face and positive inside the fluid (if it vanished at
a point inside, it would have a minimum there, and D^2 Z would be zero or negative at that point).
Take a surface of constant small pressure just inside the wall, around the cabin. The pressure
rises from the face to that surface, so on it Z nowhere increases in the direction away from the
cabin. But by Gauss's theorem the flux of the gradient of Z through that surface, away from the
cabin, equals the integral of D^2 Z over what the surface encloses, which is positive. So a fluid
at rest holds no hollow shell of any shape (the spherical case is `work/hollow-shell/`). We made
no systematic search of the literature for the statements of this block; two web queries on
18 December found nothing that states them.

Checks of the steps (log, part 7). The equation of step 4, with the stresses of the paper's matter
in place of the fluid's (rho + p_r + 2 p_t in the bracket), holds on the replica at zero shift to
6.7e-6 of its largest value. Its twist term was checked symbolically on a frame that rotates at
angular velocity Ω in flat space, where Z = √(1 − Ω^2 ϖ^2), f_ij f^ij = 8 Ω^2/Z^6 and
D^2 Z = −2 Ω^2/Z^3. The second check confirmed the whole equation on the Kerr and Gödel metrics and
on a shell-like metric with a shift of 0.3, with scripts of its own that are not in the repository.
The third check derived the twist of the paper's metric exactly in the shift and recomputed the
0.7 % of step 5 from the replica.
The two uses of the maximum principle were tried in Newtonian gravity on explicit bodies: a
spherical cabin in a uniform shell, with two caps on the axis and a ring around the equator, in
3,000 random mixtures. For step 3, the cabin that is not flat: the pole is the highest point of the
face in 759 of them, and in every one of those the potential rises from the pole into the wall; it
falls from the pole into the wall in 2,005, and in none of those is the pole the highest point of
the face. Heavy caps on the axis, which would let fluid flow from the pole down into the wall, put
the pole below other points of the face, and step 1 forbids that. For step 5: in none of the 3,000
does the potential at the pole of the cabin reach its largest value on the shell's outer surface,
the sphere of radius 2 (caps and ring may reach beyond it, which the principle allows). The
second check ran the first test on wider families (sources that are not mirror-symmetric, a cabin
with a waist) with the same outcome. These are tests of the mathematics on distributions of mass.
No fluid solution was computed.

*The conditions.*

- Matter: a perfect fluid, that is, an isotropic pressure, no viscosity and no heat flow; conserved
  rest mass; rho + p > 0 and p ≥ 0.
- Flow: steady in the frame of the body and symmetric about the axis, with velocity, pressure and
  entropy continuous up to the faces and on the axis. Everything after the statement at P needs a
  flow without swirl; the statement at P alone does not.
- Body and field: symmetric about the axis, and unchanged when the sense of rotation about the axis
  is reversed. That is how "without swirl" enters step 2. We expect a flow without swirl to have
  such a field unless something else in the spacetime rotates; we did not derive that.
- Cabin: crossed by the axis and bounded everywhere by a free surface of the fluid that is smooth
  and carries no surface tension or other surface layer; empty, or with matter at rest in it that
  does not touch the face and has rho + S ≥ 0 (step 3 uses rho + S > 0 somewhere in it).
- Spacetime: stationary, with a Killing vector that is timelike everywhere (no ergoregion), regular
  on the axis; Einstein's equations without a cosmological constant.
- For a gas around a flat, empty cabin in addition, unless the fluid is wholly at rest: one entropy
  in any zone of fluid at rest on the axis (step 5 and the second case of step 4); no further
  hollow away from the axis; and the matter term nowhere smaller than the twist term (step 5).

Within these conditions nothing is assumed about the shape of the body's meridian, its outer
surface or the shift. The equation of state enters in step 4 only.

*Not covered.*

- The open case above, and a gas around an exactly flat, empty cabin that fails one of the two
  further conditions of step 5: layers of different entropy in a zone at rest on the axis (a fluid
  wholly at rest excepted), or a further hollow away from the axis.
- A cabin with moving matter in it: the twist need not vanish there, D^2 Z can be negative, and
  step 3 does not apply.
- A cabin with fluid under pressure in it. Fluid under pressure at the inner face could climb. In the paper's
  geometry it would need an enthalpy 1.069 to 1.127 times its zero-pressure value before any motion
  is counted: a pressure of 1.7 to 3.2 % of its rest energy density for an ideal gas of index 4/3,
  3.4 to 6.4 % for index 2, and 6.9 to 12.7 % for a liquid of fixed density (log, part 6).
  Something has to hold that pressure. If it is more fluid, the body is a filled ball, like the
  stars of Birkl et al.; in a ball a flow line along the axis can run from a pole of the outer
  surface down towards the centre, where clocks are slowest, and up again, which Bernoulli allows.
  If it is a wall, the wall is the frame of section 6.
- A cabin that the axis does not cross: a ring-shaped empty space around fluid that streams along
  the axis through the middle of the body. Fluid that reaches the wall already moving could climb;
  in the paper's geometry it would need a Lorentz factor of 1.069 to 1.127, that is 0.35 to 0.46 c
  (log, part 6).
- A body with no matter on the axis: a ring, or a shell that is open at the front and at the rear.
  There the flow passes no point of rest, and Bernoulli gives a relation in place of a prohibition:
  Γ Z is constant along each flow line of a free surface, so the fluid moves faster where clocks
  run slower. Such a body has no closed cabin. It is the natural shape for a flow of the smoke-ring
  kind, and we have not examined it.
- A flow with swirl. Inside a rotating body the cabin can carry twist, Z is then not harmonic there,
  and step 3 fails as it stands.
- A fluid between solid walls: the walls supply what the fluid cannot, the frame again. It is a
  wall on the cabin's side that changes the case; a hull around the outside alone does not (steps 3
  and 4 concern the cabin's face only, and step 5 holds against a hull with the proviso given
  there). Also a thin
  wall treated as a two-dimensional fluid, the "fluid wall" of the stability papers in `REPORT.md`
  4.3: its pressure acts along the wall only, which makes it matter with stresses that differ with
  direction in the sense used here.
- Matter that can pull in every direction, that is, a negative pressure. The 2.4 to 7.0 % above
  are within what the energy conditions allow, and forty to a hundred and twenty million times the
  6e-10 of graphene (log, part 6; section 6).
- Matter that is not a perfect fluid: viscosity, heat flow, electric charge, magnetic fields,
  stresses that differ with direction.
- A cabin's face with a cusp on the axis; a flow that is not symmetric about the axis; a flow that
  is not steady.

None of the four does both as far as we examined them: the solid by an exact statement, the frame by
the rope law within the paper's ansatz, the swarm by a search, the perfect fluid by the derivation
above, under its conditions and with its one open case. That is not a proof that no matter can. Of the cases left open, the ring
is the one we would look at first.

## 9. How much a better design buys

The paper says its shift is "very conservative" (P3) and that optimising the profiles could reduce
the mass "by orders of magnitude" (P4). Because the flux is linear in the shift profile and the null
condition is linear in the flux, "the most shift a shell can carry" is a linear programme
(`best_profile.py`).

**The paper's shell, shift profile free** (density, pressures and lapse as built; log
`best_profile` part B for the first-order optimum, log `local_solver_ceiling` and `ceiling_3d.csv`
for the check on the full 3D stress-energy with warpax, all four energy conditions over all
observers):

| C | paper's profile, ceiling / C | best profile changing between 10 and 20 m | between 8.5 and 21.5 m |
|---|---|---|---|
| 1/3 | 0.0911 | 0.1452 (×1.59) | 0.1934 (×2.12) |
| 1/10 | 0.0970 | 0.1523 (×1.57) | 0.2020 (×2.08) |
| 1/30 | 0.0984 | 0.1535 (×1.56) | 0.2035 (×2.07) |
| 1/100 | 0.0988 | 0.1538 (×1.56) | 0.2039 (×2.06) |

The first interval is the paper's own rule (section 4.1: the transition lies between R1 and R2); the
second is about where the paper's smoothed profile actually varies. The 3D check agrees with the
first-order optimum to 3 % at C = 1/3 and to 0.1 % at 1/100. The local solver was validated against
WarpFactory's slices over the whole plane (log `local_solver_validate`).

**Everything free, weak field** (log `best_profile` part A): with the pressures negligible the
condition is |q| ≤ rho/2, and with g = −r S′ the least mass for a shift v through a cavity of radius
R1 obeys

    2GM/c^2 ≥ v ∫ max(2|g|, r|g′|) dr,    ∫ g/r dr = 1.

The minimum of 2GM/(c^2 v R1) is 13.2, 7.41, 5.71, 5.08, 4.96 for R2/R1 = 1.2, 1.5, 2, 3, 5, and
stays at 4.96 beyond. The paper's shell has 33.3 as published, and 20.2 with its own shift profile
taken to its weak-field ceiling (2/0.0988). So at the paper's geometry (R2/R1 = 2) a shell of
this class needs at least 0.17 of the paper's mass for the paper's shift, and with unlimited
thickness 0.15: **a factor of six to seven against the shell as published, not orders of
magnitude**. Of that factor, 1.6 is the margin the paper's own profile already leaves; the design
itself contributes 3.5 to 4.1.

Two limits of this number. It is a bound for weak gravity, applied to a shell of compactness 1/3.
And it takes the pressures as negligible, which they are for a static shell in weak gravity, while
P4 names the pressure among the profiles to optimise. Whatever the pressures, the dominant energy
condition bounds the flux by the energy density, |q| ≤ rho in place of rho/2, and with that the same
programme gives half the mass: at most a factor of twelve to thirteen (33.3/2.85 and 33.3/2.48).
**[mine]** That is arithmetic on the bound; no design with such pressures was built, and the
stresses of a real one would still have to balance. Either way it is not orders of magnitude within
spherical designs of this class.

Put the other way: P1 is right, 0.02 is not the upper limit; the limit for the paper's shell is
0.030, with the best shift profile 0.048 to 0.064, and no spherical design of this size and mass
with negligible pressures carries more than about 0.12 (weak-field bound applied at C = 1/3, an
indication only). Figure: `best_profile.png`.

## 10. What a passenger gains (register row C6)

**Is the "comoving frame" legitimate?** `comoving_frame.py`, parts 1 and 2: for the Alcubierre and
Van Den Broeck metrics with constant velocity and any shape function, the Lie derivative of the
metric along K = ∂_t + v ∂_x vanishes identically (symbolic), and to 3e-17 numerically with warpax's
own Alcubierre metric. The norm of K is −1 + v^2 (1 − f)^2, and −1 + B^2 v^2 (1 − f)^2 for Van Den
Broeck, whose pocket factor B differs from 1 only where f = 1 in the original construction: negative
everywhere for v < 1, positive outside the bubble for v > 1. So:

- For constant subluminal velocity the metric is time-independent in comoving coordinates and has a
  global timelike Killing vector. That is the case Helmerich et al. and Fuchs et al. use
  (v_s = 0.1 c; the shell); no time derivative is dropped there. K2 and K3 are stated without
  restriction to a velocity, and for this case they do not hold.
- For v > 1 the components are still time-independent in comoving coordinates, but K is spacelike
  outside the bubble, and "global timelike Killing vector" fails. For a velocity that changes in
  time there is no such vector. We tested Alcubierre and Van Den Broeck, not Natário.
- K1 holds as well, and is the other side of the same coin: a spacetime with such a Killing vector
  contains no motion. The shell is the plainest case. Its exterior is Schwarzschild (beyond 30 m
  lapse and radial metric agree with it to 1e-11; the smoothed matter thins out before that, and
  the shift profile is exactly zero beyond 21.6 m; log `light_time`, part 2), so its total momentum
  is zero in these coordinates.

**Lorentz or Galilean.** The paper builds its Figure 2 with a Lorentz transformation (P5) and
converts the reference metrics for the light-ray table with a Galilean one (P8). The two comoving
forms differ: the Galilean form of the Alcubierre metric has shift 0 inside the bubble and v outside;
the Lorentz form has shift 0 outside and −γ^2 v inside (`comoving_frame.py`, parts 1 and 6), which
is what the paper's Figure 2 shows. The shell is modelled on the second.

**Who is the passenger?** In the Lorentz-comoving frame of the Alcubierre bubble the passengers of
the original picture (zero covariant momentum in the laboratory frame, moving with the bubble) have
u^i = 0 and u_x = −γ v: they are at rest, and they are *not* the observers with u_i = 0 (part 6).
The paper's eq. (8) nevertheless takes u_i = 0 in the shell's comoving frame (P6). In the cavity of
the paper's shell, g_tt = −0.5802, g_tx = −0.02, g_xx = 1 (part 5), these are two different
free-falling observers:

- the observer at rest relative to the shell: dx/dt = 0, u_x = −0.0263;
- the observer of eq. (8), u_i = 0: dx/dt = +0.02, moving through the cabin at 0.0262 c as measured
  there. The nominal 10 m to the inner radius would take 1.67 microseconds. In the construction as
  built the smoothed wall reaches inward (the metric is uniform only below 3.4 m): released at the
  centre, this observer is in matter of a thousandth of the peak density at 4.2 m after 0.69
  microseconds and of a tenth of it at 7.3 m after 1.2 microseconds; passing through matter freely it
  would turn back at 8.4 m.

So the first half of K4 is borne out concretely: in the paper's own frame the distinction between
u_i and u^i decides whether the passenger stays in the cabin (its second half, on the shift as a
choice of coordinates, is taken up below). The consistent reading **[mine]** is that the passengers
are at rest in the shell, and then P12's "geodesic transport" describes observers who sit still in a
stationary spacetime. P7 does not say this: it sets the passenger who was always comoving aside as
needing no shift, and the paper motivates its shift by a prior acceleration phase (P6).

**What the shift means for them.** The cavity is flat (part 4): T = √(N0^2 + v^2) t, X = x − v t
turns its metric into −dT^2 + dX^2, and t′ = t + v x/N0^2 alone removes the shift there.
Locally the shift is a choice of coordinates, as K4 says. Globally it is not, as P9 says: the
integral of ω from one side of the shell to the other cannot be removed, and it is what the light-ray
test measures. Both statements are true, each in its domain.

A picture from weak-field gravity **[mine]**: the wall is the gravitational counterpart of a toroidal
coil wound around the direction of motion. The circulating matter is the current, the twist f = dω
is the field, and the field stays inside the wall; the cabin is the field-free region the coil
encloses, where only the potential ω is left. What survives there is the counterpart of the
Aharonov-Bohm effect: no force on anything in the cabin, and a difference in travel time between
light sent around a closed path through the shell in one sense and in the other (2∮ω, the Sagnac
effect of a rotating platform in another geometry). The paper calls it a Lense-Thirring effect and
"linear frame dragging" (l. 268), which is the same statement.

One more way to say what the number
means: the observer at rest in the shell has zero covariant momentum in the frame in which the shell
moves at w = v/N0^2 = 0.0345 c. Seen from that frame the shell with its shift looks like the
Alcubierre picture, a structure moving at w whose passengers are carried without momentum. A matter
shell without shift, moving at the same speed, does not have that property.

**Light times** (`light_time.py`; coordinate time, the proper time of a far-away clock). The paper's
test is a closed loop read on the emitters' clocks (P8). Beyond 21.6 m the shift is exactly zero, so
the two return paths take equal times and the loop difference is the one-way difference computed
here; an emitter at rest at radius R reads N(R) times it. On the axis
dt/dx = (√(v^2 S^2 + N^2 B) ∓ v S)/N^2 exactly, and the difference between the two directions is
2v ∫ S/N^2 dx. Null geodesics integrated through the 3D metric with warpax give the same numbers to
all printed digits (798.4898 and 805.3297 ns over 200 m; log `light_time`, part 2).

| | across 40 m through the centre |
|---|---|
| empty space | 133.4 ns |
| the shell without shift | 180.2 ns |
| with the shift 0.02, along it | 176.8 ns |
| with the shift 0.02, against it | 183.6 ns |
| difference along/against | 6.840 ns at shift 0.02; 13.680 ns at 0.04 |

- The difference is real and invariant, as the paper says (P9). Its size here is 6.84 ns at the
  shift 0.02 of the paper's section 4, 0.90 of the paper's 7.6 ns, and 13.68 ns at the 0.04 of the
  table's caption, both on a far-away clock. On the clock of an emitter near the shell it is
  smaller, never larger: 5.67 ns at 21.6 m, 6.02 at 30 m, 6.60 at 100 m for the shift 0.02 (log
  `light_time`, part 4).
- How δt is defined we cannot tell from the paper's table (`table1_rows.py`, log `table1_rows`). Its
  Alcubierre row, 8.0 ns for R = 15 m, is the difference between the two directions at 0.04 c:
  8.006 ns for a sharp wall, 8.02 with the toolkit's wall shape. Its other two reference rows are not
  both reproduced by one reading. With the shift inside the bubble, as in the metrics' original
  form, the Van Den Broeck row comes out (9.11 to 9.14 ns against the printed 9.1) and the Modified
  Time row does not (27 to 32 ns against 6.7). With the comoving forms as coded in WarpFactory and a
  closed loop it is the other way round: 7.97 to 8.01 ns for Van Den Broeck, and 6.2 to 8.0 ns for
  Modified Time depending on the wall thickness, which the table does not give.
- For the released shell the difference between the two directions at 0.04 c is 13.68 ns, because
  the clocks inside run slow (the weight 1/N^2). The paper's 7.6 ns is neither that, nor the value
  with unit lapse (8.006 ns), nor any other of the 36 readings we listed (nine weights, a far-away
  clock or one in the cavity, both shifts; the closest is 7.97 ns), nor
  a reading on an emitter's clock (that would take a clock rate of 1.11 at 0.02 or 0.56 at 0.04,
  and the construction's clock rates lie between 0.76 and 1). The smoothing of the construction
  moves our number by less than 1 % (log `light_time`, parts 4 and 5). The test code is not in
  WarpFactory's public repository, so this is a question for the authors (section 11).
- The shift returns 3.42 ns of a 46.75 ns delay: 7 % across 40 m, 2.5 % across 200 m. Light through
  the shell never beats light through empty space, as P10 says.
- For any spherical design of this class in weak field, the one-way gain is 2v ∫ g dr, which by
  section 9 is below 2GM/c^2. The delay that the mass causes between −R2 and R2, against the same
  stretch of flat space, is 2GM/c^2 + 4 ∫ G m(r)/(c^2 r) dr: exactly 2GM/c^2 for a thin shell at R2
  and more for any other. A linear programme over all designs gives a gain of at most 0.41 of that
  delay (0.32 at R2/R1 = 2), and the best member of a three-piece family of designs reaches the
  same value to four digits (`delay_bound.py`, log `delay_bound`): in weak field the shift gives
  back less than half of what the mass takes. Three cautions. The first version of this note said
  that the delay is at least twice 2GM/c^2; that was wrong by a factor of two in these coordinates,
  and the independent check of the note found it. The bound is one of weak gravity: at the paper's
  compactness both the gain and the delay are larger than these formulas give (by 1.71 and 1.42
  for the released construction, whose own ratio is 0.073). And "against flat space" depends on the
  radius that measures the flat stretch: the areal radius here, and with the isotropic radius the
  thin shell's delay would be 4GM/c^2.
- The statements that do not depend on coordinates are the known theorems: with the null energy
  condition, a weak gravitational field always delays light relative to flat space (Visser,
  Bassett and Liberati 2000), superluminal travel in Olum's sense requires negative energy (Olum
  1998), and under the null energy and null generic conditions the fastest null geodesic between
  two sufficiently distant points does not enter a given compact region (Gao and Wald 2000). We
  read their abstracts and statements, not their proofs.

Figure: `light_time.png`.

**So what does a passenger gain? [mine]** At constant velocity, nothing: no transport and no time
advantage. The shift can matter only while the velocity changes, which the paper does not model and
discusses in its section 5.3 (P11), where it already names the use and its difficulty: a shell
pushed like a rocket, with the shift cancelling the acceleration for the passengers; a need for
mass that "becomes quickly untenable"; and conservation of the four-momentum, which "might be a key
element". The use rests on known physics: inside a heavy shell that is being accelerated, a test
mass is dragged along to some degree (Lynden-Bell, Bičák and Katz 1999; we read the abstract and do
not quote a size). A shift that grows in step with the shell's speed would let passengers fall
along freely while the shell is pushed. What this note adds is a remark and a number. The remark:
the total momentum of an isolated system is conserved, so the answer to the "key question" of P11
should be no, unless something is emitted. That is an argument from the conservation law the paper
itself points to, not something computed here. The number: the paper's shift of 0.02 c takes
2.2e33 kg/s of circulation, so v/c ≈ 3.7 G I/c^3 for a mass current I through the wall of this
geometry, and one metre per second of dragging takes 3.7e26 kg/s. The factor G/c^3 is why gravity
makes a poor engine.

## 11. Questions this raises for the authors

Neutrally, for the letter that goes with the report:

1. Which shift does the light-ray test use, 0.02 (section 4) or 0.04 (caption of Table 1), and how is
   δt defined? From the released construction we get 6.84 ns at 0.02 and 13.68 ns at 0.04 on a
   far-away clock, and less on an emitter's clock near the shell. The table's Alcubierre row is
   reproduced by the difference between the two directions at 0.04 c. Its Van Den Broeck and
   Modified Time rows we reproduce only one at a time, with two different readings, and the table
   gives no wall thickness.
2. Eq. (8) follows observers with u_i = 0 in the comoving frame. In the cavity these move at
   dx/dt = 0.02 relative to the shell. Are the passengers meant to be these, or the observers at
   rest in the shell?
3. Is there a matter model in view for the circulation of P2? The flow at the paper's point is the
   shell's mass every 2 microseconds, and matter at rest gives no shift.
4. P4: is there a design in view beyond the spherical class, or one that uses pressure along the
   flow? Within the class, with the pressures of the static shell, we find a factor of six to seven
   in mass against the shell as published, and at most twice that for any pressures.

## 12. What this changes in our own earlier statements

| Where | Statement | Now |
|---|---|---|
| `REPORT.md` 4.3; `work/notes/06` | The construction's stress state "can be produced by a swarm with velocity dispersions if and only if (P_r + 2 P_t)/rho < 1" | Necessary, not sufficient; the construction is under tension between 18.0 and 20.2 m, where no swarm produces it (section 3) |
| `REPORT.md` 4.4; `work/matrix/RESULTS.md` 1 and 3 | "three independent readings", the third being swarm realisability; "the dominant condition, the null condition and swarm realisability fail together" | Two readings and warpax's exact test; the third asked for a rest frame and the trace condition, and what fails at the ceiling is the rest frame (section 3) |
| `REPORT.md` 4.4; `work/matrix/RESULTS.md` 1; `work/notes/07` | "Failure arrives where the momentum density reaches the local energy density" | Where it reaches about half of it: 2|j| = rho + p_n (section 5) |
| `REPORT.md` summary, 4.4, 5; `work/matrix/RESULTS.md` 3; `work/notes/07` | "a shift of at most about 0.13 s ... about 2.5 centimetres per second" for graphene | 0.26 s^1.5 with the tension of the flow: about a micrometre per second (section 6) |
| `REPORT.md` 4.4 | The swarm's "ceiling is therefore the paper's, about 0.03" | A swarm at rest carries no shift; the best mixture of free orbits we found supplies about a tenth of the flow the paper's shift needs (sections 4, 7) |
| `REPORT.md` 6, row C6 | "Not tested here; interpretive" | Section 10 |
| My status lines to Carlos on 17 December | "about four times more shift with a better profile"; "about 8 %" for the orbits | 1.6 to 2.1 times; the measures of section 7 |

**Changed after an independent check of this note (18 December).** A second instance of Claude,
which had no part in the work and was given the files and not the conclusions, checked the
quotations against the sources, the numbers against the logs, and ten of the derivations. All 38
quotations were verbatim and every table matched its log. What it found and what was done:

- Section 3 said that the trace condition starts to fail at 0.10 C. What fails there is the rest
  frame; the trace inequality holds in every case up to 0.15 C. The script now reports the two
  separately, and the complete test a second way.
- Section 10 said that the delay across a shell is at least twice 2GM/c^2. In the areal radius it
  is at least once. The comparison of gain and delay now rests on `delay_bound.py`.
- Section 10 said that the Alcubierre row of the paper's table fixes the definition of δt. The
  other two reference rows do not follow one reading (`table1_rows.py`).
- The light times across 40 m were 0.06 ns too low: the integral stopped at the last sample below
  20 m. The differences between the two directions were not affected.
- Section 1 said more than the body in four places: the answer on space travel without its
  restriction to constant velocity, a light-time difference "reproduced to within ten percent", the
  mass factor without its pressure caveat, and the acceleration phase without the paper's own
  remark on it. P7 was cited for something it does not say, and K1 without its source.
- Smaller: the speed of the eq.-(8) observer is 0.0262 c, not 0.0263; "several hundred turns" was
  about two hundred; the conditions of the no-shift statement are now listed; the rope law is
  marked as one of weak gravity.

The reviewer's own scripts are not in the repository. The checks that carry a statement here were
rebuilt in this folder and can be rerun.

**Added after the first publication, with checks of its own (18 December).** The fluid case of
section 8, which the first version left open as "a free-boundary problem that we did not examine".
Another instance of Claude, with no part in the work, checked the first draft of the addition. It
re-derived the theorem two ways and tested it numerically, tried counterexamples (Hill's vortex in
a self-gravitating ball, a fountain, a rotating star, a stagnation flow at a free surface, dust),
reran the script, compared every number of the text with the log, and recomputed the clock rates
and the direction of the flux from the slice files with a loader of its own. The theorem and the
numbers stood. What it found and what was done:

- The draft stated the result for fluid shells in general in four places. It was shown only for
  the paper's geometry, and the argument offered for other shells, that a slow flow changes the
  field little, fails at the paper's point: the square of the matter's speed there is 0.15, against
  a rise of Z of 0.07 to 0.13. The check supplied a step towards a general statement for flows
  without swirl, the maximum principle on the cabin's face. We re-derived it, checked the sign of
  its twist term on a rotating frame and its equation for Z on the replica, and added a Newtonian
  test on explicit bodies (log `fluid_bernoulli`, part 7). Neither the check nor we saw then that
  the step does not cover every case; the next check did.
- The draft called the negative pressure "a pull along the flow, the demand that the rope law of
  section 6 makes on a frame". Nearly all of it would be needed by a fluid at rest, and the paper's
  own matter is compressed along the axis, not pulled. Corrected, with both numbers now in the
  script.
- One comparison of speeds was made at two radii 0.1 m apart (the law at 15.0 m, the solver's cell
  at 14.9 m), and the "front, rear" pairs of the log compared cells at different distances from
  the centre. The script now takes one pair of cells and the law at their radius; front and rear
  agree to four digits.
- The list of conditions lacked rho + p > 0 with conserved rest mass, a continuous velocity, and
  the absence of a surface layer and of an ergoregion. The list of cases not covered lacked
  electric charge, a cabin that the axis does not cross, and the two-dimensional "fluid wall" of
  the stability papers; "pointed tip" should have been "cusp".
- Smaller: "tens of millions of times" graphene's strength is forty to a hundred and twenty
  million times; the "140 of 140" cells are those with more than a thousandth of the largest flux,
  out of 280 on each side; the inner face of the comparison is the edge of the matter at 4.16 m.

A further instance, again with no part in the work and without the first check's files, checked
the revised text the same day. It re-derived each step, reran the script (identical to the log),
compared every number of the text with the log, rebuilt the numbers of the paper's shell from the
slice files with code of its own, and confirmed the flux law and the equation for Z on the Kerr and
Gödel metrics, on a rotating frame and on a shell-like metric with a large shift. The numbers
stood. What it found and what was done:

- A gap in the proof. For a flat cabin the revised text argued that Z rises into the wall because
  D^2 Z is positive just inside it. That holds for a liquid. For a fluid whose density vanishes at
  its surface it does not follow: the check gave a local example and a complete
  distribution of mass with a flat spherical cabin, positive density in the wall and a potential
  that lies below the cabin's along the axis (its own script; not a fluid solution). Step 4 now
  separates three cases, and the general statement names the one that stays open.
- Two repairs, both re-derived by us: Hopf's lemma from the side of the wall for fluid at rest
  next to the pole, and the argument over the whole body (step 5), which closes the gap in
  Newtonian gravity. The third check, below, went over both.
- The Newtonian test was described as broader than it was. Two thirds of its 3,000 bodies had only
  caps or only a ring, for which the outcome is fixed in advance, so that 19 bodies carried the
  statement. The scan now draws caps and ring together every time (759 bodies with the pole
  highest), a test of step 5 was added, and the text says which step each test concerns.
- The parenthesis in section 6 left out "steady", "symmetric about the axis" and "that the axis
  crosses"; a hollow vortex ring, which section 8 lists as not covered, would have contradicted it.
  Section 1 and the heading and bullet of section 8 said "whatever the shape of the body" and
  "cannot enclose an empty cabin" without the symmetry and the axis. Reworded.
- A cabin with matter at rest in it that does not touch the face is covered by step 3; the text did
  not say so.
- Smaller: "at most 0.012" was a bound rounded down from 0.0124; the letter h stood for the
  enthalpy and for a determinant, the speed was u in one place and v in another, Ω and ϖ were not
  defined; the symmetry of the field and the absence of a cosmological constant were missing from
  the conditions; the check on a rotating frame was by hand and is now in the script; this folder's
  README, the report and the status files still called the fluid case open; the figure was not
  cited in the text.

A third instance, with the same independence, was given the repaired text and asked to break
steps 4 and 5 and to compare the summaries in the report, the register and the wiki with this
note. It re-derived both steps and tried ways around step 5: points, circles and zones of rest on
the axis and on the outer surface, flow lines of the outer surface that miss the pole, entropy
that differs between flow lines, a gas with zero density at both surfaces, further hollows, masses
outside the body, matter at rest in the cabin. None worked. It reran the script (identical to the
log) and rederived the twist of the paper's metric. What it found and what was done:

- The Hopf argument for fluid at rest next to the pole took "Z at or below Z(P) in the fluid next
  to P" from hydrostatic balance. That follows at once only for a zone of one entropy; with layers
  of different entropy, hydrostatic balance alone would allow the pressure to stay positive while
  Z climbs above Z(P) further in. The case now carries that condition. The check sketched an
  argument that closes the layered case; we did not take it up. For a fluid wholly at rest the
  note now argues with Gauss's theorem, which needs no such condition. That paragraph is ours,
  written after this check; the same instance then read it and could not break it.
- The example for the flat cabin was mislabelled. The Laplacian of ϖ^2 d^2/2 − d^4/6 vanishes on
  the axis and not on the face, so it is not the density of a gas. The check supplied one that is,
  6 ϖ^2 d^3 − d^5, now in step 4 and in the script.
- The summaries said more than the note. The wiki wrote "fluid" for a perfect fluid, dropped the
  symmetry about the axis, and left the ring-shaped cabin out of its list of what is not covered;
  several places gave the local picture, a negative pressure next to
  the pole, as the reason in every case, where for a gas around a flat cabin the contradiction
  sits at the outer surface; a fast flow was named as the only door left open and the Newtonian
  case called complete, without the two further conditions of step 5; four short lines left out
  "symmetric about the axis". Reworded, and the two conditions now stand in the list of conditions.
- Smaller: matter at rest in the cabin needs rho + S > 0 for step 3, and moving matter in the
  cabin was missing from what is not covered; "both suppositions hold" in Newtonian gravity was
  wrong for the second, which is not needed there; the sphere of radius 2 in the Newtonian test is
  the shell's outer surface and not the body's, since caps and ring may reach beyond it; "first
  order in the shift" stood for a ratio that goes with its square; the report and the wiki did not
  say that step 5 had had no independent check when they were written.
- It noted that a hull around the outside of the fluid does not change step 5, and proposed a
  sharpening over the circulation cells that touch the cabin, which we have not examined.
- In a second reading, of the passages changed after its report, it found nothing wrong in
  substance. It added a proviso to its own remark about the hull (a single entropy in fluid at
  rest against it), and asked for the source of "no twist" in the paragraph on a fluid at rest,
  for "the highest point of the outside" where the text had "the outside", and for two clauses in
  step 5 (a zone of rest on a free face; a further hollow on the axis). All are in the text.

## 13. Limits of this part

- The design optimum is first order in the shift; the 3D check confirms the two optimal profiles,
  not optimality itself. The weak-field bound takes the pressures as negligible (for any pressures
  the dominant energy condition allows at most twice the flux, section 9) and covers spherical
  designs with a shift g_tx = −v S(r) only. The flattened shell of note 13 is the one non-spherical case we tested.
- The orbit experiment is a search, not a proof. A finite library and a finite averaging time; its
  answer is bracketed, not pinned (section 7). Its integration, its averaging and its linear
  programmes each have a second implementation; the design of the experiment (library, bins, run
  length) has controls only. Pressures are not constrained, which can only help the swarm.
- The rope law assumes the paper's ansatz and weak gravity (section 6).
- The fluid statement (section 8) is a derivation under the conditions listed there, not a
  computed solution. Three independent checks went over it and each found something to correct; a
  derivation that needed three rounds may need a fourth. The argument over the whole body (step 5)
  came from the second check and was re-derived by us and by the third. The paragraph on a fluid
  wholly at rest was rewritten after the third. In general relativity one case is open: a gas
  around an exactly flat and empty cabin in a very fast flow. A ring, a shell open on the axis, a
  ring-shaped cabin around fluid streaming along the axis, flows with swirl and flows that are not
  symmetric about the axis are not covered. We made no systematic search of the literature.
- The comparison of the light-time gain with the delay (at most 0.41) is for weak gravity and for
  the areal radius (section 10).
- Everything is at constant velocity. The acceleration phase is where the open physics is, and
  nothing here models it.
- The Landau and Lifshitz reference is from memory; Olum, Visser et al., Gao and Wald, Lynden-Bell
  et al., Birkl et al. and Gourgoulhon were read on their arXiv abstract pages only and are not in
  `sources/`.

## 14. References added

- K. D. Olum, "Superluminal travel requires negative energies", Phys. Rev. Lett. 81, 3567 (1998),
  arXiv:gr-qc/9805003.
- M. Visser, B. Bassett, S. Liberati, "Superluminal censorship", Nucl. Phys. B Proc. Suppl. 88, 267
  (2000), arXiv:gr-qc/9810026.
- S. Gao, R. M. Wald, "Theorems on gravitational time delay and related issues", Class. Quantum
  Grav. 17, 4999 (2000), arXiv:gr-qc/0007021.
- D. Lynden-Bell, J. Bičák, J. Katz, "On Accelerated Inertial Frames in Gravity and
  Electromagnetism", Annals Phys. 271, 1 (1999), arXiv:gr-qc/9812033.
- R. Birkl, N. Stergioulas, E. Müller, "Stationary, Axisymmetric Neutron Stars with Meridional
  Circulation in General Relativity", Phys. Rev. D 84, 023003 (2011), arXiv:1011.5475.
- E. Gourgoulhon, "An introduction to relativistic hydrodynamics", EAS Publications Series 21, 43
  (2006), arXiv:gr-qc/0603009. Its abstract names "the relativistic generalizations of Bernoulli's
  theorem" among the conservation laws it derives.
