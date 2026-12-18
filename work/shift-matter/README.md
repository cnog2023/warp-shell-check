# work/shift-matter: what the shift needs from the matter, what a better design could carry, and what a passenger gains

17 to 18 December 2026. The tables are in `RESULTS.md` here, the narrative with the quoted claims in
`../notes/19-the-shift-and-its-matter.md`.

Inputs that are not in the repository: the slices of the matrix runs,
`work/matrix/run-fine/slice_f<a>_b<b>.mat` and `work/matrix/run-coarse/...` (git-ignored because of their
size; `gh run download 40411091447 -n matrix-results -D work/matrix/run-fine`, coarse run 40406621961).
Everything else is rebuilt from `work/shell/replicate_profiles.py`.

| File | What |
|---|---|
| `flow_and_tension.py` | Every exported case: the rest frame of the matter in each cell, its speed, its principal stresses, and the test for a swarm of free particles four ways: the trace inequality alone, the test of Part 1 (a rest frame and the trace condition in it), the complete test (that, and no negative principal pressure), and the complete test a second way (the matrix T^ab positive semidefinite and the trace inequality, no rest frame asked for). Writes `flow_cases_fine.csv`, `flow_cases_coarse.csv` |
| `circulation.py` | The exact law for the energy flux a shift requires, written out for the paper's metric; compared point by point with WarpFactory's stress-energy; the shift ceiling predicted from the 1D profiles alone and compared with the solver; how much energy circulates and how fast the matter moves |
| `strength_law.py` | The tension the circulating matter must hold ("rope law") against the measurements of `flow_and_tension.py`; what that leaves for real materials. Writes `strength_law.csv` |
| `swarm_orbits.py` | Can free-falling particles carry the circulation? A library of orbits inside the shell with the shift on, and linear programmes for the best mixture. `check` compares the integration with warpax's, the averaging with a second implementation and each programme with its dual. Writes `swarm_orbits_summary.csv`, `swarm_orbits_bins.csv` and the per-orbit files `swarm_orbits_C*.csv` (git-ignored, regenerable) |
| `best_profile.py` | How much shift a better design could carry. Part A: the least mass for a given shift over all density and shift profiles (weak field, linear programme and closed form). Part B: the paper's own shell with the shift profile free. Writes `best_profile_strict.csv`, `best_profile_wide.csv` (spline coefficients of the optimal profiles) |
| `local_solver.py` | Second implementation: the paper's metric with any shift profile as a JAX function, differentiated exactly by warpax, energy conditions over all observers. `validate` compares with WarpFactory's slices; `ceiling` finds the largest admissible shift for the paper's profile and for the optimised ones. Writes `ceiling_3d.csv` |
| `comoving_frame.py` | Register row C6: the Killing vector of the constant-velocity Alcubierre and Van Den Broeck metrics (symbolic, and numeric with warpax's own metric); the two families of free-falling observers in the shell's cavity; the speed that corresponds to the shift |
| `light_time.py` | Light crossing the shell along and against the shift: exact on the axis, by geodesic integration (warpax) on and off the axis; against the delay from the mass; on a far-away clock and on the clocks of emitters near the shell; 36 readings tried against the paper's 7.6 ns. Writes `light_time_rays.csv` |
| `table1_rows.py` | The three reference rows of the paper's Table 1 (Alcubierre, Van Den Broeck, Modified Time) under two readings of the light-time difference, with the shape function and the comoving forms of WarpFactory's code, for wall parameters from 0.25 to 20 per metre |
| `delay_bound.py` | Weak field: the delay the mass causes across the shell (formula against a direct integral and against the exact light time), and the largest light-time gain a shift can return against it, over all spherical designs of the class: a linear programme, and the best member of a three-piece family of designs |
| `fluid_bernoulli.py` | Added after the first publication. Can a perfect fluid enclose an empty cabin and carry the circulation? Bernoulli's theorem where the axis meets the cabin's face. For the paper's shell, from the 1D replica and from WarpFactory's slices: the clock rate Z along the axis, the energy flux along it, the speed a fluid would need there, the stress the paper's own matter has there, and the rise of Z at the four compactnesses. Its last part checks pieces of the argument for a body made of fluid (note 19, section 8): the equation for Z on the replica and, symbolically, on a rotating frame; the size of its twist term in the paper's geometry; the example that limits the local argument; and the two uses of the maximum principle on Newtonian bodies (a cabin in a shell with caps on the axis and a ring). Needs scipy and sympy, both in `.venv` |
| `figures.py` | `circulation.png`, `strength_law.png`, `best_profile.png`, `light_time.png`, `swarm_orbits.png`, `fluid_bernoulli.png`; with a figure's name as argument it draws that one alone |
| `logs/` | The printed output of every script, as run for `RESULTS.md` |

Commands (repository root, Windows; times on a laptop CPU):

```
.venv\Scripts\python work\shift-matter\flow_and_tension.py work\matrix\run-fine
.venv\Scripts\python work\shift-matter\flow_and_tension.py work\matrix\run-coarse
.venv\Scripts\python work\shift-matter\circulation.py
.venv\Scripts\python work\shift-matter\strength_law.py
.venv\Scripts\python work\shift-matter\best_profile.py
.venv\Scripts\python work\shift-matter\local_solver.py validate
.venv\Scripts\python work\shift-matter\local_solver.py ceiling
.venv\Scripts\python work\shift-matter\comoving_frame.py
.venv\Scripts\python work\shift-matter\light_time.py
.venv\Scripts\python work\shift-matter\table1_rows.py
.venv\Scripts\python work\shift-matter\delay_bound.py
.venv\Scripts\python work\shift-matter\swarm_orbits.py check
.venv\Scripts\python work\shift-matter\swarm_orbits.py 3000 600 120000
.venv\Scripts\python work\shift-matter\fluid_bernoulli.py
.venv\Scripts\python work\shift-matter\figures.py
```

Run times as measured (16 logical cores, CPU only, another job running alongside): `flow_and_tension` 36 s
(fine run) and 10 s (coarse); `circulation` 5 min; `strength_law` under 1 s; `best_profile` 2.3 min;
`local_solver validate` 1.7 min; `local_solver ceiling` 11.5 min; `comoving_frame` 9 s; `light_time` 32 s;
`table1_rows` under 2 s; `delay_bound` 12 s; `swarm_orbits check` 10 s; `swarm_orbits 3000 600 120000` 93 min (174 min on the clock, of which the job stood
suspended for 81); `fluid_bernoulli` 3 s; `figures` 5 s. With no arguments `swarm_orbits.py` runs a small version (600 + 300 orbits,
60,000 steps), a tenth of the work.

`logs/<script>.txt` holds the printed output of each command above as run for `RESULTS.md`, with Python's
warning lines removed. The scripts print the same lines again when rerun; the orbit experiment's numbers move
in the last digit with the JAX version, the linear-programme solver and the thread count. Two things were
changed by hand after the runs, and the scripts now do both themselves: the "written:" lines of five logs
showed absolute paths and now show file names; and in `swarm_orbits_summary.csv` and `swarm_orbits_bins.csv`
the label "random, first N" lost its comma, which had split the column.

Changed on 18 December after an independent check of note 19 (its section 12 has the list):
`flow_and_tension.py` gained the columns `trace_alone`, `trace_fails_with_rest_frame` and
`swarm_complete_second_way`, and its column `swarm_trace_only` is now `rest_frame_and_trace`;
`light_time.py` ends its axis integral at the end point itself (the first version stopped at the last
sample below it, 0.06 ns short across 40 m), no longer states a general bound on the delay, and prints
the emitter-clock readings; `delay_bound.py` and `table1_rows.py` are new. The logs and CSV files of
these four were regenerated; those of the other scripts are unchanged.

Added on 18 December after the first publication: `fluid_bernoulli.py`, its log, and the figure
`fluid_bernoulli.png`. `figures.py` was rerun for it; the other five figures came out unchanged, and
its log gained one line. The addition had independent checks of its own; note 19, section 12, lists
what they changed.

Two implementations (rule 4): the flux law is an analytic formula checked against WarpFactory
(`circulation.py`); every statement about a shift profile other than the paper's is checked with warpax on the
full 3D stress-energy (`local_solver.py`), itself validated against WarpFactory's slices; the light times are a
closed formula and a geodesic integration; the complete swarm test is computed in the rest frame and,
without one, from the eigenvalues of T^ab (`flow_and_tension.py`); the bound on gain against delay is a
linear programme and the best member of a family of designs, and its delay formula is checked against a
direct integral and the exact light time (`delay_bound.py`). `table1_rows.py` has closed integrals only,
no second implementation; it is a reading of a table, not a headline number. In the orbit experiment the integration, the averaging and the linear
programmes each have a second implementation (`swarm_orbits.py check`); its design (library, bins, run length) has
controls but no second version, and it is labelled a search. `fluid_bernoulli.py` takes each of its
numbers for the paper's shell twice, from the 1D replica (with the flux law) and from WarpFactory's
slices: the clock rate, the flux along the axis, the speed of the frame without flux and the stress
along the axis in it. The statement about bodies made of fluid in note 19, section 8, is a
derivation; the script checks pieces of it and computes no fluid solution.
