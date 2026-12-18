# Results: the shift and its matter

17 to 18 December 2026. Narrative, quotations and judgements: `../notes/19-the-shift-and-its-matter.md`.
This file is the tables. "log X" is `logs/X.txt`, the printed output of the script of that name as run
for this file; commands and run times are in `README.md`. C is the compactness 2GM/(R2 c^2), rho0 the
peak energy density of the static shell, "the paper's point" C = 1/3 with shift 0.02 (0.06 C). Units
G = c = 1 unless written.

## 1. The complete test for a swarm of free particles

A stress-energy is a sum of particle streams, T^ab = sum of w p^a p^b with w > 0 and causal p, exactly
when the matrix T^ab is positive semidefinite and the trace condition -T^a_a >= 0 holds. Where the
matter has a rest frame, positive semidefinite means that the energy density and all three principal
pressures are non-negative. Part 1 (`work/matrix/analyse_matrix.py`, `type_and_swarm`) asked for a
rest frame and for the trace condition in it. Share of the active cells of the central plane that
pass (log `flow_and_tension_fine`, `flow_cases_fine.csv`; the coarse run in log
`flow_and_tension_coarse`, `flow_cases_coarse.csv`). "Trace alone" is the inequality from the
exported components, with or without a rest frame. "Complete" is the rest frame, the trace and no
negative principal pressure; "second way" is the smallest eigenvalue of the matrix T^ab and the
trace alone, with no rest frame asked for.

