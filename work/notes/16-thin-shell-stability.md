# Note 16: the thin-shell stability paper (Idrissov 2026), and what it gives us

9 December 2026. Carlos: "read the stability paper and see if anything we can use." The paper turned
up in the arXiv check of the same day: Anuar Idrissov, "Exact radial stability threshold for a
Minkowski–Schwarzschild thin shell", arXiv:2610.17629v1, 13 October 2026, 6 pages, gr-qc, CC BY 4.0,
"Submitted to Physics Letters B" (arXiv comment); not peer reviewed yet. It rests on two papers that
were fetched and read for the passages that matter here: Pitre, Schneider and Poisson, "Self-gravitating
thin shells are dynamically unstable on all angular scales" (arXiv:2604.05980v1; Idrissov cites it as
Phys. Rev. D 113, 124055, the arXiv record carries no journal reference), and Yang, Bonga and Pan,
"Dynamical Instability of Self-Gravitating Membranes" (arXiv:2207.13754v2, Phys. Rev. Lett. 130,
011402, 2023). Text files in `sources/papers-text/` (`2026_idrissov_...2610.17629.txt`,
`2026_pitre_schneider_poisson_...2604.05980.txt`, `2023_yang_bonga_pan_...2207.13754.txt`); "l. N" is a
line of the named file. Statements are located by line and paraphrased, with short phrases quoted;
the HTML text extraction drops square-root signs, restored here from the papers' own definitions.
Computation: `work/stability/thin_shell_benchmark.py`. Judgements are marked **[mine]**.

## 1. The answer for Carlos

Yes, this one is useful, in four ways.

**It gives our main number a third, independent check.** Idrissov treats the simplest version of the
Fuchs shell: all the matter squeezed into an infinitely thin wall, flat space inside, the field of a
mass outside. For that case the squeeze the wall must carry along its surface follows from a formula,
with no simulation. Our shell is thick, but it can be matched to a thin one through something we had
already measured, the rate of clocks in the cavity. The formula then says the wall's sideways pressure,
added up through its thickness, should be 0.078 of its energy density added up the same way. Our
measurement gives 0.077. The hoop stress now has three routes that agree: the equilibrium identity,
WarpFactory's solver, and the textbook thin-shell conditions.

**It says how stiff the wall must be to hold its size.** A shell that is in balance can still be
unstable, like a pencil standing on its tip. Idrissov derives the exact condition for the simplest
disturbance, the shell breathing in and out: the wall material must be stiff enough, and stiffness is
measured by the speed of sound in it. For our shell at the paper's mass the sound speed must exceed
about 0.37 of the speed of light. In general the squared sound speed, as a fraction of the squared
speed of light, must exceed about 0.24 times the compactness. I re-derived his formula from scratch
and it agrees to 15 digits.

**It points to work showing that a shell like this, if its wall behaves like a fluid, is unstable in a
worse way.** Two other papers (2023 and 2026) show that a thin wall under sideways pressure wrinkles:
any small dent grows, at every scale that was examined, in about the time a stone would take to fall
through the shell, a tenth of a microsecond for ours, or faster for small dents. Friction does not
stop it. The remedies those authors name are a
wall with bending or shear stiffness, that is, a solid rather than a fluid, or a wall thick enough;
and they say the behaviour of a thick wall with unequal pressures, which is exactly our case, is
"currently unknown". So our sentence "no stability analysis exists" needs to become more precise: none
exists for the thick shell of the paper, and the thin fluid version of it has been found unstable in
two independent analyses.

**It corrects one of our own statements.** Working out the density for this note showed that the
paper's shell is about 660,000 times denser than an atomic nucleus, not "at nuclear density" as one
sentence of the draft report says.

What I would do with it: fold the benchmark and the stability findings into the report and the claim
register (done in the working tree, see section 6), and widen the planned elastic-shell session, since
a solid wall is the one remedy the literature leaves open.

## 2. What the paper does

- **The object.** A thin shell of ordinary matter between a flat interior and a Schwarzschild
  exterior, which the abstract calls "the simplest model of a subluminal warp drive" (l. 42-44). The
  introduction places the Fuchs construction in this line, after Bobrick and Martire, and names the
  two questions that remain once exotic matter is gone: what matter can support the shell, and whether
  the shell is stable (l. 62-70).
- **The wall's matter is fixed, not chosen.** With s = sqrt(1 - 2M/a0) (eq. 6), in units G = c = M = 1,
  the junction conditions give surface density sigma0 = (1-s)^2 (1+s)/(8 pi) and surface pressure
  p0 = (1-s)^3 (1+s)/(32 pi s) (eq. 7, l. 169), so p0/sigma0 = (1-s)/(4s) (l. 208). Both are positive.
  The dominant energy condition holds for a0 >= 25M/12 (eq. 14, l. 203-206).
- **Interior clocks.** For a static shell the interior time runs at the rate s relative to the
  exterior time, "a factor set by the compactness" (l. 127-129). This is the reading of note 02 and of
  our letter to the critique's authors: the cavity lapse is not one.
