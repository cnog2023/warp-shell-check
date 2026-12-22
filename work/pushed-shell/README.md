# work/pushed-shell: the paper's shell pushed while its shift grows

22 December 2026. The narrative with the quoted claims and every number is in
`../notes/21-pushing-the-shell.md`; this folder holds the one script behind it.

Inputs: none beyond the repository. The profiles come from `work/shell/replicate_profiles.py` through
`work/shift-matter/circulation.py`, the 3D metric and the spline tables from
`work/shift-matter/local_solver.py`, and the closed form for the stress of first order from
`work/spin-up/spin_up.py` (`make_adm`, `extra_stress`).

| File | What |
|---|---|
| `pushed_shell.py` | One prescribed history: at every moment of the far-away observers' time the metric is the paper's solution as seen by observers it passes at the velocity u(t) (a Lorentz boost), with the shift v(t). Part 1 (sympy): in the cabin a free body keeps its momentum along the axis; a body floats exactly when v = N0² u; without shift it falls back at N0 u; the push on a held body. Part 2: numbers (the speed one use of the shift covers, times at one gravity, force, power and fuel of an ideal light rocket). Part 3 (warpax): free bodies followed by geodesic integration in the 3D metric through a push of 667 ns, with the shift in step, without shift, and without shift but with the wall's clock rates tilted; the push on a held body from warpax's connection. Part 4 (warpax against the closed form of note 20): the stress the history asks for at first order in the pace, in the cabin, in the wall and outside. Part 5 (warpax against the constraint formula): the shell without shift with its centre moved through the time slices, the paper's remark in its section 5.3. Part 6: the figure. Part 7 (warpax and the closed form): the stress of part 4 integrated over spheres in the empty space outside, against the shell's mass times the rate of change of its velocity. Part 8 (warpax): the history with tilted clock rates for loose bodies released off the centre. Part 9, added after the first independent check: the stresses of part 4 on five rays, the momentum density of the moved centre, the cabin's own stress-energy at 19 moments of the fast push, and the integral of part 7 out to 30 km with the exact exterior field |
| `logs/pushed_shell.txt` | The printed output, as run for note 21 |
| `pushed_shell.png` | Figure for the wiki: the pushed shell, a loose body during a fast push in the three cases, and the power of an ideal light rocket against the push |

Command (repository root, Windows):

```
.venv\Scripts\python work\pushed-shell\pushed_shell.py
```

Run time about 2 minutes on a laptop CPU (16 logical cores). Needs numpy, scipy, sympy, jax, warpax
and matplotlib from `.venv`. The log was written with

```
.venv/Scripts/python work/pushed-shell/pushed_shell.py 2>&1 | grep -v "Warning\|B = (1\|findfont" | tr -d '\r' > work/pushed-shell/logs/pushed_shell.txt
```

(Git Bash; the filter removes Python's warning lines and matplotlib's font notice). The numbers of
parts 3, 4, 5, 7, 8 and 9 may move in their last digit with the JAX version and the thread count.

Two implementations (rule 4 of `CLAUDE.md`); the table is in note 21, section 9. Each statement
about the cabin has an exact derivation (sympy) and a run of warpax on the 3D replica that knows
nothing of the derivation. The stress of first order has the closed form of note 20 and warpax's
exact differentiation of the history's metric, on the ray of part 4 and on the spheres of part 7.
The energy density of the moved centre has the constraint formula, the exterior formula and
warpax. Force, power and fuel are arithmetic from the shell's mass and have no second
implementation.

What the script does not do: it has no rocket, no exhaust and no law of motion for the wall; it
does not test the energy conditions in the wall during a push; the stress is sampled on one ray in
part 4 and on five in part 9, from 1 to 39.5 m (the spline tables of the metric end at 40 m).

WarpFactory is not used here; the replica metric was compared with WarpFactory's slices in
`work/shift-matter/local_solver.py validate` (note 19).