| C | shift / C | trace alone | rest frame and trace (Part 1's test) | complete | complete, second way | most negative principal pressure / rho0 | cells with no rest frame |
|---|---|---|---|---|---|---|---|
| 1/3 | 0 | 100.00 % | 100.00 % | 88.61 % | 88.61 % | -0.0089 | 0 |
| 1/3 | 0.02 | 100.00 % | 100.00 % | 87.61 % | 87.61 % | -0.0107 | 0 |
| 1/3 | 0.04 | 100.00 % | 100.00 % | 85.60 % | 85.61 % | -0.0240 | 0 |
| 1/3 | 0.06 (the paper) | 100.00 % | 100.00 % | 81.89 % | 81.90 % | -0.0562 | 0 |
| 1/3 | 0.08 | 100.00 % | 100.00 % | 78.27 % | 78.27 % | -0.1820 | 0 |
| 1/3 | 0.09 | 100.00 % | 100.00 % | 76.83 % | 76.83 % | -0.3349 | 0 |
| 1/3 | 0.10 | 100.00 % | 99.21 % | 75.43 % | 75.44 % | -0.4013 | 456 |
| 1/3 | 0.15 | 100.00 % | 92.98 % | 66.06 % | 66.06 % | -0.4410 | 4036 |
| 1/10 | 0 | 100.00 % | 100.00 % | 89.89 % | 89.89 % | -0.0017 | 0 |
| 1/10 | 0.06 | 100.00 % | 100.00 % | 74.14 % | 74.14 % | -0.0802 | 0 |
| 1/10 | 0.10 | 100.00 % | 99.73 % | 63.74 % | 63.74 % | -0.4127 | 156 |
| 1/30 | 0 | 100.00 % | 100.00 % | 90.85 % | 90.85 % | -0.0005 | 0 |
| 1/30 | 0.06 | 100.00 % | 100.00 % | 63.65 % | 63.65 % | -0.0862 | 0 |
| 1/30 | 0.10 | 100.00 % | 99.83 % | 60.59 % | 60.59 % | -0.4343 | 96 |
| 1/100 | 0 | 100.00 % | 100.00 % | 94.64 % | 94.64 % | -0.0001 | 0 |
| 1/100 | 0.06 | 100.00 % | 100.00 % | 60.81 % | 60.81 % | -0.0881 | 0 |
| 1/100 | 0.09 | 100.00 % | 100.00 % | 59.15 % | 59.15 % | -0.2544 | 0 |
| 1/100 | 0.10 | 100.00 % | 99.87 % | 58.80 % | 58.80 % | -0.4318 | 76 |

The two versions of the complete test differ by at most 0.02 % of the cells in the 44 cases of the
fine run and 0.03 % in the 24 of the coarse run.

The static construction is under tangential tension in its outer part (1D profiles, same log):

| C | tension between | most negative tangential pressure / rho0 | largest tension over local energy density |
|---|---|---|---|
| 1/3 | 18.00 and 20.19 m | -0.00886 at 19.08 m | 0.0134 at 19.22 m |
| 1/10 | 18.08 and 20.07 m | -0.00165 at 19.07 m | 0.0025 at 19.18 m |
| 1/30 | 18.10 and 20.04 m | -0.00049 at 19.06 m | 0.0007 at 19.17 m |
| 1/100 | 18.11 and 20.03 m | -0.00014 at 19.06 m | 0.0002 at 19.17 m |

Part 1's test first fails between 0.09 C and 0.10 C at every compactness, as Part 1 reported. What
fails is the rest frame: at every compactness the share that passes equals the share of cells that
have a rest frame. The trace inequality alone holds in every cell of all 44 cases of the fine run
(shifts up to 0.15 C). In the coarse run it fails in six cases, all at shifts of 1.6 C or more, and
almost only in cells without a rest frame:

| C | shift | shift / C | trace alone | of the failing cells, with a rest frame | cells with no rest frame | cells |
|---|---|---|---|---|---|---|
| 1/10 | 0.16 | 1.6 | 95.53 % | 76 of 2560 | 23492 | 57316 |
| 1/30 | 0.08 | 2.4 | 97.63 % | 32 of 1356 | 24368 | 57292 |
| 1/30 | 0.16 | 4.8 | 90.94 % | 8 of 5188 | 25488 | 57276 |
| 1/100 | 0.04 | 4.0 | 99.01 % | 12 of 568 | 25208 | 57292 |
| 1/100 | 0.08 | 8.0 | 91.72 % | 0 of 4744 | 26092 | 57284 |
| 1/100 | 0.16 | 16.0 | 87.49 % | 0 of 7164 | 26800 | 57268 |

The complete test fails at zero shift already.

## 2. The energy flux a shift requires

For a stationary metric ds^2 = -N^2 (dt - w_i dx^i)^2 + h_ij dx^i dx^j, the flux measured by observers
at rest in these coordinates is q^i = -T^i_0 / N = -1/(16 pi N^2) D_j (N^3 f^ij), f = dw
(`circulation.py`, docstring, with the components for the paper's metric). Against WarpFactory's
stress-energy on the exported slices at shift 0.02 C, between 8 and 24 m (log `circulation`, part 1):

| C | largest flux, formula / rho0 | solver / rho0 | rms difference / largest | largest difference / largest |
|---|---|---|---|---|
| 1/3 | 0.10865 | 0.10865 | 9.8e-6 | 4.1e-5 |
| 1/10 | 0.09322 | 0.09322 | 6.8e-6 | 2.1e-5 |
| 1/30 | 0.09023 | 0.09023 | 6.9e-6 | 2.2e-5 |
| 1/100 | 0.08929 | 0.08929 | 7.0e-6 | 2.2e-5 |

The flux is divergence-free. Its stream function is N^2 r^2 q_r(r) sin^2(theta); the identity
d/dr (N^2 r^2 q_r) = -2 N^2 sqrt(B) r q_theta holds to 1.1e-13 (log `figures`). At the paper's point
(log `circulation`, part 3): the flow turns at 15.32 m; 1.979e50 W = 2.202e33 kg/s go forward inside
that radius and return outside it; the shell's mass, 4.573e27 kg in our replica, passes every
2.08 microseconds.

Speed of the matter relative to the shell, from the timelike eigenvector of the solver's
stress-energy and the observers at rest in the shell (log `circulation`, part 4), on the line at
right angles to the shift:

| C | shift / C | forward | backward |
|---|---|---|---|
| 1/3 | 0.02 | 0.115 c at 12.3 m | 0.085 c at 17.7 m |
| 1/3 | 0.04 | 0.239 c | 0.174 c |
| 1/3 | 0.06 (the paper) | 0.386 c | 0.271 c |
| 1/3 | 0.08 | 0.605 c | 0.388 c |
| 1/3 | 0.09 | 0.861 c | 0.460 c |
| 1/100 | 0.06 | 0.339 c at 12.3 m | 0.275 c at 17.9 m |
| 1/100 | 0.09 | 0.645 c | 0.468 c |

(`flow_cases_fine.csv` gives 0.366 c at the paper's point: that column is the speed relative to the
Eulerian observers of the slicing, who themselves move relative to the shell where the shift is on.)

## 3. The ceiling on the shift, from the 1D profiles

Largest shift with rho + p_n - 2 q.n >= 0 for every direction n, predicted from the 1D construction,
against the threshold in the solver's stress-energy (log `circulation`, part 2) and against warpax's
exact conditions on the local solver (log `local_solver_ceiling`):

| C | predicted / C | WarpFactory slices, interpolated / C | warpax, local solver / C | where |
|---|---|---|---|---|
| 1/3 | 0.0878 | 0.0911 | 0.0911 | 12.3 m, 90 degrees from the shift |
| 1/10 | 0.0961 | 0.0970 | 0.0970 | same |
| 1/30 | 0.0980 | 0.0983 | 0.0984 | same |
| 1/100 | 0.0987 | 0.0988 | 0.0988 | same |

Momentum density at the ceiling (`flow_cases_fine.csv`, columns `max_j_rho0`, `T00_at_j`, C = 1/3):
0.454 rho0 at 0.09 C and 0.505 rho0 at 0.10 C, at 12.5 m, where the energy density is 0.887 rho0.

## 4. The tension along the flow, and materials

Rope law: F(x) = (1 - sqrt(1 - x^2)) / (1 + sqrt(1 - x^2)), x = 2j/rho, the tension over the rest
energy of matter that carries a momentum density j with no stress along the flow. Largest tension
over rest energy in the exported cases against it (log `strength_law`, part 1; `strength_law.csv`):

| shift / C | C = 1/3: measured | rope law | C = 1/100: measured | rope law |
|---|---|---|---|---|
| 0.02 | 0.0154 | 0.0133 | 0.0086 | 0.0102 |
| 0.04 | 0.0303 | 0.0578 | 0.0429 | 0.0438 |
| 0.05 | 0.0475 | 0.0972 | 0.0721 | 0.0721 |
| 0.06 | 0.0715 | 0.1553 | 0.1129 | 0.1117 |
| 0.07 | 0.1432 | 0.2459 | 0.1710 | 0.1677 |
| 0.08 | 0.2805 | 0.4136 | 0.2591 | 0.2517 |
| 0.09 | 0.6965 | 1.0000 | 0.4150 | 0.3967 |

At C = 1/100 the two agree within 0.018 at every shift. The law is one of weak gravity: the tension
is of second order in the shift and competes with the static stresses, which are of the order of
the compactness. At C = 1/3 the measured tension is 0.46 to 0.70 of the law's from 0.04 C upward,
because the static shell is already compressed along the flow, and above it at 0.02 C.

What a material that holds a tension of s times its energy density allows: 2 sqrt(s) of the ceiling,
with the ceiling 0.0988 C and the static requirement C < s / 0.76 (`work/shell/RESULTS.md` section
6): shift at most 0.26 s^1.5 (log `strength_law`, part 2).

| material | s | largest compactness | largest shift |
|---|---|---|---|
| steel | 7e-13 | 9.2e-13 | 4.6e-11 m/s |
| carbon fibre | 4e-11 | 5.3e-11 | 2.0e-8 m/s |
| diamond | 4e-10 | 5.3e-10 | 6.2e-7 m/s |
| graphene | 6e-10 | 7.9e-10 | 1.1e-6 m/s |

## 5. How much a better design could carry

The paper's shell with the shift profile free (cubic B-spline, first-order flux, null condition;
log `best_profile`, part B), checked on the full 3D stress-energy with all four energy conditions
over all observers (warpax on `local_solver.py`; log `local_solver_ceiling`, `ceiling_3d.csv`):

| C | paper's profile: 3D (first order) | best between 10 and 20 m: 3D (first order), gain | best between 8.5 and 21.5 m: 3D (first order), gain |
|---|---|---|---|
| 1/3 | 0.0911 (0.0878) | 0.1452 (0.1483), 1.59 | 0.1934 (0.1990), 2.12 |
| 1/10 | 0.0970 (0.0961) | 0.1523 (0.1531), 1.57 | 0.2020 (0.2035), 2.08 |
| 1/30 | 0.0984 (0.0980) | 0.1535 (0.1538), 1.56 | 0.2035 (0.2039), 2.07 |
| 1/100 | 0.0988 (0.0987) | 0.1538 (0.1540), 1.56 | 0.2039 (0.2040), 2.06 |

All in units of C. The optimal profiles are in `best_profile_strict.csv` and `best_profile_wide.csv`.

Density and shift profile both free, weak field, spherical class g_tx = -v S(r) (log `best_profile`,
part A; linear programme and a two-piece closed form):

| R2/R1 | least 2GM/(c^2 v R1) | largest shift / C |
|---|---|---|
| 1.2 | 13.185 | 0.0910 |
| 1.5 | 7.414 | 0.2023 |
| 2 | 5.705 | 0.3506 |
| 3 | 5.080 | 0.5906 |
| 5 | 4.958 | 1.0084 |
| 20 | 4.958 | 4.0337 |

The paper's shell has 2GM/(c^2 v R1) = 33.3 as published (nominal 2GM/c^2 = R2/3, v = 0.02,
R1 = 10 m) and 2/0.0988 = 20.2 with its own shift profile at its weak-field ceiling (section 3). The
optimum is therefore 5.8 to 6.7 times below the published shell (33.3/5.705, 33.3/4.958), of which
1.6 is the margin of the paper's own profile (33.3/20.2) and 3.5 to 4.1 the design (20.2/5.705,
20.2/4.958). At
R2/R1 = 2 the optimum's g = -r S' rises as r^2 up to 1.258 R1 and falls as 1/r^2 beyond.