- **Radial stability.** The wall is a barotropic fluid of squared sound speed beta^2 = dp/dsigma,
  assumed between 0 and 1 so that disturbances travel causally, which the paper notes is a requirement
  beyond the energy conditions (l. 186-188). Stability is then "always a lower bound on the stiffness
  of the wall" (l. 238-240): beta^2 must exceed beta_crit^2(s) = (1 + s + s^2 - 3s^3) / (4 s^2 (1 + 3s))
  (eq. 19, l. 241), which equals the slope dp0/dsigma0 along the sequence of static solutions (eq. 22,
  l. 259-261). Setting it to one gives the threshold a_crit = 2.3703931 M (eq. 25, l. 282); inside it
  no causal wall stabilises the shell (l. 284). Far out, almost any wall with some stiffness is radially
  stable (l. 421-424).
- **Not sufficient.** Radial stability "is not enough for viability" (l. 428): Pitre, Schneider and
  Poisson found a growing mode for this configuration at every sampled compactness, adiabatic index and
  multipole from 2 up, and setting the shell in motion cannot remove it, since a boost does not change
  the shell (l. 428-435). The open door: that analysis assumes a perfect fluid, and a wall with shear
  rigidity is not covered by it (l. 438-440).
- **On motion.** The boosted shell is the static one seen from another frame; by the Fuchs paper's own
  test, whether the shift can be removed by a change of coordinates, the thin shell is the degenerate
  member of the class (l. 133-137). Relevant to register row C6: the thin-shell model has no shift, so
  nothing in it tests the paper's shift; the stability results concern the static shell.

## 3. Independent check of the paper's formulas

`thin_shell_benchmark.py` part 1 solves V''(a0) = 0 for beta^2 directly from the effective potential
(eq. 15) with the conservation law (eqs. 9 and 10), without using eq. 19. Result: agreement with eq. 19
to 1.6e-15 at eight radii from 2.2 M to 100 M; the causal threshold comes out at 2.3703931 M with
s* = 0.3952950, the paper's digits; the four values the paper quotes (0.366, 0.123, 0.0465, 0.0162 at
3M, 5M, 10M, 25M) are reproduced. In the weak field beta_crit^2 tends to (3/16)(2M/a0) **[mine, from
expanding eq. 19; checked numerically at 1000 M]**.

## 4. Our shell in the thin-shell mirror

Thick shell: the validated replica at the live script's configuration (`work/shell/replicate_profiles.py`,
`hoop_stress.identity_tangential`). Exterior mass 4.5731e27 kg (GM/c^2 = 3.396 m), cavity clock rate
s = 0.7617 (`work/shell/RESULTS.md` section 3).

| | Thin shell, junction conditions | Our thick shell |
|---|---|---|
| Equivalent radius, from s = sqrt(1 - 2M/a) | a = 4.765 M = 16.18 m | wall from 10 m (2.94 M) to 20 m (5.89 M) |
| Surface density | 1.578e24 kg/m^2 | 1.664e24 kg/m^2, the energy density integrated over proper thickness |
| Tangential pressure over energy density, integrated through the wall | (1 - s)/(4s) = **0.0782** | **0.0774** |
| Proper mass (energy density over proper volume) over gravitational mass | 2/(1 + s) = 1.135 | 1.114 |

The match of 0.0782 with 0.0774 uses the natural weighting, proper thickness, which is how a surface
density is defined. Weighting by coordinate radius gives 0.0816 and weighting by area 0.0463, so the
agreement is to about one percent for the natural choice and within a factor 1.7 for the two others
tried; the wall is half as thick as the shell is wide, so exact agreement is not owed **[mine]**. The
thin shell needs only the mass and the clock rate as inputs. The peak of our tangential pressure, 0.194 of the peak energy density, is a local quantity
that a thin shell has no counterpart for.

The radial-stability bound, evaluated on our shell:

| Where | a / M | Minimum squared sound speed | Minimum sound speed |
|---|---|---|---|
| Equivalent radius | 4.76 | 0.133 | 0.37 c |
| Outer face, 20 m | 5.89 | 0.095 | 0.31 c |
| Inner face, 10 m | 2.94 | 0.39 | 0.62 c |

The equivalent radius is twice a_crit, so a causal wall can hold this shell radially, but only a
relativistically stiff one. Across the compactness scan (same geometry, mass scaled) the bound settles
at beta_crit^2 = 0.24 x compactness; next to it the strength law of `work/shell/RESULTS.md` section 6,
0.76 x compactness. The 0.24 can be checked by hand **[mine]**: in the weak field the bound is
(3/16)(2M/a), and the equivalent radius tends to the radius at which a thin shell of the same mass
gives the same potential in the cavity, 15.56 m for uniform density between 10 and 20 m, so the
coefficient is (3/16)(20/15.56) = 0.241. Both requirements fall in proportion to the compactness, as does the shift the
shell can carry (`work/matrix/RESULTS.md`). For the graphene-ratio shell of the report (compactness
8e-10) the bound is a sound speed above 4 km/s **[mine]**.

