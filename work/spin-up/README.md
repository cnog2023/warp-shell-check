# work/spin-up: the paper's shell while its shift is switched on

22 December 2026. The narrative with the quoted claims and every number is in
`../notes/20-switching-the-shift-on.md`; this folder holds the one script behind it.

Inputs: none beyond the repository. The profiles come from `work/shell/replicate_profiles.py` through
`work/shift-matter/circulation.py`, the 3D metric and the spline tables from
`work/shift-matter/local_solver.py`.

| File | What |
|---|---|
| `spin_up.py` | The paper's metric with its shift made a function of time, the shell kept in place, in two histories. First history (the clock rates kept: every moment is one of the paper's solutions). Part 1 (sympy): the cabin stays flat, the motion of a free body, the push on a held body. Part 2: the numbers for the paper's shell. Part 3 (warpax): a free body followed through a switch-on by geodesic integration in the 3D metric, and the push on a held body from warpax's connection. Part 4 (warpax): the stress-energy while the shift changes against a closed form. Part 5: the size of the extra stress in the wall and the fastest change at which the four energy conditions hold, by two routes. Second history (the lapse multiplied by 1 + ε x S(r) while the shift changes): the last line of part 1 (sympy), part 3b (geodesics and the connection), part 4b (what it asks of the wall) and the last two lines of part 5. Part 6: `spin_up.png`. Part 7: how uniform the cabin of the replica is |
| `logs/spin_up.txt` | The printed output, as run for note 20 |
| `spin_up.png` | Figure for the wiki: the cabin during the switch-on in the first history, a free body in both histories, and the push on a held body against the time the switch-on takes |

Command (repository root, Windows):

```
.venv\Scripts\python work\spin-up\spin_up.py
```

Run time about 10 minutes on a laptop CPU (16 logical cores), nearly all of it in part 5. Needs
numpy, scipy, sympy, jax, warpax and matplotlib from `.venv`. The log was written with

```
.venv/Scripts/python work/spin-up/spin_up.py 2>&1 | grep -v "Warning\|B = (1\|findfont" | tr -d '\r' > work/spin-up/logs/spin_up.txt
```

(Git Bash; the filter removes Python's warning lines and matplotlib's font notice). The numbers of
parts 3 to 5 may move in their last digit with the JAX version and the thread count.

Two implementations (rule 4 of `CLAUDE.md`); the table is in note 20, section 9.

- First history: each statement has an exact derivation (sympy or the 3+1 equations) and a run of
  warpax on the 3D replica that knows nothing of the derivation. The fastest pace is found once with
  warpax's stress-energy and its test over all observers, and once from the stationary stress-energy
  plus the closed form, with each condition decided from the eigenvalues of the mixed stress-energy
  tensor. The two routes share warpax's stationary stress-energy, the metric, the grid and the
  threshold; the part that depends on the pace and the test of the conditions are independent.
- Second history: that a body at the centre stays is shown by sympy and by warpax's geodesics. Its
  extra stress has one computation here, and its fastest pace has warpax's stress-energy decided two
  ways. The first independent check, whose code is not kept, computed both with code of its own (note
  20, section 11).

WarpFactory is not used here; the replica metric was compared with WarpFactory's slices in
`work/shift-matter/local_solver.py validate` (note 19).