These minima take the pressures as negligible, |q| <= rho/2, as they are for a static shell in weak
gravity. For any pressures the dominant energy condition gives |q| <= rho for the observers at rest,
and the same programme then gives half of each minimum: 2.85 at R2/R1 = 2 and 2.48 for any
thickness, 11.7 and 13.4 times below the published shell. That is arithmetic on the bound; no design
with such pressures was built.

Validation of the local solver against WarpFactory's slices over the central plane (log
`local_solver_validate`): largest difference in any component of T, 3.8e-5 rho0 at C = 1/3 and
1.8e-5 at C = 1/100; rms 4e-6 to 5e-6 and 2e-6 to 3e-6; metric components equal to 3e-13.

## 6. The comoving frame and the observers in the cavity

Log `comoving_frame`.

- Alcubierre and Van Den Broeck, constant v, any shape function: the Lie derivative of the metric
  along d/dt + v d/dx vanishes identically (symbolic); numerically 2.8e-17 with warpax's Alcubierre
  metric. Norm of that vector: -1 + v^2 (1 - f)^2 for Alcubierre, -1 + B^2 v^2 (1 - f)^2 for Van Den
  Broeck.
  Largest value over the sample: -0.9900 (v = 0.1), -0.7500 (0.5), -0.1900 (0.9), +3.0000 (v = 2).
- Cavity of the paper's shell: g_tt = -0.5802, g_tx = -0.02, g_xx = 1; flat, with inertial
  coordinates T = sqrt(N0^2 + v^2) t, X = x - v t; t' = t + v x / N0^2 alone removes g_tx there.