Density, for the record: the peak is 1.51e23 kg/m^3, 6.6e5 times nuclear saturation density (2.3e17
kg/m^3, a textbook value). The draft report's limitation "collisionlessness at nuclear density" is
wrong by that factor and is corrected.

Figure: `work/stability/thin_shell_benchmark.png`.

## 5. The non-radial instability, and how far it reaches our shell

- **Yang, Bonga and Pan 2023.** A membrane whose in-plane pressure and surface density have the same
  sign has "a generic warping instability" at high wave numbers (l. 48); in the short-wavelength limit
  the squared frequency is minus (P/sigma0) k^2, so the mode grows when P/sigma0 is positive
  (l. 90-92). Empty-shell models with positive surface density need positive in-shell pressure for
  support and are all unstable in that limit (l. 154). On remedies (l. 159-164): added rigidity
  against warping could cure it; dissipation does not; and replacing the membrane by a shell of matter
  of thickness d can remove the instability if d is large enough, because thickness cuts off the short
  wavelengths, with the remark that the dynamics of matter with anisotropic stress in that case is
  "highly nontrivial and currently unknown" (l. 164).
- **Pitre, Schneider and Poisson 2026.** The object is ours in the thin limit: a thin spherical shell
  enclosing flat spacetime with a Schwarzschild exterior, with unstable modes on "all angular scales"
  (l. 107). The survey is numerical: the unstable mode belongs to the matter modes, whose frequencies
  scale as (M/R^3)^(1/2) (l. 140), its frequency is purely imaginary and positive (l. 141), and it was
  found for multipoles 2, 3 and 4 (l. 141, 792-794) and for every sampled compactness and adiabatic
  index (abstract, l. 100). The Newtonian shell is unstable too (l. 151), so the mechanism is not a
  relativistic subtlety. The wall is a perfect fluid with a polytropic equation of state (l. 110).
  One caveat the authors state themselves: an earlier study of a shell with a de Sitter interior
  (Pani et al.) found no unstable modes; they believe the interior does not matter and that the modes
  were missed there, without showing it (l. 107).
- **Scale for our shell [mine].** (R^3/GM)^(1/2) at the equivalent radius is 1.2e-7 s, twice the light
  crossing time of the radius. A fluid-walled thin shell of this size and mass would leave its shape
  in about a tenth of a microsecond.
- **What transfers and what does not [mine].** Our shell has positive energy density and positive
  tangential pressure (compression) everywhere in the inner wall, the sign combination that drives the
  warping. It is not thin: its wall is half its radius, so the short-wavelength result does not apply
  as it stands, and the low multipoles, where the wavelength exceeds the thickness, are the ones the
  thin-shell result bears on. Nobody has computed the perturbations of a thick shell with anisotropic
  stress; Yang, Bonga and Pan say so. The paper under test calls its shell "stable" without an
  analysis; the literature now says the fluid thin-shell analogue is unstable and names solidity or
  thickness as the possible remedies, undecided.
- **The swarm [mine, not checked against any source].** The orbiting swarm of note 06 is not a fluid,
  so neither paper covers it. Thin, flattened systems of orbiting stars are known in galactic dynamics
  to buckle when the motion within the sheet far exceeds the motion across it (the firehose
  instability). Whether the swarm shell, which is thick but has no radial motion at all, buckles in
  that way is an open question and a reading item.

## 6. What changes in our documents (made in the working tree on 9 December)

- **Register row C7** ("stable"): from "no stability analysis exists" to the three statements above:
  none exists for the paper's thick shell; the thin-shell analogue is radially stable only for a wall
  with sound speed above 0.37 c at the paper's compactness; a fluid thin shell was found unstable at
  every multipole sampled; thickness and rigidity are open.
- **Report**: a third route for the hoop stress in section 4.2; a stability paragraph in section 4.3;
  the interpretation, the register table and the limitations brought in line; the density statement
  corrected.
- **Sources**: three manifest rows and three index rows.
- **The elastic-shell session** (proposed, not started) gains a question: Le's elastic-shell paper
  lists "stability limits" in its arXiv comment; a solid wall with shear rigidity is the remedy the
  thin-shell papers leave open, so the session should read what Le finds on stability and not only on
  equilibrium.

## 7. Open questions

- Is Pitre, Schneider and Poisson published as Idrissov cites it (Phys. Rev. D 113, 124055)? The arXiv
  record shows no journal reference on 9 December 2026.
- The disagreement between Pitre, Schneider and Poisson and Pani et al. (no unstable mode with a
  de Sitter interior): has anyone resolved it? Not searched; Pani et al. not read.
- Does Le's elastic-shell paper (arXiv:2605.25417v3) treat non-radial stability, and at what stiffness?
- Is there any perturbation analysis of a thick anisotropic shell, or of a thick Einstein-cluster
  shell, in the literature? Not searched.
- Would the paper's authors accept the thin-shell analogue as a model of their shell? A question for
  the Applied Physics letter.
