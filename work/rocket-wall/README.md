# The wall and the cabin joined to the field of note 22: work in progress

**Status: started 22 December 2026 at 15:49, stopped at Carlos's 16:00 limit. Unchecked, one
implementation, not a finding, not in the report, the register or the wiki.**

| File | What it is |
|---|---|
| `family_sympy.py` | A family of metrics in retarded coordinates that move with the shell, tested symbolically |
| `logs/family_sympy_wip.txt` | Its output (about 1.5 minutes) |

Run: `.venv/Scripts/python work/rocket-wall/family_sympy.py`

The family (units G = c = 1, θ counted from the acceleration, ε the order in the acceleration):

    ds² = −F du² − 2 E du dr − 2 ε A r² sin θ du dθ + r² dθ² + r² sin² θ dφ²
    F = E² (1 − 2μ/r) + 2 ε A E r cos θ − ε² A² r² sin² θ

with E(r), A(r), μ(r, u). Outside the matter E = 1, A = a, μ = m(u): Kinnersley's solution of
note 22. In the cabin E = N0, μ = 0, A constant.

What the log shows so far:

1. In the cabin all 96 Riemann components vanish for any constant A (log l. 1). Rescaling u by N0
   gives flat space in the coordinates of a worldline with acceleration A/N0, so a body held at the
   centre of the cabin would feel A_cabin/N0, and with A = 0 in the cabin everything in it would
   float. This reading is not yet computed (no geodesics, no second implementation).
2. At order zero the Einstein tensor is that of a spherical body, with the terms of a changing
   mass (log l. 2 to 8).
3. At first order in ε it has the components of log l. 9 to 18. With E = 1, A = a, μ = m(u) only
   G^r_u remains, 6 a m cos θ / r², which is the cos θ part of note 22's light (by hand from the log).

Not done, in the order planned:

- E and μ from the replica (`profile(1/3)` in `work/shift-matter/circulation.py`), and order zero
  against the replica's density and pressures.
- The first-order stress-energy in the wall by a second implementation (warpax's exact
  differentiation of the whole metric).
- The loss of mass inside the wall (where the light comes from).
- Profiles A(r) between "no dragging" and "everything floats"; the energy conditions of the whole
  stress-energy in the wall and the largest acceleration for which they hold.
- What passengers feel, and how this relates to note 21's v = N0² u.
- The family has one free function; a general perturbation of this symmetry has more. Whatever
  comes out holds for this family.
- Note, report section, register row, wiki section with a figure, independent check.