- Observer at rest relative to the shell: dx/dt = 0, u_x = -0.0263. Observer with u_i = 0 (the
  paper's eq. 8): dx/dt = 0.02, that is 0.02625 c as measured in the cavity; energy per unit mass
  0.7620. Released at the centre in the construction as built it reaches matter of 0.001 rho0 at
  4.16 m after 0.694 microseconds of far-away time, of 0.1 rho0 at 7.26 m after 1.225, and would turn
  back at 8.39 m if it passed through the matter freely. The metric is uniform to 1e-9 below 3.44 m.
- The observer at rest in the shell has u_x = 0 in the frame in which the shell moves at
  w = v / N0^2 = 0.03447 c.
- Lorentz-boosted Alcubierre metric (the paper's Figure 2): time-independent; shift zero outside,
  g'_tx = v / ((v - 1)(v + 1)) inside; the passengers of the original frame have u^x' = 0 and
  u_x' = -gamma v there.

## 7. Light times

Log `light_time`; coordinate time, which is the time of a far-away clock. On the axis
dt/dx = (sqrt(v^2 S^2 + N^2 B) -/+ v S) / N^2; the difference between the two directions is
2 v times the integral of S / N^2.

| path of 2L through the centre | no shift | shift 0.02: along, against | difference | one-way gain / delay without shift |
|---|---|---|---|---|
| L = 20 m (flat: 133.4 ns) | 180.176 ns | 176.797, 183.637 ns | 6.840 ns | 0.0723 |
| L = 100 m | 801.868 ns | 798.490, 805.330 ns | 6.840 ns | 0.0251 |
| L = 1000 m | 6913.235 ns | 6909.857, 6916.696 ns | 6.840 ns | 0.0140 |

Difference at shift 0.03: 10.260 ns; at 0.04: 13.680 ns. One-way gain at 0.02: 1.025 m, 0.151 of
2GM/c^2 = 6.792 m; delay across the shell (L = 20 m) 14.015 m, 46.750 ns; gain over delay 0.0732.
(Corrected 18 December after the independent check: the first version stopped the integral at the
last sample below 20 m and gave 180.112 ns and 13.996 m.)

Null geodesics through the 3D metric with warpax (L = 100 m, shift 0.02; the metric continued with
the Schwarzschild exterior, from which the construction's own exterior differs by 1.0e-11):

| impact parameter | along | against | difference |
|---|---|---|---|
| 0 | 798.4898 ns | 805.3297 ns | 6.8399 ns |
| 2 m | 798.8517 | 805.8707 | 7.0190 |
| 5 m | 800.8839 | 808.9085 | 8.0245 |
| 8 m | 805.4142 | 815.6489 | 10.2347 |

On the axis the geodesic integration and the formula agree to all printed digits. The shift profile
is exactly zero beyond 21.61 m and exactly one below 8.40 m.

Against the paper's 7.6 ns (parts 4 and 5 of the log): the paper's Alcubierre row, 8.0 ns for
R = 15 m, is 2 v 2R / c = 8.006 ns at 0.04 c. For the released shell the integral of S along the axis
is 30.00 m and of S / N^2 51.26 m; 7.6 ns would take 28.48 m at 0.04 c or 56.96 m at 0.02 c. Of the
36 readings listed (2 shifts, 9 weights N^a B^b, far-away or cavity clock; the metric's own four and
the two flat-space values are among them) the closest are 7.971 and 8.006 ns. Other smoothing
settings of the construction give 6.848 ns (3540), 6.880 (1000) and 6.884 (100) at shift 0.02.

The paper reads the time "as measured at the emitting points". On the clock of an emitter at rest
at radius R outside the shell the difference is N(R) times the far-away value (shift 0.02; twice
that at 0.04):

| R | 21.61 m | 25.84 m | 30 m | 40 m | 100 m | 1000 m | far away |
|---|---|---|---|---|---|---|---|
| difference | 5.668 ns | 5.873 | 6.016 | 6.232 | 6.604 | 6.817 | 6.840 |

7.6 ns would take a clock rate of 1.111 at shift 0.02 or 0.556 at 0.04; the clock rates of the
construction lie between 0.7617 (cavity) and 1.

The three reference rows of the paper's Table 1 at 0.04 c (log `table1_rows`; `table1_rows.py` has
the two readings written out). Reading A: the metric's original form, shift inside the bubble.
Reading B: the comoving form as coded in WarpFactory, closed loop. The range is over the wall
parameter of the shape function, 0.25 to 20 per metre, which the paper does not give:

| Row | printed | reading A | reading B |
|---|---|---|---|
| Alcubierre, R = 15 m | 8.0 ns | 8.02 | 8.02 to 8.03 |
| Van Den Broeck, R1 = 10 m, R2 = 15 m, alpha = 0.1 | 9.1 ns | 9.11 to 9.14 | 7.97 to 8.01 |
| Modified Time, R = 15 m, A = 2 | 6.7 ns | 27.2 to 32.2 | 6.22 to 7.98 (6.65 at 1/3 per metre) |

No one of the two readings gives all three rows.

Gain against delay for any spherical design of the class of section 5, weak field (log
`delay_bound`). The delay between -R2 and R2 against the same stretch of flat space in the areal
radius is 2GM/c^2 + 4 * integral of G m(r) / (c^2 r) dr: 1.000 times 2GM/c^2 for a thin shell at R2,
1.469 times for a uniform shell with R2/R1 = 2 (formula and direct quadrature of the potential agree
to all printed digits). Against the exact light time through the released construction the formula
is 0.9 % low at C = 1/100 and a factor 1.42 low at C = 1/3. Largest one-way gain over all designs:

| R2/R1 | gain / (2GM/c^2), linear programme | gain / delay, linear programme | gain / delay, best of a three-piece family |
|---|---|---|---|
| 1.2 | 0.1663 | 0.1426 | 0.1426 |
| 1.5 | 0.3306 | 0.2476 | 0.2476 |
| 2 | 0.4916 | 0.3246 | 0.3246 |
| 3 | 0.6494 | 0.3762 | 0.3762 |
| 5 | 0.7753 | 0.3991 | 0.3991 |
| 10 | 0.8734 | 0.4061 | 0.4061 |
| 100 | 0.9789 | 0.4073 | 0.4073 |
| 1000 | 0.9963 | 0.4073 | 0.4073 |

The programme's value does not change between 500 and 3000 cells (0.40734 at R2/R1 = 100). The
family is g rising as r^2, constant, falling as 1/r^2. The paper's shell itself, exactly: gain
1.025 m, delay 14.015 m, ratio 0.0732; strong field raises its gain by 1.71 and its delay by 1.42
against the weak-field formulas.

## 8. Free-fall orbits against the required flow

Log `swarm_orbits`; files `swarm_orbits_summary.csv` and `swarm_orbits_bins.csv`; checks in log
`swarm_orbits_check`. Method: `swarm_orbits.py` and note 19 section 7. Every entry is a share of the
flow the shift requires, in percent: in sample (weights chosen and scored on the whole run), and in
brackets out of sample (chosen on one half of every orbit's history, scored on the other, both ways,
averaged). "Kept": orbits that stay within 0.3 m of the matter (4.16 to 25.84 m) with the mass-shell
constraint conserved to 1e-5. At the paper's point the required flow corresponds to a mean speed of
0.1208 c for the whole shell (integral of |q| over integral of rho).

Main case: compactness 1/3, shift 0.02 (0.06 C), 12,000 random orbits and 600 near the closed ones,
120,000 steps of 0.5 m, sample 1, shift on.

| Orbits (label in the file) | Kept | Total | Supplied | Pattern | Energy used, supplied / pattern fit |
|---|---|---|---|---|---|
| random first 750 | 731 | 7.7 (7.0) | 7.3 (7.0) | 5.2 (5.1) | 60 % / 51 % |
| random first 1500 | 1456 | 8.5 (7.7) | 7.8 (7.3) | 5.6 (5.2) | 60 % / 48 % |
| random first 3000 | 2916 | 8.9 (8.1) | 9.6 (9.0) | 7.2 (6.7) | 65 % / 56 % |
| random first 6000 | 5841 | 11.1 (8.9) | 11.0 (9.8) | 8.4 (8.0) | 69 % / 58 % |
| random only | 11668 | 12.6 (7.5) | 12.0 (6.9) | 8.7 (7.7) | 68 % / 58 % |
| all | 12157 | 13.3 (6.9) | 12.6 (5.4) | 8.7 (7.7) | 67 % / 58 % |

All cases (3,000 random orbits and 600 near the closed ones unless the first row of a case says
otherwise; steps of 0.5, 0.9, 1.6 and 2.5 m at compactness 1/3, 1/10, 1/30 and 1/100; with the shift
off the unit is the flow the case's shift would require):

| Compactness | Shift / C | Sample | Steps | Shift | Orbits | Kept | Total | Supplied | Pattern |
|---|---|---|---|---|---|---|---|---|---|
| 0.3333 | 0.06 | 1 | 120000 | on | all | 12157 | 13.3 (6.9) | 12.6 (5.4) | 8.7 (7.7) |
| 0.3333 | 0.06 | 1 | 120000 | on | random only | 11668 | 12.6 (7.5) | 12.0 (6.9) | 8.7 (7.7) |
| 0.3333 | 0.06 | 1 | 120000 | off | all | 12600 | 5.9 (-1.7) | 2.2 (-1.9) | 0.5 (-6.3) |
| 0.3333 | 0.06 | 1 | 120000 | off | random only | 12000 | 5.8 (-1.2) | 2.0 (-3.1) | 0.5 (-4.8) |
| 0.3333 | 0.06 | 1 | 60000 | on | all | 3406 | 11.9 (5.9) | 11.3 (3.6) | 7.7 (4.8) |
| 0.3333 | 0.06 | 1 | 60000 | on | random only | 2918 | 9.8 (6.5) | 10.4 (4.8) | 7.6 (5.4) |
| 0.3333 | 0.06 | 1 | 60000 | off | all | 3600 | 3.7 (-3.0) | 1.8 (-2.3) | 0.3 (-6.2) |
| 0.3333 | 0.06 | 1 | 60000 | off | random only | 3000 | 1.9 (-2.2) | 0.9 (-1.8) | 0.3 (-1.4) |
| 0.3333 | 0.06 | 1 | 240000 | on | all | 3403 | 11.5 (6.5) | 11.3 (8.1) | 7.1 (6.8) |
| 0.3333 | 0.06 | 1 | 240000 | on | random only | 2916 | 8.0 (7.4) | 9.4 (9.2) | 7.1 (7.0) |
| 0.3333 | 0.06 | 1 | 240000 | off | all | 3600 | 4.3 (-1.9) | 1.4 (-0.9) | 0.1 (-6.3) |
| 0.3333 | 0.06 | 1 | 240000 | off | random only | 3000 | 0.5 (-1.2) | 0.4 (-0.8) | 0.1 (-0.6) |
| 0.3333 | 0.06 | 2 | 120000 | on | all | 3395 | 11.4 (5.3) | 10.6 (5.0) | 7.2 (5.6) |
| 0.3333 | 0.06 | 2 | 120000 | on | random only | 2911 | 10.1 (6.8) | 9.7 (4.9) | 7.2 (5.8) |
| 0.3333 | 0.06 | 2 | 120000 | off | all | 3600 | 4.4 (-2.1) | 1.8 (-1.9) | 0.3 (-4.7) |
| 0.3333 | 0.06 | 2 | 120000 | off | random only | 3000 | 2.8 (-3.0) | 1.6 (-0.7) | 0.2 (-3.0) |
| 0.3333 | 0.02 | 1 | 120000 | on | all | 3533 | 21.3 (0.6) | 15.4 (1.5) | 6.7 (2.1) |
| 0.3333 | 0.02 | 1 | 120000 | on | random only | 2991 | 15.2 (13.5) | 11.7 (9.2) | 6.7 (5.8) |
| 0.3333 | 0.02 | 1 | 120000 | off | all | 3600 | 14.1 (-5.1) | 4.1 (-3.6) | 0.7 (-16.9) |
| 0.3333 | 0.02 | 1 | 120000 | off | random only | 3000 | 8.4 (4.8) | 1.5 (-2.5) | 0.5 (-5.8) |
| 0.3333 | 0.09 | 1 | 120000 | on | all | 3304 | 9.5 (5.1) | 9.1 (6.8) | 6.5 (5.8) |
| 0.3333 | 0.09 | 1 | 120000 | on | random only | 2848 | 8.3 (7.8) | 8.5 (8.3) | 6.4 (5.9) |
| 0.3333 | 0.09 | 1 | 120000 | off | all | 3600 | 3.1 (-1.1) | 1.1 (-1.3) | 0.2 (-3.4) |
| 0.3333 | 0.09 | 1 | 120000 | off | random only | 3000 | 1.9 (1.1) | 0.5 (-0.4) | 0.1 (-1.1) |
| 0.1000 | 0.06 | 1 | 120000 | on | all | 3591 | 2.2 (1.8) | 2.3 (2.1) | 1.8 (1.3) |
| 0.1000 | 0.06 | 1 | 120000 | on | random only | 2991 | 2.2 (1.8) | 2.3 (2.1) | 1.8 (1.4) |
| 0.1000 | 0.06 | 1 | 120000 | off | all | 3600 | 0.2 (0.0) | 0.3 (-0.2) | 0.2 (-0.3) |
| 0.1000 | 0.06 | 1 | 120000 | off | random only | 3000 | 0.2 (0.0) | 0.3 (-0.2) | 0.2 (-0.1) |
| 0.0333 | 0.06 | 1 | 120000 | on | all | 3599 | 0.7 (0.5) | 0.9 (0.7) | 0.6 (0.5) |
| 0.0333 | 0.06 | 1 | 120000 | on | random only | 2999 | 0.7 (0.5) | 0.9 (0.7) | 0.6 (0.5) |
| 0.0333 | 0.06 | 1 | 120000 | off | all | 3600 | 0.1 (-0.0) | 0.3 (0.1) | 0.2 (-0.1) |
| 0.0333 | 0.06 | 1 | 120000 | off | random only | 3000 | 0.1 (-0.0) | 0.3 (0.1) | 0.2 (-0.1) |
| 0.0100 | 0.06 | 1 | 120000 | on | all | 3600 | 0.2 (0.2) | 0.3 (0.2) | 0.2 (0.1) |
| 0.0100 | 0.06 | 1 | 120000 | on | random only | 3000 | 0.2 (0.2) | 0.3 (0.2) | 0.2 (0.1) |
| 0.0100 | 0.06 | 1 | 120000 | off | all | 3600 | 0.1 (0.0) | 0.1 (-0.1) | 0.1 (-0.1) |
| 0.0100 | 0.06 | 1 | 120000 | off | random only | 3000 | 0.1 (0.0) | 0.1 (-0.1) | 0.1 (-0.1) |

Main case by radius, random orbits only, out of sample, in percent of the required total (the bins
file holds the same for every case and subset):

| From, m | To, m | Required | Delivered, supplied fit | Delivered, pattern fit |
|---|---|---|---|---|
| 4.16 | 5.52 | 0.0 | 0.0 | 0.0 |
| 5.52 | 6.87 | 0.0 | 0.0 | 0.0 |
| 6.87 | 8.23 | 0.0 | -0.1 | -0.0 |
| 8.23 | 9.58 | 0.2 | -0.3 | -0.0 |
| 9.58 | 10.94 | 2.4 | 1.0 | 0.4 |
| 10.94 | 12.29 | 11.5 | 1.1 | 1.2 |
| 12.29 | 13.65 | 17.6 | 1.1 | 1.1 |
| 13.65 | 15.00 | 12.0 | 1.0 | 1.1 |
| 15.00 | 16.36 | 8.5 | 2.2 | 1.3 |
| 16.36 | 17.71 | 21.9 | 3.1 | 1.7 |
| 17.71 | 19.06 | 20.4 | 0.4 | 1.1 |
| 19.06 | 20.42 | 5.2 | 2.4 | 0.6 |
| 20.42 | 21.77 | 0.1 | -4.1 | 0.1 |
| 21.77 | 23.13 | 0.0 | 0.0 | 0.0 |
| 23.13 | 24.48 | 0.0 | 0.0 | 0.0 |
| 24.48 | 25.84 | 0.0 | 0.0 | 0.0 |

Readings. Library size: the in-sample supplied share rises from 7.3 to 12.0 % between 750 and 12,000
random orbits; the out-of-sample one from 7.0 to 9.8 % at 6,000 and back to 6.9 % at 12,000. Run
length, same 3,000 orbits: 10.4 (4.8), 9.6 (9.0), 9.4 (9.2) at 60,000, 120,000 and 240,000 steps.
Shift: 11.7 (9.2), 9.6 (9.0), 8.5 (8.3) at 0.02, 0.06, 0.09 C. Compactness: 9.6 (9.0), 2.3 (2.1),
0.9 (0.7), 0.3 (0.2), which is 0.28, 0.22, 0.24 and 0.25 times the compactness at the mid values.
Shift off: at most 2.2 % in sample and never above 0.1 % out of sample for the supplied measure at
0.06 C.

Checks (log `swarm_orbits_check`): orbit integration against warpax's integrator, 8 orbits over
2000 m, largest distance 2.6e-6 m; averaging against a NumPy recomputation on warpax's paths, 24
orbits over 2000 m, largest difference over largest entry 4.8e-9 for the energy per bin, 4.1e-4 for
the flux per bin and 7.3e-4 for the flow along the required direction (the run's frame is first
order in the shift, (0.02/0.76)^2 = 7e-4); with the required direction interpolated linearly
instead of by the run's spline the last changes by 10 % for an orbit between 21.61 and 21.68 m,
where the required flux vanishes; each programme against its dual, equal to 5e-8.

## 9. Which statement rests on what

| Statement | First implementation | Second |
|---|---|---|
| Flux law and circulation | analytic formula (`circulation.py`) | WarpFactory's stress-energy, rms 1e-5 |
| Ceiling of the paper's profile | 1D prediction | WarpFactory slices; warpax on the local solver |
| Ceilings of the optimised profiles | first-order linear programme | warpax on the local solver, full 3D stress-energy |
| Weak-field mass bound | linear programme | two-piece closed form (equal to five digits up to R2/R1 = 5) |
| Tension along the flow | rope law | WarpFactory's stress-energy, within 0.018 at C = 1/100 |
| Light times | closed formula on the axis | geodesic integration with warpax |
| Gain against delay, weak field | linear programme over all designs | best member of a three-piece family of designs: equal to four digits |
| Reference rows of the paper's Table 1 | closed integrals, two readings | none |
| Killing vector | symbolic | numeric with warpax's Alcubierre metric |
| Orbit integration | this folder's Hamiltonian integrator | warpax's geodesic integrator, 2.6e-6 m over 2000 m |
| Orbit averaging | this folder's run (closed forms, first order in the shift) | NumPy on warpax's paths from the four-dimensional definitions, 24 orbits: energy per bin 5e-9, flux per bin 4e-4 of the largest entry |
| Linear programmes for the mixtures | primal (HiGHS) | their duals, written out separately: equal to 5e-8 |
| Orbit experiment as a whole (library, bins, run length) | one design | controls only (section 8) |
| Complete swarm test | principal pressures and trace in the rest frame of the matter | smallest eigenvalue of the matrix T^ab and the trace from the exported components: within 0.02 % of the cells (fine run), 0.03 % (coarse) |
| Static tension | 1D profiles | `work/shell/RESULTS.md` section 3 has the same tension, -0.009 rho0 at 19.1 m |
| Clock rate Z along the axis (section 10) | 1D replica | WarpFactory's g_tt in 592 cells beside the axis: within 1.1e-8 |
| Energy flux along the axis (section 10) | flux law on the replica | WarpFactory's stress-energy in 560 cells beside the axis: within 1.8e-4 of the largest flux; direction as the law gives it in all 280 cells that carry more than 0.001 of the largest |
| Speed of the frame without flux on the axis, and the stress along the axis in it (section 10) | the law with the 1D profiles | rest frame and eigenvalues of WarpFactory's stress-energy in the same cells: 0.1118 against 0.1114 c and 0.0497 against 0.0495 at 14.3 m |
| A perfect fluid around an empty cabin on the axis, steady flows without swirl (section 10) | a derivation (note 19, section 8), with one case open in general relativity | no computed solution; re-derived in the independent checks (note 19, section 12); its equation for Z holds on the replica to 6.7e-6 and symbolically on a rotating frame; its two uses of the maximum principle were tried on 3,000 Newtonian bodies |

## 10. A perfect fluid around an empty cabin (added 18 December)

Log `fluid_bernoulli`; figure `fluid_bernoulli.png`. The argument, its conditions, the case it
leaves open and what it does not cover are in note 19, section 8; this section holds the numbers.
In a stationary spacetime a perfect fluid in steady flow keeps h Γ Z constant along each flow line
(Bernoulli's theorem): h is the enthalpy per unit rest mass, Γ the Lorentz factor of the fluid for
observers at rest relative to the shell, and Z = sqrt(-g_tt) the rate of a clock at rest. Where a
smooth free inner face meets the axis the fluid is at rest at zero pressure, so if Z rises from
that point into the wall, the fluid next to it would need a negative pressure.

**Z on the axis**, C = 1/3 (log, part 1; in the paper's metric Z = N(r) whatever the shift):

| r [m] | Z | Z / Z(cavity) − 1 | density / peak |
|---|---|---|---|
| 3.40 | 0.761735 | 9.4e-10 | 0.0000 |
| 4.16 | 0.761735 | 8.7e-8 | 0.0010 |
| 8.40 | 0.762001 | 3.5e-4 | 0.2331 |
| 10.00 | 0.763119 | 1.8e-3 | 0.5064 |
| 12.30 | 0.768144 | 8.4e-3 | 0.8685 |
| 15.00 | 0.779642 | 2.35e-2 | 1.0000 |
| 17.70 | 0.797092 | 4.64e-2 | 0.8685 |
| 20.00 | 0.815460 | 7.05e-2 | 0.5063 |
| 21.61 | 0.828729 | 8.80e-2 | 0.2316 |
| 25.84 | 0.858569 | 1.271e-1 | 0.0010 |
| 30.00 | 0.879544 | 1.547e-1 | 0.0000 |
| 50.00 | 0.929601 | 2.204e-1 | 0.0000 |

The matter (density above 0.001 of the peak) lies between 4.16 and 25.84 m; dZ/dr there is between
2.7e-7 and 8.3e-3 per metre. Z exceeds its cavity value by 1e-9 from 3.41 m, by 1e-6 from 4.89 m
and by 1e-3 from 9.37 m.

**The same from WarpFactory** (part 2): sqrt(-g_00) in the 592 cells within 0.15 m of the axis
differs from the replica's Z by at most 1.1e-8 at shifts 0, 0.02 and 0.03, and g_00 is identical at
the three shifts. Over the whole exported plane at the paper's point Z runs from 0.761735 to
0.914984 (at 41.72 m, the corner of the plane) and never falls from one cell to the next in radius.

**The energy flux along the axis** at the paper's point (part 3). From the law: outward at the
front, largest at 14.30 m, above 0.001 of the largest from 6.46 m (Z = 0.7618) to 20.41 m
(Z = 0.8189), nowhere inward. From WarpFactory's stress-energy in the 560 cells within 0.15 m of
the axis, 280 at the front and 280 at the rear: within 1.8e-4 of the largest flux of the law. Of
the 280 on each side, 140 carry more than 0.001 of the largest flux; in all 140 at the front it
points outward and in all 140 at the rear inward. The sideways part, which the law makes
proportional to the sine of the polar angle, is within 1.1e-5 of the law's value in these cells.

**Speeds and stresses on the axis** (part 4). Each row is one pair of cells of the slice, 0.1 m
beside the axis at +x and −x, and the law at the radius r of those cells. "Speed" is that of the
frame in which no energy flows: from the law with the 1D profiles, u/(1 + u^2) = q/(rho + p_r), and
from the timelike eigenvector of WarpFactory's stress-energy. A perfect fluid with the shell's
energy density and radial stress would move at that speed. "Stress" is the stress along the axis
over the energy density in that frame, positive for compression.

| x [m] | r [m] | flux / largest | speed, law [c] | speed, WarpFactory, front and rear [c] | Z / Z(inner face) − 1 | 1/Γ − 1 | stress, law | stress, WarpFactory, front and rear |
|---|---|---|---|---|---|---|---|---|
| 6.1 | 6.1008 | 0.0006 | 0.0024 | 0.0024, 0.0024 | +0.0000 | −0.0000 | −0.0000 | +0.0000, +0.0000 |
| 8.5 | 8.5006 | 0.0085 | 0.0038 | 0.0039, 0.0039 | +0.0004 | −0.0000 | +0.0389 | +0.0389, +0.0389 |
| 10.1 | 10.1005 | 0.0457 | 0.0093 | 0.0093, 0.0093 | +0.0020 | −0.0000 | +0.0901 | +0.0901, +0.0901 |
| 12.3 | 12.3004 | 0.6009 | 0.0745 | 0.0742, 0.0742 | +0.0084 | −0.0028 | +0.0825 | +0.0822, +0.0822 |
| 14.3 | 14.3003 | 1.0000 | 0.1118 | 0.1114, 0.1114 | +0.0188 | −0.0063 | +0.0497 | +0.0495, +0.0495 |
| 14.9 | 14.9003 | 0.9730 | 0.1086 | 0.1082, 0.1082 | +0.0228 | −0.0059 | +0.0443 | +0.0442, +0.0442 |
| 15.1 | 15.1003 | 0.9536 | 0.1065 | 0.1062, 0.1062 | +0.0242 | −0.0057 | +0.0428 | +0.0427, +0.0427 |
| 17.7 | 17.7003 | 0.3407 | 0.0444 | 0.0444, 0.0444 | +0.0464 | −0.0010 | +0.0293 | +0.0293, +0.0293 |
| 20.1 | 20.1002 | 0.0039 | 0.0009 | 0.0009, 0.0009 | +0.0716 | −0.0000 | +0.0106 | +0.0106, +0.0106 |
| 21.1 | 21.1002 | 0.0000 | 0.0000 | 0.0000, 0.0000 | +0.0825 | −0.0000 | +0.0044 | +0.0044, +0.0044 |

The inner face is taken at the inner edge of the matter, 4.16 m. Bernoulli requires
Z / Z(inner face) ≤ 1/Γ: the sixth column would have to be at or below the seventh, and it is above
it in every row. The largest speed needed is 0.1119 c at 14.22 m (Lorentz factor 1.0063): there Z
would have to be at most 0.9937 of its value at the inner face and is 1.0183 of it. At the end of
the flow along the axis, 20.41 m, it is 1.0750 of it. The enthalpy that Bernoulli would give a
fluid starting at rest and without pressure at the inner face, h/h0 = Z(inner face)/(Γ Z), is
0.9758 at 14.22 m and 0.9302 at 20.41 m. A value below one means a negative pressure; for a liquid
of fixed density, h/h0 − 1 is the pressure as a share of the rest energy density. Of that
shortfall a fluid at rest would have −0.0180 and −0.0698, and the motion adds −0.0062 and −0.0000.
With the inner face taken at 10 m instead: Z is 1.0165 and 1.0730 of its value there, and h/h0 is
0.9776 and 0.9319. The paper's own matter, between 6.46 and 20.41 m on the front row of cells: its
stress along the axis in the frame without flux runs from +0.0005 to +0.0985 of the energy density
(compression), and the rope-law term u^2 of section 4 is at most 0.0124 there.

**The rise of Z through the wall at the four compactnesses** (part 5, 1D replica):

| C | Z at the inner edge of the matter | Z at 10 m | Z at 20 m | Z at the outer edge | Z(20 m)/Z(10 m) − 1 | Z(outer)/Z(inner) − 1 | smallest dZ/dr in the matter [1/m] |
|---|---|---|---|---|---|---|---|
| 1/3 | 0.761735 | 0.763119 | 0.815460 | 0.858569 | 0.06859 | 0.12712 | 2.74e-7 |
| 1/10 | 0.933841 | 0.934223 | 0.948283 | 0.959761 | 0.01505 | 0.02776 | 1.01e-7 |
| 1/30 | 0.978371 | 0.978496 | 0.983054 | 0.986769 | 0.00466 | 0.00858 | 3.52e-8 |
| 1/100 | 0.993554 | 0.993591 | 0.994946 | 0.996049 | 0.00136 | 0.00251 | 1.07e-8 |

**What a perfect fluid would need instead, in the paper's geometry** (part 6). Equal Z at the two
ends of the axis line through the wall, where Z is 0.7617 and 0.8586 at 4.16 and 25.84 m (ratio
1.1271) and 0.7631 and 0.8155 at 10 and 20 m (ratio 1.0686). Or a cabin that is not empty: an
enthalpy at the inner face 1.069 to 1.127 times its zero-pressure value before any motion is
counted, which is a pressure of 0.017 to 0.032 of the rest energy density for an ideal gas of
index 4/3, 0.034 to 0.064 for index 2, and 0.069 to 0.127 for a liquid of fixed density. Or fluid
that reaches the wall already moving, with a Lorentz factor of 1.069 to 1.127, that is 0.35 to
0.46 c. The negative pressures above against graphene's strength over rest energy, 6e-10
(`work/shell/RESULTS.md` section 6): 4.0e7 and 1.2e8 times.

**Checks of pieces of the argument for a body made of fluid** (part 7; note 19, section 8, steps 3
to 5). None of them is a fluid solution.

a. The equation for Z at zero shift, D^2 Z = 4 pi Z (rho + p_r + 2 p_t), holds on the replica to
6.7e-6 of its largest value between 3 and 28 m.

b. Its twist term, on a frame rotating at angular velocity Ω in flat space (symbolic, sympy):
D^2 Z + (Z^3/4) f_ij f^ij = 0, with D^2 Z = −2 Ω^2/Z^3 and f_ij f^ij = 8 Ω^2/Z^6.

c. The size of the twist term against the matter term in the paper's geometry at the paper's
point, to leading order in the shift, N^2 v^2 s'^2 sin^2(theta) / (8 pi B (rho + p_r + 2 p_t)) with
s = S/N^2: zero on the axis, largest abeam, 0.0071 at 14.81 m; 1.3e-4 at 11.0 m and 1.9e-3 at
12.3 m. It grows with the square of the shift.

d. The example that limits the local argument for a flat cabin (step 4): w = 6 b^2 d^3 − d^5,
with b the distance from the axis and d the depth below a flat face, has the Laplacian
4 d (9 b^2 + d^2), which is zero on the face and positive below it, has value 0 and slope 0 on the
face, and is −d^5 on the axis. A density that vanishes on the face can leave the potential on the
axis below its value on the face. (The example is from the third independent check. The one used
before it, b^2 d^2/2 − d^4/6, has a Laplacian that vanishes on the axis and not on the face.)

e. The two uses of the maximum principle, in Newtonian gravity (G = 1), on a spherical cabin of
radius 1 in a uniform shell from 1 to 2 of mass 1, with two caps (uniform balls on the axis,
outside the cabin) and a thin ring in the equatorial plane. For the shell alone the potential is
constant on the face, its slope into the wall is zero, and its second derivative just inside the
wall is 0.4285 against 4 pi rho = 0.4286.

| caps: mass, centre, radius | ring: mass, radius | potential at the pole minus its largest value on the face | slope of the potential at the pole, into the wall | potential at the pole minus its largest value on the sphere r = 2 |
|---|---|---|---|---|
| 1.0, 1.5, 0.5 | none | −1.29060 | −3.83999 | −1.74286 |
| 0.3, 1.5, 0.5 | none | −0.38718 | −1.15200 | −0.62286 |
| none | 1.0, 1.5 | 0 | +0.17068 | −0.29756 |
| none | 0.3, 2.5 | 0 | +0.01537 | −0.16057 |
| 1.0, 1.5, 0.5 | 3.0, 1.5 | −0.87026 | −3.32796 | −1.86626 |
| 1.0, 2.0, 1.0 | 1.0, 1.5 | −0.26751 | −0.71821 | −0.75737 |

In 3,000 random mixtures, each with caps and ring (cap mass 0.001 to 3.2 and ring mass 0.03 to
3.2, uniform in the logarithm; cap centre 1.1 to 2.5 with any radius that keeps the caps outside
the cabin; ring radius 1.2 to 3; seed 1). For step 3, Hopf's lemma at the pole of a cabin that is
not flat: the pole is the highest point of the face in 759, and in none of those does the
potential fail to rise from the pole into the wall (smallest slope +0.00048); the potential falls
from the pole into the wall in 2,005, and in none of those is the pole the highest point of the
face (it lies below the highest point by at least 0.00005); in the other 236 the pole is not the
highest point and the potential rises. For step 5, the whole body: in none of the 3,000 does the
potential at the pole of the cabin reach its largest value on the sphere r = 2, the shell's outer
surface (it stays below by at least 0.14382; caps and ring may reach beyond that sphere, which the
maximum principle allows). The earlier version of this scan, with caps only or ring only in two
thirds of its draws, had 19 informative cases among 1,019 and was replaced after the second
independent check (note 19, section 12).
