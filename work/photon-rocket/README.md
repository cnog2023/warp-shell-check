# The field around a body pushed by its own light (22 December 2026)

A first pass. Note: `work/notes/22-pushed-by-its-own-light.md`. Register row C16.

| File | What it is |
|---|---|
| `photon_rocket.py` | Kinnersley's photon rocket with the mass of the paper's shell, as the field outside the shell. Part 1 (sympy): in retarded coordinates the metric is flat for m = 0, and for m(u), a(u) its Einstein tensor is that of light streaming outward with the energy density q = (−dm/du − 3 m a cos θ)/(4π r²) and nothing else. Part 2 (warpax): the same solution in Cartesian coordinates (Kerr–Schild form) for a worldline accelerated in two directions with a changing mass; stress-energy from exact differentiation against the formula, at 400 points, above and below the rate of mass loss at which the light's energy density becomes negative ahead. Part 3: numbers for the shell's mass (least rate of mass loss, fuel for one use of the paper's shift, the light at one gravity) |
| `logs/photon_rocket.txt` | The script's output; the note cites it by line |
| `photon_rocket.png` | Figure for the wiki (Findings, section 19): where the light goes at the least rate, and the fuel against a perfectly directed beam |

Run from the repository root (about one minute):

    .venv\Scripts\python work\photon-rocket\photon_rocket.py

The log was written with

    .venv/Scripts/python work/photon-rocket/photon_rocket.py 2>&1 | grep -v "Warning\|B = (1\|findfont" | tr -d '\r' > work/photon-rocket/logs/photon_rocket.txt

Two implementations: the solution is verified by algebra (sympy) and by warpax's exact
differentiation, in two different coordinate systems. Part 3 is arithmetic from the shell's mass
(`work/shift-matter/circulation.py`, `profile(1/3)`) and has one implementation.

Not here: the wall, the cabin, the shift. The random points of part 2 are fixed by a seed;
their last digits may move between machines.
