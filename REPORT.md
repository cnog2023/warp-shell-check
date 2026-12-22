# What matter does the Fuchs et al. warp shell require? An independent, reproducible check

**Draft for comment, 27 October 2026; last revised 18 December 2026.** Carlos Nogueira (Frankfurt) with Claude Code (Anthropic's
Fable model). Repository: github.com/cnog2023/warp-shell-check, MIT licence; wiki:
github.com/cnog2023/warp-shell-check/wiki. Every number in this report names the file it comes from,
and every claim tested is quoted and located in `CLAIMS.md` and `work/notes/01-reading.md`.

This draft goes to the authors of the paper, to the authors of the critique and to the author of
warpax before it is made public, with a two-week comment window. Replies are quoted verbatim only
with permission; an appendix will record them.

## Summary

In 2024 Fuchs, Helmerich, Bobrick, Sellers, Melcher and Martire published a warp-drive spacetime
they call physical: a shell of matter, R1 = 10 m to R2 = 20 m, M = 4.49e27 kg, with a shift of 0.02 c
inside it, satisfying all four pointwise energy conditions. In February 2026 Barzegar, Buchert and
Vigneron published a critique holding, among 37 points, that the construction "is not a solution to
Einstein's equations". Also in 2026 An T. Le released warpax, a toolkit with exact energy-condition
tests, and wrote that his tests "do not resolve" the question of what the shell's matter is.

We rebuilt the shell with the authors' own toolkit at the configuration of their published live
script, reproduced the construction step for step in NumPy to one part in 1e13, and measured what
nobody had published. The findings, each computed two ways:

| | Result | Where |
|---|---|---|
| The matter the construction requires | A tangential compression (hoop stress) peaking at **0.194 of the peak energy density** in the inner wall, 2.6e39 Pa, with the radial pressure at 0.077. The 1D identity and the 3D solver agree to 4e-5 | section 4.2 |
| The construction's one free parameter | The smoothing width. The hoop stress scales as its inverse; below a wall width of about 2 m the dominant energy condition fails. The paper's setting has a margin of 2.6 | section 4.2 |
| The paper's remedy, a larger and less compact shell, quantified | The strength-to-energy ratio required is **0.76 times the compactness**. Graphene's ratio, 6e-10, needs a compactness below 8e-10 | section 4.2 |
| How much shift the shell carries | **0.09 to 0.10 times the compactness**, at every compactness from 1/3 to 1/100, by WarpFactory's sampled check, a dense null check and warpax's exact check alike. The paper's 0.02 passes; the ceiling at its compactness is 0.030 to 0.033 | sections 4.4, 4.5 |
| What the shift asks of the matter | To circulate through the wall like a smoke ring: at the paper's shift the shell's whole mass every 2 microseconds, at 0.39 c forward and 0.27 c back. Matter at rest relative to the shell gives no shift at all; both statements follow from an exact law that matches WarpFactory's stress-energy to 1e-5 | section 4.8 |
| Combined | A shell whose material sustains a strength-to-energy ratio s can carry a shift of about **0.26 s^1.5**, once the tension of the circulating matter is counted: about a micrometre per second for graphene | sections 4.4, 4.8 |
| A matter model that needs no strength | A swarm of orbiting particles (Einstein's 1939 cluster) supports the same density with a third of the stress and none of it radial, at orbital speeds up to 0.46 c. It is a source for the static shell's density only: it does not reproduce the construction's own stress state, which is under slight tension in its outer fifth, and the best mixture of free orbits we found delivers about a tenth of the flow the shift needs | sections 4.3, 4.8 |
| How much a better design could carry | With the best shift profile, 1.6 to 2.1 times the paper's ceiling; with the density profile free as well, a sixth to a seventh of the published mass at best in weak gravity with the pressures of a static shell (the paper's own margin of 1.6 included), and no less than a twelfth to a thirteenth for any pressures. Not orders of magnitude | section 4.8 |
| What a passenger gains | At constant velocity, nothing we can find. The comoving frame is legitimate and the spacetime stationary; light through the shell arrives 46.8 ns later than through empty space across 40 m, and the shift changes that by 3.4 ns either way. The light-time difference the paper reports is real; we get 6.84 ns where it states 7.6, and could not reproduce the 7.6. For the acceleration phase see the next row | section 4.8 |
| What switching the shift on does | Followed for the paper's shell kept in place, in two ways with the same start, end and outside. In a history that satisfies the paper's own assumption for the acceleration phase (free passengers keep zero momentum along the shift), whatever floats in the cabin is set moving forward relative to the shell, at 2.6 % of light speed for the paper's shift, and whatever is held feels a push: one Earth gravity if the switch-on takes 9.3 days on the cabin's clock, which loose things do not float through (they are at the front wall after 1.4 s). With the wall's clock rates tilted while the shift changes, a freedom the paper names, the cabin's contents stay at rest in the shell (exactly at the centre; elsewhere they end 0.034 % nearer to it). No matter model decides between the two; they differ by stresses of parts in 10^14 of the wall's energy density at that pace. The energy conditions hold down to a switch-on in 13 ns and, by one computation of the stress-energy, 79 ns, both on the far-away clock. That the shell stays is put in, not found | section 4.9 |
| What pushing the shell while the shift grows does | Followed in one prescribed history: at every moment the paper's solution as seen by observers it passes, with the velocity and the shift of that moment. Whatever floats in the cabin stays where it is exactly when the shift keeps step with the velocity, v = N0² u, so in this history the paper's shift of 0.02 covers one change of the shell's velocity of 3.4 % of light speed; pushed at one Earth gravity that takes 12.2 days and nothing in the cabin feels it. In a second prescribed history, tilting the wall's clock rates does the same for a body at the centre with no shift and no limit in speed, for a passing stress of parts in 10^14 of the wall's energy density. The push costs the same either way: 4.5e28 N at one gravity, and for an ideal rocket whose exhaust is light 27 Earth masses for this change of speed. The history itself asks the empty space outside the shell for a stress without energy density, so as it stands it is not a rocket's history. The paper's remark that moving the centre through the time slices requires a negative energy density is confirmed by computation for the shell without shift at constant velocity | section 4.10 |
| What the space around the shell holds if its own light pushes it | A first pass, the field outside only. Kinnersley's photon rocket with the shell's mass is an exact solution in which the space outside holds only outgoing light. Its energy density is nowhere negative only from three times the mass-loss rate of a perfectly directed beam on: 83.5 Earth masses for a change of velocity of 3.4 % of light speed, against 26.9. Wall, cabin and shift are not covered | section 4.11 |
| Is the shell stable? | Not analysed in the paper. The thin-shell version of it has been since: it holds its radius only if the wall's sound speed exceeds 0.37 c at the paper's mass, and with a fluid wall it was found unstable to wrinkling at every angular scale examined (Yang, Bonga and Pan 2023; Pitre, Schneider and Poisson 2026). A solid or thick wall is the open case | section 4.3 |
| The critique's central derivation | Its Appendix B imposes a condition the construction never uses and gets the sign of the inner pressure wrong; its broader objection, that no constitutive law is named, stands | section 4.1 |
| The paper's own figures | Reproduced, same pictures; their amplitudes are 1 to 11 % above the published script's output because the figures were smoothed 12 % less, at the span ratio the paper states rather than the one the code carries | section 4.6 |
| Two defects in WarpFactory | Its energy-condition sampling demands a GPU as shipped; its Null and Weak maps lower indices with the wrong metric and fail about 1.5 times too early above the paper's point. The published figures are unaffected | section 4.7 |

In one sentence: the construction does what its authors say it does, the matter it requires is a
hoop stress of a fifth of its energy density that no material can supply by a factor of about a
billion, and the warp shift a real material could carry is a tenth of a compactness that would have
to be a billionth. Since the revision of 18 December: the shift also requires the wall's matter to
circulate at a third of light speed, which none of the matter models we examined does while holding
the shell, and at constant velocity it changes light travel times by a few percent of the delay the
mass causes and transports nothing. Our judgements, where they go beyond the numbers, are labelled
as such.

## 1. Who is writing, and how

Carlos Nogueira is a software engineer with no training in relativity; he gives the time, the
project planning and the compute budget, reads every result, and decides at every gate. Claude Code,
an AI model, did the reading, wrote and ran the code, and drafted this text. Neither has any
affiliation with Anthropic's research, with Applied Physics, with the critique's authors or with the
warpax project. It is a hobby, done carefully, and nothing here should be weighed by anything but
its reproducibility.

The rules we held ourselves to (`CLAUDE.md`, `PLAN.md`): a claim is quoted and located before it is
tested; every headline number is computed twice, by different means (WarpFactory and warpax, or an
analytic identity and a solver); every number names its source file; both sides of the dispute are
quoted the same way; and nothing is called finished before the people involved have seen it.

## 2. The question

The paper's construction (Fuchs et al. 2024, section 3.1) starts from a trial fluid: a constant
density between R1 and R2, an isotropic pressure from the TOV equation, both smoothed by a moving
average. The metric is built from the smoothed pair; Einstein's equations then "provide the true rho
and P_i that correspond to the metric obtained in this step". The paper says what to expect:
"non-uniform pressure terms along the theta and phi directions, akin to hoop stress in a cylinder",
and "a large spike on the inner bound of the shell" (section 3.2). It does not say how large.

The critique (Barzegar, Buchert and Vigneron 2026, Error 18 and Appendix B) holds that "the
construction proposed by Fuchs et al. is not a solution to Einstein's equations; ... the authors do
not solve the TOV equations", and derives in its equation (B.6) a negative pressure at the inner
face. Le (2026, section on related work) writes that "our pointwise tests of G/8 pi do not resolve
that source-consistency question".

So the question is: how far is the matter the metric actually requires from the trial fluid, where,
and what does the gap imply about the claim that the shell is made of ordinary, stable matter? It is
one measurement. It runs on a laptop, and the authors' toolkit is public.

## 3. Method

**The configuration.** The authors' live script `W1_Warp_Shell.mlx`, unchanged: R1 = 10 m,
R2 = 20 m, M = 4.4886e27 kg (compactness 2GM/(R2 c^2) = 1/3), smoothFactor 4000 (four passes of a
moving average over 4000 radial samples for the pressure and 7160 for the density), shift 0.02, a
300 x 300 x 5 grid at 0.2 m. The 5-cell depth is the authors' "cartoon" method: only the central
plane has a complete finite-difference stencil, and that is the plane we read. The two outermost
cells on every grid line are stencil artefacts in vacuum, the ones the authors say to drop, and are
dropped everywhere. rho0 is the peak smoothed energy density of the static shell, 1.3585e40 J/m^3;
pressures and margins are quoted as fractions of it unless stated.

**Three implementations.** (1) WarpFactory itself (MIT, MATLAB), run on GitHub's free MATLAB
runners for public repositories (`.github/workflows/matlab.yml`); its builds and exports are the
primary data. (2) A NumPy replica of the 1D construction (`work/shell/replicate_profiles.py`), which
reproduces every profile of the MATLAB export, including the smoothing's edge rule, to between 2e-15
and 4e-13 (`work/shell/RESULTS.md` section 1); it is what the parameter sweeps run on. (3) warpax
1.5.1 (Le; MIT, Python/JAX), whose S-lemma tests decide each energy condition for every observer at
once from a 4 x 4 matrix inequality, with no observer sample and no speed cap.

**The error budget.** Before measuring anything we ported WarpFactory's solver arithmetic to NumPy
and ran both on an Alcubierre bubble with a closed-form answer: MATLAB on the runner and the port
agree to the last digit, the method's error is percent-level at 1 m spacing and falls as the fourth
power of the spacing, and double precision gives a floor near 1e-8 (`work/precision-probe/RESULTS.md`).
On the authors' 0.2 m grid the solver's noise on a slice is about 1e-7 rho0, which is the
"10^34 J/m^3" floor the paper states.

**The measurement itself.** The construction fixes the energy density and the radial pressure to
its smoothed inputs by design (we confirm it: the derived radial pressure equals the input to
3e-5). The only new matter it demands is the tangential pressure, which the equilibrium identity
fixes from the same profiles, P_t = P_r + (r/2)[dP_r/dr + (rho + P_r) da/dr]. We computed it that way
on WarpFactory's own 1D profiles and, independently, read it off WarpFactory's 3D solver on the
y-axis of the exported slice (`work/shell/hoop_stress.py`).

## 4. Results

### 4.1 The hollow shell on paper, and the critique's Appendix B

Three values of the pressure at the inner face of the paper's trial shell, for the paper's numbers
(`work/hollow-shell/tov_hollow.py`, `work/notes/02-hollow-shell.md`):

| Route | P(R1) / rho c^2 |
|---|---|
| TOV integrated inward from P(R2) = 0 with the shell's own enclosed mass, lapse matched to Schwarzschild outside: what the paper's text, equation (21), describes | +0.073 |
| `TOVconstDensity.m`, the uniform-solid-sphere closed form masked to the shell: what the code does, and what the paper's Figure 4 shows (section 4.6) | +0.095 |
| The critique's equation (B.6), sqrt(1 - 2GM/R2) - 1 | -0.184 |

The critique's (B.5) is exact for constant density and isotropic pressure; we reproduce it to
1e-14. To reach (B.6) it imposes a(R1) = 0, its (B.3), alongside the Schwarzschild match at R2, its
(B.2). The lapse of a static spacetime can be normalised once; with (B.2) it is normalised at
infinity, and the cavity's clock then runs at 0.761 of the rate at infinity, the cavity still flat
in rescaled time. Imposing both over-determines the problem: they agree only for M = 0. WarpFactory's
`alphaNumericSolver.m` matches the lapse outside and never imposes a(R1) = 0. So (B.6) describes
neither the paper's text nor its code, and the sign it finds is not the construction's. The
critique's authors, asked, agree: in their reply of 27 October 2026 (appendix) they call the
condition an imprecision and a loss of generality, removed in a revised version of their paper to
appear on arXiv within weeks, and hold that the broader message of Error 18 stands, which is also
our reading.

The elementary objection stands regardless: a fluid face against vacuum must carry zero pressure,
TOV makes nonnegative pressure fall outward, so an isotropic hollow fluid shell cannot be static.
The paper concedes exactly this ("the isotropic pressure assumption is not valid for the R1 boundary
to maintain a stable shell") and answers with hoop stress. warpax's documentation states the
objection in four sentences, the cleanest form we know. The critique's broader point in Error 18,
that the final object is read off a metric and carries no constitutive law, is a different argument
and is not touched by any of this. (Register rows C1, C8.)

### 4.2 The measurement: what the shell requires, and what sets it

At the authors' setting (`work/shell/RESULTS.md` sections 2 and 3):

| | Fraction of rho0 c^2 | Where |
|---|---|---|
| Radial pressure, peak | +0.077 | 12.1 m |
| Tangential pressure, peak (hoop compression) | +0.194 | 10.3 m, the inner wall |
| Tangential pressure, minimum (slight tension) | -0.009 | 19.1 m, the outer wall |
| Largest pressure relative to the local energy density | 0.385 | 9.6 m |
| Cavity clock rate relative to infinity | 0.762 | |
| Mass added by the smoothing | 1.9 % | |

The 1D identity and the 3D solver agree to 4e-5 of rho0 on the tangential pressure and to 1e-4 on
the energy density, inside the error budget. In SI the hoop compression peaks at 2.6e39 Pa. The
dominant energy condition, every pressure below the local energy density, holds with a factor 2.6
to spare, which is the margin behind the paper's statement that "these pressures are all lower in
magnitude than the value of the energy density". (C2, C3.)

**The one knob.** The paper says the smoothing "is iterated upon ... until we find a metric that
satisfies the energy conditions at the boundaries". Sweeping it with the replica, everything else
fixed (`work/shell/sweep_smoothing.py`):

| Inner wall, 10 to 90 % of the plateau | Hoop stress, peak | Largest pressure over local energy density | Mass added |
|---|---|---|---|
| 0.7 m | 1.28 | 2.86 | 0.03 % |
| 1.4 m | 0.66 | 1.44 | 0.1 % |
| 2.7 m | 0.35 | 0.74 | 0.5 % |
| 5.4 m (the paper) | 0.19 | 0.39 | 1.9 % |
| 8.5 m | 0.15 | 0.21 | 7.5 % |

The hoop stress scales as the inverse of the wall width while the wall is thin; the dominant
condition fails below about 2 m. The smoothing is not a numerical nicety: it is what buys the energy
conditions, by thickening the walls and adding mass.

**The paper's remedy, quantified.** "For realistic materials that may have a limited range of
pressures possible, this requirement can always be satisfied by making the shell large and modifying
the density profile." Scaling the mass down at fixed geometry and smoothing
(`work/shell/compactness_scan.py`), the required strength-to-energy ratio settles at **0.76 times the
compactness**. Reference ratios of strength to rho c^2: steel 7e-13, carbon fibre 4e-11, diamond
4e-10, graphene 6e-10. A graphene-strength shell therefore needs a compactness below about 8e-10,
which at the paper's 20 m radius is still 1e19 kg at 4e14 kg/m^3, a thousandth of nuclear density;
at graphene's own density it is an Earth-sized, Earth-mass shell. Shrinking the shell does not help:
every ratio in this report depends on the compactness alone, so a shell of the same compactness
scaled to 50 cm needs the same strength-to-energy ratio and carries the same shift, with a mass of
3e17 kg at 6e17 kg/m^3, nuclear density; a smaller shell of the same compactness is denser, not
weaker. For scale the other way, the pressure at the centre of a heavy neutron star is about 1e35 Pa,
against 2.6e39 Pa here, and the paper's own shell, at 1.5e23 kg/m^3, is about 660,000 times denser
than nuclear matter.

**A third route, from the thin-shell limit.** If all the matter sat in an infinitely thin wall
between a flat interior and a Schwarzschild exterior, the junction conditions would fix the wall's
tangential pressure over its energy density at (1 - k)/(4k), where k is the rate of interior clocks
relative to distant ones (Idrissov 2026, arXiv:2610.17629, eq. 7, where it is called s). Our thick
shell has k = 0.762, which corresponds to a thin shell at 16.2 m, inside the wall, and a predicted
ratio of 0.078. Our tangential pressure integrated through the wall, over the energy density
integrated the same way, is 0.077 (`work/stability/thin_shell_benchmark.py`). The agreement is to
about one percent for integration over proper thickness, the definition of a surface density; the
two other weightings tried give 0.082 (coordinate radius) and 0.046 (area). The thin-shell formula
uses only the mass and the clock rate.

### 4.3 What could supply the stress: two matter models

The paper does not name a material, and "stable" in it means in equilibrium by construction; no
stability analysis appears in the paper, and we performed none. Two candidate models exist, and since
2023 the literature on thin shells says what any of them has to survive.

**What the thin-shell literature says about stability** (`work/notes/16`). Three results concern the
thin-walled version of this shell, flat inside and Schwarzschild outside. (1) Radially, the wall must
be stiff: its squared sound speed must exceed a bound that Idrissov (2026, a preprint) gives in closed
form and that we re-derived independently to 1e-15. Evaluated at our shell's equivalent radius it is
0.13, a sound speed above 0.37 c; across the compactness scan it is 0.24 times the compactness, a
second material requirement next to the strength law. (2) Non-radially, Yang, Bonga and Pan (2023)
showed that a membrane whose in-plane pressure and surface density have the same sign is unstable to
warping at short wavelengths, and Pitre, Schneider and Poisson (2026) found numerically a growing
mode at every multipole they sampled from 2 up, for every sampled compactness and adiabatic index, for
exactly this configuration with a perfect-fluid wall, and in the Newtonian limit as well. The growth
time scales as (R^3/GM)^(1/2), which is 1.2e-7 s here. They note that an earlier study of a shell
with a de Sitter interior (Pani et al.) found no unstable mode, a disagreement they do not resolve.
(3) The remedies named are rigidity against bending or shear, and thickness; dissipation is not one.
Our shell has the unstable sign combination, positive energy density with tangential compression,
but its wall is half its radius and its stress is anisotropic, a case Yang, Bonga and Pan call
"currently unknown". So the word "stable" in the paper rests on equilibrium alone, the fluid
thin-shell analogue has been found unstable in two independent analyses, and whether a thick or solid
wall escapes is an open question that neither the paper nor the critique addresses.

For context, the one time-evolution of a warp geometry that we know of concerns a different object:
Clough, Dietrich and Khan (Open J. Astrophys. 7, 2024; arXiv:2406.02466) evolve the Alcubierre bubble,
a negative-energy geometry with no ADM mass, write in their introduction that "There is (to our
knowledge) no known equation of state that would maintain the warp drive metric in a stable
configuration over time", and follow its collapse under a stiff equation of state in a setup they
call "somewhat ad hoc" (their section 4); it says nothing either way about a massive shell of
positive-energy matter.

**An elastic shell.** Le's second paper solves the Einstein-elastic boundary-value problem for a
self-gravitating shell with two free faces. We reproduced its published benchmark with its own code
(`work/elastic/`, note 17): a shell of the same 10 to 20 proportions at compactness 0.003, made of a
relativistically stiff solid. Its peak tangential pressure over its energy density is 0.18 times the
compactness, against 0.76 for the paper's construction: an elastic equilibrium spreads the stress
that the paper's profile concentrates at the inner wall. The comparison is not like for like
(another density profile, one choice of moduli), and we have not run the elastic solver at the
paper's compactness. On stability the same paper proves radial linear stability at weak gravity,
excludes growing twisting modes, and states that shape-changing stability is unresolved and that
thin-shell results cannot be carried over to a thick solid without a separate derivation. An elastic
solid at rest relative to the shell can be a source for the static shell only: matter that does not
flow produces no shift (section 4.8).

For the record, the warp-drive literature's one attempt to name an ordinary-matter source for a
positive-energy warp geometry, Lentz's conducting plasma with electromagnetic fields (Class. Quantum
Grav. 38, 075015, 2021), concerns a different geometry, with flat spatial slices and no massive
shell, and has been found not to be a solution of Einstein's equations with that source by three
independent groups: Santiago, Schuster and Visser (2022), Barzegar, Buchert and Vigneron (2026), and
Celmaster and Rubin (2025), who computed the energy density directly (`work/notes/12`).

**A swarm, which needs no strength** (`work/shell/einstein_cluster.py`, `work/notes/06`). The
continuum limit of counter-rotating rings on random axes is Einstein's 1939 cluster: particles on
circular geodesics, zero radial pressure, tangential pressure rho v^2/2 with v set by the enclosed
mass. On the authors' density profile it needs a peak tangential stress of 0.066 rho0 at 18.1 m,
against 0.194 for the construction, none of it radial, and orbital speeds rising to 0.46 c at the
outer wall; the photon-orbit constraint is met with 5.3 m to spare. It satisfies every pointwise
energy condition automatically. The construction's own stress state is another matter. A swarm with
velocity dispersions can produce a stress state only if no principal pressure is negative and
(P_r + 2 P_t)/rho < 1. The second condition holds at the authors' setting with a margin of 0.15, at
the price of rms particle speeds of 0.92 c at the inner wall, and fails for walls a quarter sharper.
The first does not hold: between 18.0 and 20.2 m the construction is under a slight tangential
tension, down to -0.009 rho0, and there no swarm produces it (`work/shift-matter/RESULTS.md` section
1; the October draft gave the second condition as sufficient). The literature's radial-stability criterion for
such clusters, r > 6 m(r) shell by shell (Ostrowski 2025; Böhmer and Harko 2007 for the halo regime),
makes the swarm on the authors' density marginal only in its outermost skin. Our reading [ours]: the
inner-wall spike is a feature of the construction's isotropic starting guess, not of the problem;
a swarm is a consistent source for the static shell's density, with two Jupiter masses orbiting at
half light speed inside 20 m, and brings the engineering no closer. It is not a source for the warp
shell (section 4.8).

### 4.4 How much shift the shell carries, against compactness

With the shell built at four compactnesses (1/3, 1/10, 1/30, 1/100) and the warp metric formed at
eleven shifts each, in units of the compactness (`matlab/shift_matrix.m`, `work/matrix/RESULTS.md`),
two independent readings on every case: WarpFactory's own sampled dominant condition (100
directions, 10 speeds, the paper's setting) and a direct null check over 4000 directions. (The
October draft counted a third, "swarm realisability"; what was tested is that the matter has a rest
frame and meets the trace condition in it, which is half of what a swarm needs. It fails in the same
bracket because the rest frame is lost there; the trace inequality itself holds in every case up to
0.15 times the compactness: section 4.3 and `work/shift-matter/RESULTS.md` section 1.)

| Compactness | First failing shift, both readings | In units of compactness |
|---|---|---|
| 1/3, the paper | 0.030 to 0.033 | 0.09 to 0.10 |
| 1/10 | 0.0090 to 0.0100 | 0.09 to 0.10 |
| 1/30 | 0.0030 to 0.0033 | 0.09 to 0.10 |
| 1/100 | 0.0009 to 0.0010 | 0.09 to 0.10 |

**The allowed shift is about a tenth of the compactness**, over a range of 33 in compactness, for
this geometry and smoothing. The mechanism is visible in the exported numbers: the Eulerian momentum
density that the shift adds grows as shift over compactness, 0.30 rho0 per 0.02 of shift at the
paper's compactness, because the shift profile is fixed by the geometry while the energy density is
fixed by the mass. Failure arrives where twice the momentum density reaches the local energy density
plus the pressure along the flow, that is at a momentum density of about half the local energy
density (the October draft said the energy density itself): 0.40 to 0.45 rho0 at the last passing
shift and 0.45 to 0.50 at the first failing one, where the energy density is 0.89 rho0, in the inner
wall at right angles to the direction of travel; there the stress-energy loses its timelike
eigenvector, and the dominant condition and the null condition fail together.
An exact law for the flux reproduces this ceiling from the 1D profiles alone (section 4.8). The paper's 0.02 passes every check with every margin at the
noise floor; its footnote that 0.02 "is likely not an upper limit" is right by a factor of about
1.6. (C5.)

The ceiling is robust to the shape of the cavity: flattening or stretching it along the direction
of motion by up to 15 %, with the exterior and therefore the mass unchanged, moves it by about 10 %
either way, and reshaping further fails the dominant condition at zero shift; there is no analogue
here of the energy saving that flattening buys the Alcubierre bubble (`work/oblate-shell/RESULTS.md`,
register row C11).

Put together with section 4.2: a shell whose material sustains a strength-to-energy ratio s has
compactness at most s/0.76 and therefore a shift of at most about 0.13 s from the static stress
alone. The circulating matter needs strength of its own (section 4.8), which lowers this to about
**0.26 s^1.5**: for graphene 4e-15, about a micrometre per second, where the October draft said 2.5
centimetres per second. A swarm needs no strength, and its compactness is limited by orbital
stability: a compactness of 1/3 means R2 = 6GM/c^2, so the paper's outer wall sits exactly at the
innermost stable circular orbit of its own mass, and any more compact swarm would have unstable
outer orbits (section 4.3; a reading of the cluster literature, not a stability analysis of ours).
The October draft concluded that the swarm's ceiling is the paper's, about 0.03. That does not
follow: a swarm whose matter is at rest on average carries no shift, and the best mixture of free
orbits we found delivers about a tenth of the flow the paper's shift needs (section 4.8).

### 4.5 The exact check: warpax on the same points

WarpFactory decides a condition at a cell by trying 100 directions at 10 speeds; warpax's
`certify_point_lmi` decides it for every observer at once (Le 2026, Theorem 1). We ran it on every
active cell of all 68 exported slices, by two routes that agree to 4e-15 rho0, and its algebraic
classification of every cell agrees with ours (`work/matrix/exact_conditions.py`,
`work/matrix/RESULTS.md` section 7).

The exact check puts the first failing shift in the same bracket, 0.09 to 0.10 times the
compactness, for each of the four conditions at every compactness, and passes the paper's 0.02 for
every observer with every margin at the noise floor (1.2e-7 to 2.2e-7 rho0). Every violating cell
has lost its rest frame (Hawking-Ellis Type IV); no cell that keeps one violates. (C4, C5 closed.)

What the sampled check misses: never a failing case, but cells on the shallow rim of a violating
region. At the first failing shift it misses 5 % of the violating cells at the paper's compactness
and 66 % at compactness 1/100, where the violation is shallowest; one step further up, 3 to 5 %;
pooled over the deep violations of the coarse scan, 0.13 %. One hundred directions see 93 % of the
exact depth of the violation at the paper's compactness and 44 % at 1/100 at that shift, 96 % or
more beyond it. This is the same order of shortfall Le reports for a Rodal case (93.4 % detection at
1000 directions). The sampled check is adequate for the pass-or-fail verdict on a case at this
resolution, and not for counting cells or sizing violations near the threshold.

### 4.6 The paper's own figures, reproduced

The paper's Figures 4 to 10 are line plots along the y-axis at its point. Ours from the same export
are the same pictures in every panel (`work/wf-reproduction/pairs/`). Reading the paper's curves off
the PDF's vector paths, calibrated on the tick marks, and comparing them with ours at every radius
(`work/wf-reproduction/comparison.xlsx`): the unsmoothed inputs agree to 1 part in 10,000, so it is
the same shell, but every amplitude in the paper sits 1 to 11 % above ours, the more the sharper the
feature. The cause is in the paper's own smoothed inputs, which are narrower than what the published
script produces (inner wall 4.65 m against 5.36 m). Fitting the construction's two smoothing spans to
them with the replica gives 6100 and 3540 samples, ratio 1.723, the "approximately 1.72" of the
paper's footnote 7, where the published code carries 1.79 and a span of 4000; Figures 4 and 6 give
the same spans independently, to 0.02 %. Rebuilt at those spans, the replica reproduces the paper's
hoop-stress spike to 0.14 %, its wall width to 3 mm and its g22 peak to 1 part in 10,000. The
figures' lines are also sampled every 2 mm through the centre, where the script has 0.2 m cells and
no cell at the centre. The published script is therefore not the exact configuration behind the
figures; at the figures' setting the hoop stress is 0.211 rho0 c^2 rather than 0.194, and nothing
else in this report changes. (C10; C8 confirmed from Figure 4.)

### 4.7 Two defects in WarpFactory

- `generateUniformField.m` passes a hard-coded GPU flag to `getEvenPointsOnSphere`, so
  `getEnergyConditions` fails on any machine without a GPU whatever the caller's `tryGPU`; a
  one-token shadow copy fixes it (`matlab/shadow/generateUniformField.m`).
- In `getEnergyConditions.m` the Null and Weak branches lower the indices of the Eulerian frame
  tensor with the coordinate metric, where the Dominant and Strong branches use Minkowski, the only
  consistent choice for a frame tensor. A NumPy replica reproduces the exported Null map to 1.3e-16
  and, with Minkowski, the spurious violations vanish (`work/matrix/verify_null_bug.py`). At the
  paper's own point the maps show none, so the published figures stand; above it the Null and Weak
  maps fail about 1.5 times too early (a ceiling of 0.020 to 0.023 instead of 0.030 to 0.033 at the
  paper's compactness), and in the paper's Figures 7 and 10 their panels plateau at 2.8e39 where the
  Strong panel reaches 7.1e39, by about the square of g00. (C9.) Both are to be reported upstream
  with the replica, if the authors agree.

### 4.8 The shift: what it asks of the matter, what a better design buys, what a passenger gains

Added on 18 December 2026 (`work/shift-matter/RESULTS.md`, `work/notes/19`). It closes register row
C6 and corrects three statements of the October draft, marked where they stood in sections 4.3 and
4.4. A second instance of Claude with no part in the work checked the underlying note before this
section was published; what it found and what was changed is listed in note 19, section 12. The
paragraph on perfect fluids was added later the same day, with checks of its own, listed there too.

**The shift requires the matter to circulate.** Write a stationary metric as
ds^2 = -N^2 (dt - w_i dx^i)^2 + h_ij dx^i dx^j. Einstein's equations then give the energy flux that
observers at rest relative to the shell measure, exactly: q^i = -1/(16 pi N^2) D_j (N^3 f^ij), with
f = dw. Evaluated for the paper's metric from the 1D profiles, the formula matches WarpFactory's
stress-energy to 1e-5 of the largest flux at all four compactnesses. Two consequences are exact. The
flux has no divergence, so the energy runs in closed loops: forward through the inner part of the
wall, outward at the front, back through the outer part, inward at the rear. This is the
"circulation pattern" the paper notes in its section 4.2, and it belongs to any shift, not to this
shell. And if the matter is at rest relative to the shell, the flux vanishes everywhere, f vanishes
with it, and what is left of the shift is a relabelling of time with no measurable effect: a shell
whose matter does not flow has no shift. (The conditions: no horizon or ergoregion, a shift that
dies out far away, a regular and simply connected space, and "at rest" meaning that no energy flows
relative to the shell in the matter or in any other field.) At the paper's point the flow is 2.2e33 kg/s, the shell's
whole mass every 2.1 microseconds, and the matter moves relative to the shell at 0.39 c forward at
12.3 m and at 0.27 c back at 17.7 m; at the ceiling it reaches 0.86 c.

**The ceiling, derived.** The null condition at a point is rho + p_n - 2 q.n >= 0 for every
direction n. With the flux from the law, the 1D profiles alone predict the ceiling: 0.0878, 0.0961,
0.0980 and 0.0987 times the compactness at 1/3, 1/10, 1/30 and 1/100, against 0.0911, 0.0970, 0.0983
and 0.0988 in the solver's stress-energy. The "tenth of the compactness" of section 4.4 is 0.0988 in
weak field for the paper's profiles.

**The circulating matter needs strength of its own.** The construction keeps the static lapse and
radial metric when it adds the shift, so it adds no stress along the flow. Matter that carries a
momentum density j with no such stress is, in its own rest frame, under a tension along the flow of
F(x) = (1 - sqrt(1 - x^2)) / (1 + sqrt(1 - x^2)) times its rest energy, with x = 2j/rho; for small x
that is x^2/4, the tension of a rope running over a pulley. The exported cases show it: at
compactness 1/100 the largest tension over rest energy is 0.009 at a shift of 0.02 times the
compactness, 0.11 at 0.06 and 0.41 at 0.09, within 0.018 of F at every shift. The law is one of weak
gravity: at 1/3 the tension is about half of it, 0.07 at the paper's point against 0.16, because the
static shell is compressed along the flow. A material that
holds a tension of s times its energy density carries at most 2 sqrt(s) of the ceiling, which gives
the 0.26 s^1.5 of section 4.4. Our reading [ours]: the tension belongs to the paper's ansatz; a
solution in which lapse and spatial metric respond to the flow could let pressure gradients or
gravity do part of the holding, and we have not built one.

**Which matter could do both jobs** [ours]. A solid at rest holds the static shell and gives no
shift. A fluid can circulate (stationary stars with a circulation of this kind have been computed:
Birkl, Stergioulas and Müller 2011; they are filled balls), but we find no way for a perfect fluid
to enclose an empty cabin on the axis, at rest or in steady flow that is symmetric about the axis
and has no swirl (the paragraph after this one, with the one case it leaves open). Free particles
need no strength; we
followed 12,000 bound orbits inside the shell with the shift on and let linear programmes choose the
mixture that delivers the most of the required flow without putting more energy anywhere than the
shell has there, with no condition on the pressures. The best mixture delivers about a tenth of the
flow the shift needs: 12.6 % when the weights are chosen and scored on the same orbit histories, and
5.4 % when they are chosen on one half of each history and scored on the other. The first reading is
biased upward and the second downward by the selection among thousands of orbits; with the shift
off, where orbits that do not close carry no such flow, the same two readings give 2.2 % and -1.9 %,
which sizes the bias. For 3,000 of the orbits followed for twice as long the two readings meet, at
9.4 and 9.2 %. The share depends little on the shift and is proportional to the compactness, about a
quarter of it: 2.2 % at 1/10, 0.8 % at 1/30, 0.25 % at 1/100. A frame with a medium pumped through it needs the strength above. None of the
four does both as far as we examined them: the solid by an exact statement, the frame by the rope
law within the paper's ansatz, the particles by a search, the perfect fluid by the derivation that
follows, under its conditions and with its one open case. That is not a proof that no matter can.

**A perfect fluid around an empty cabin** [ours; a derivation, not a computed solution; note 19,
section 8, and `work/shift-matter/RESULTS.md` section 10]. In a stationary spacetime a perfect
fluid in steady flow keeps h Gamma Z constant along every flow line, the relativistic form of
Bernoulli's theorem: h is the enthalpy per unit rest mass, Gamma the Lorentz factor of the fluid for
observers at rest relative to the shell, Z the rate of a clock at rest. Where the axis meets a free
inner face of the wall, the fluid is at rest and has no pressure. If clocks run faster in the wall
next to that point than at the point itself, the fluid there would need a negative pressure,
whether it moves or not. In the paper's geometry they do: Z rises through the whole wall, by
12.7 % from the inner to the outer edge of the matter at compactness 1/3 and by 0.25 % at 1/100
(1D replica; WarpFactory's g_tt beside the axis gives the same Z to 1.1e-8, at any shift). The flow
the shift requires runs along the axis through the wall, at up to 0.112 c for a fluid with the
shell's energy density and radial stress (0.1118 c by the law and 0.1114 c in WarpFactory's
stress-energy at 14.3 m). A liquid of fixed density that left the inner face from rest would need a
pressure of -2.4 % of its rest energy density where that flow is fastest and -7.0 % where it ends;
at rest it would already need -1.8 % and -7.0 %. The paper's own matter is compressed along the
axis there, by up to 9.9 % of its energy density, which its hoop stress allows and the isotropic
pressure of a fluid does not.

A body made of fluid has a geometry of its own, so the paper's geometry is no guide to it. For a
body symmetric about the axis in steady flow without swirl (one that does not also rotate about the
axis) the note derives the following. On the cabin's face the pressure is zero, so by Bernoulli the
two poles, where the fluid is at rest, are the points of the face where clocks run fastest. The
empty cabin is static, by the flux law above, and Z is harmonic in it. By the maximum principle Z
then rises from the pole into the wall unless the cabin is exactly flat; that excludes every fluid
around a cabin that is not flat, or that holds matter at rest with rho + S > 0 (S the sum of its
principal stresses). Around a flat cabin a liquid is excluded because the mass of the wall itself
makes Z rise at second order. A fluid wholly at rest is excluded for any shape of the body and any
equation of state, by Gauss's theorem and hydrostatic balance. For a gas in motion around a flat
cabin the local argument fails, and one over the whole body takes its place. The pole of the cabin
and the pole of the outer surface are both at rest and without pressure and are joined by the flow
line along the axis, so
Bernoulli puts no point of the outer surface above the pole of the cabin; the maximum principle
puts the highest point of the outer surface above every point inside it, as long as the
frame-dragging term of the flow stays below its matter term in the equation for Z. In Newtonian
gravity there is no such term, and the derivation is complete under its conditions. In general
relativity one case is open: a gas around an exactly flat and exactly empty cabin, in a flow fast
enough for that term to exceed the matter term somewhere in the body (for scale: in the paper's
geometry at the paper's point it is at most 0.7 % of the matter term). In words: the pole is the
highest point of the cabin's face in the body's own gravity, the fluid there stands still with no
pressure behind it, and the highest point of the outside of the body lies higher still. The
conditions: a perfect fluid
with rho + p > 0 and p >= 0; a body and a flow that are steady and symmetric about the axis, with
continuous velocity, pressure and entropy; a cabin that the axis crosses and whose whole face is a
smooth free surface; no ergoregion; and, for a gas around a flat cabin, a single entropy in any
zone of fluid at rest on the axis and, in general relativity, no further hollow away from the
axis. Not covered: a cabin with fluid under pressure or moving matter in it; fluid streaming
through the middle of the body along the axis, around which the cabin would be a ring; a
ring of fluid, or a shell open at the front and at the rear, which have no closed cabin; a flow
with swirl; a fluid between solid walls; matter that is not a perfect fluid. Three independent
checks went over the argument. Each corrected the version it was given; the second supplied the
argument over the whole body, and the third re-derived it (note 19, section 12). The sentence on a
fluid wholly at rest was rewritten after the third check and read by the same checker afterwards.

**How much a better design buys.** The paper calls its shift "very conservative" (its section 5.2)
and holds that optimising the radial profiles of density, pressure and shift is a way of "possibly
reducing required mass by orders of magnitude" (its section 6). Because the flux is linear in the shift profile and the null condition is linear in the flux,
the best profile is the solution of a linear programme. For the paper's shell, with the profile free
between 10 and 20 m the ceiling rises from 0.091 to 0.145 times the compactness, a factor 1.59; free
between 8.5 and 21.5 m it rises to 0.193, a factor 2.12; both were confirmed on the full 3D
stress-energy with warpax's exact conditions. With the density free as well, for spherical shells
with a shift of this form in weak field, the least mass for a shift v through a cavity of radius R1
is 2GM/c^2 = 5.71 v R1 at the paper's proportions and 4.96 v R1 at any thickness, against 33.3 v R1
for the paper's shell as published and 20.2 v R1 with the paper's own profile at its ceiling: a
factor of six to seven in mass against the published shell, of which 1.6 is the margin the paper's
profile already leaves. This bound takes the pressures as negligible, as they are in a static shell
in weak gravity. For any pressures, the dominant energy condition bounds the flux by the energy
density, and the same programme then gives half the mass: a factor of at most twelve to thirteen
[ours: arithmetic on the bound; no design with such pressures was built]. Both are weak-field bounds
applied to a shell of compactness 1/3.

**What a passenger gains (C6).** For the Alcubierre and Van Den Broeck metrics at constant velocity
v, the vector d/dt + v d/dx is a Killing vector for any shape function f, with norm
-1 + v^2 (1 - f)^2 (for Van Den Broeck with a factor B^2 on the second term, where B differs from 1
only inside the region f = 1): timelike everywhere below light speed, spacelike outside the bubble
above it.
For constant subluminal velocity the comoving frame that Helmerich et al. and the paper use is
therefore legitimate and no time derivative is lost in it; the critique's Errors 11 (iii) and 12
deny this without restriction to a velocity, and are right for a bubble faster than light or one
whose velocity changes. The criticism that the critique endorses in its Error 11 (ii) then holds as
well: such a spacetime is stationary, and "there is no motion". The shell's exterior is
Schwarzschild (to 1e-11 beyond 30 m, with the shift exactly zero beyond 21.6 m), so its total
momentum vanishes in these coordinates. The critique's Error 13, that the difference between u_i and u^i
matters here, is borne out in the cavity (g_tt = -0.5802, g_tx = -0.02): the observers of the
paper's eq. (8), with u_i = 0, move at 0.026 c relative to the shell and are inside the matter of
the wall about a microsecond after leaving the centre, while the observers at rest in the shell have
u_x = -0.026.

The paper's light-ray test measures an invariant, as the paper says: light crossing the shell along
the shift and against it differs by 2v times the integral of S/N^2, which no change of coordinates
removes. From the released construction we get 6.84 ns at shift 0.02 and 13.68 ns at 0.04 on a
far-away clock, by the closed formula and by geodesic integration with warpax alike, and less on the
clock of an emitter near the shell (5.7 ns at 21.6 m for the shift 0.02). The paper states 7.6 ns,
in a table whose caption gives 0.04 c. The table's Alcubierre row, 8.0 ns, is the difference between
the two directions at 0.04 c. Its two other reference rows we reproduce only one at a time, with two
different readings, so we cannot tell from the table how the difference is defined; the test code is
not in the public repository. Against empty space the shell delays light, with the shift or
without: 180.2 ns instead of 133.4 ns across 40 m, of which the shift returns 3.4 ns in one
direction and adds as much in the other. For any spherical design of this form in weak field, the
gain is at most 0.41 of the delay that the mass causes across the shell, by a linear programme and
by the best member of a family of designs (`work/shift-matter/RESULTS.md` section 7; the delay is
measured against flat space in the areal radius).

Our reading [ours]: at constant velocity the shift transports nothing and saves no time. It is frame
dragging by a circulating wall, the gravitational counterpart of the field-free space inside a
toroidal coil. It could matter only while the velocity changes, and the paper's section 5.3 already
names that use and its difficulty: a shell pushed like a rocket, with the shift cancelling the
acceleration for the passengers, and a need for mass that "becomes quickly untenable". The
underlying effect is known (inside a heavy shell that is being accelerated, test masses are dragged
along to some degree: Lynden-Bell, Bičák and Katz 1999, read as an abstract). We add a remark and a
number. The remark: the shell should not be able to start itself by spinning up its matter, since
the momentum of an isolated system is conserved; this is the conservation law the paper itself
points to, not a computation of ours. The number: the scale is set by G/c^3, and one metre per
second of dragging takes 3.7e26 kg/s of circulation through a wall of this geometry, a fifth of
Jupiter's mass every second. Nothing in this section models the acceleration phase; section 4.9
takes a first exact step into it.

### 4.9 Switching the shift on (added 22 December)

Source: `work/notes/20-switching-the-shift-on.md`, `work/spin-up/` (script, log, figure). "Log l. N"
is a line of `work/spin-up/logs/spin_up.txt`.

The paper does not model the acceleration phase. It assumes that the passengers keep d u_i/dt = 0
through it (l. 143), adds that this "is not a requirement in general solutions" (l. 303), and names
as "the key question" whether "the ‘spinning-up’ of the warp drive results in the forward motion of
the entire structure without the need for any energy ejection" (l. 302). We followed the smallest
case that can be done exactly: the paper's shell, kept in place and in shape, while its shift grows
from zero to 0.02. The field outside then never changes. That is put in, so this computation does
not answer the key question; for it we have only the conservation law the paper itself points to
(section 4.8).

**First history: every moment is one of the paper's solutions.** This satisfies the paper's
assumption exactly: d u_x/dt = 0 for every free body in the cabin, so a body that was at rest in the
shell before the switch-on keeps u_x = 0 (log l. 4, 35). What follows for the cabin needs only that
assumption and the end state; what follows for the wall belongs to this history.

- The cabin stays flat, and a body that floated at rest in the shell moves forward relative to it as
  x = x0 + ∫ v dt. With the full shift on, its speed against an observer held to the shell is
  v/√(N0² + v²) = 0.02625 c = 7,869 km/s (log l. 10). Followed with warpax's geodesic integrator
  through the 3D metric it agrees with the law to 9.1e-9 m over 3.05 m (log l. 36).
- A body held to the shell feels a = c v′/(N0 √(N0² + v²)) for as long as the shift changes, directed
  against the motion of the free bodies (twelve digits against warpax's connection, log l. 38). At
  one Earth gravity the paper's shift takes 9.29 days on the cabin's clock; in one second it is
  802,600 gravities (log l. 17, 18).
- The two do not occur together in this cabin. At one gravity a loose body reaches the front face
  after 1.43 s at 14 m/s and is held from then on. To be afloat when the shift is fully on, held
  bodies have to feel 9e11 to 3e11 gravities at some moment (3.4 to 10 m of room); at a steady pace
  the switch-on is then over in 0.86 to 2.54 microseconds on the cabin's clock (log l. 17, 21 to
  23).
- The matter: the energy density and the momentum density are those of the stationary solution of
  the moment, and the stresses change by a closed form that matches warpax's exact differentiation
  to 3.2e-15 (log l. 45). Its largest principal value is 105.8 m × v′ × ρ0, which is 6.7e-15 ρ0 at
  one gravity (log l. 55, 56). All four energy conditions hold down to a switch-on in 13.1 ns on a
  far-away clock; above that pace the strong condition fails first. Two routes give this limit (log
  l. 62, 67); they share warpax's stationary stress-energy and differ in the part that depends on
  the pace and in the test of the conditions.

**Second history: the wall's clock rates tilted while the shift changes** (the lapse multiplied by
1 + ε x S(r), ε = v′/(N0² + v²); found by the independent check of this part and recomputed). The
start, the end, the slices' metric, the shift and the exterior are those of the first history. A
body released at the centre does not move (6e-16 m in the 3D metric, log l. 40), a body held there
feels nothing (log l. 42), and with the tilt reversed the body ends at 5.2 % of light speed (log
l. 41). Off the centre a loose body ends at rest in the shell, nearer the centre by 0.034 % of its
distance from it (note 20, section 4). The wall is asked for 591.8 m × v′ × ρ0, which is 3.7e-14 ρ0
at the pace of one gravity, and the energy conditions hold down to 78.9 ns on the far-away clock
(log l. 51, 52, 70). These two numbers rest on one computation of the stress-energy in the
repository (warpax's), with the conditions decided two ways; the first independent check obtained
the same from code that is not kept.

So what the cabin's contents do while the shift comes on differs between two histories whose demands
on the wall differ by stresses of first order in the pace, negligible in size at any pace a person
could bear. Neither history solves a law of motion for the wall's matter, and nothing here selects
between them. The first satisfies the paper's assumption and asks the wall for the smaller stress;
neither fact says what a wall of matter would do.

Our reading [ours]. Under the paper's assumption the shift is a difference in velocity that
switching it on puts between the shell and whatever floats in the cabin: 2.6 % of light speed at the
paper's point, about 4 % at the largest shift this shell allows (log l. 27, 28), about a micrometre
per second for a real material (section 4.8). The observers of the paper's equation (8) are the
bodies this produces, and they cross the cabin; they do not ride in it. The use the paper names for
the shift, sparing the passengers the push while something else accelerates the shell, is
consistent with this and is not computed here. For scale, an ideal rocket whose exhaust is light
would turn 15 to 27 Earth masses into light to bring the shell to 0.02, 0.0262 or 0.0345 c, three
candidate speeds (log l. 30 to 32); which speed uses up the paper's shift depends on a dragging that
we have not computed and have not found computed for this shell.

Not covered: a shell that is pushed or sheds mass; a wall that changes shape; radiation; a full
cycle of on and off with a load that has met the wall; the paper's other routes (l. 300, 303). Two
independent checks of this part found no wrong headline number. The first changed the conclusions in
seven places and found the second history; the second corrected four statements and a number of
wordings (note 20, section 11).

### 4.10 Pushing the shell while the shift grows (added 22 December)

Source: `work/notes/21-pushing-the-shell.md`, `work/pushed-shell/` (script, log, figure). "Log l. N"
is a line of `work/pushed-shell/logs/pushed_shell.txt`.

The paper names two routes for the acceleration phase that section 4.9 left out. Moving the
coordinate centre "requires a negative energy density throughout space" (l. 300). A "rocket-like
solution" that "cancels out the acceleration effects for passengers inside" is thought possible,
with the doubt that the bubble "likely requires large amounts of matter" and "an even larger
ejection of mass" (l. 301). We followed one prescribed history: at every moment of the far-away
observers' time the metric is the paper's solution as seen by observers it passes at the velocity
u of that moment (a Lorentz boost), with the shift v of that moment. For constant u and v this is
exactly the paper's solution. For changing ones it is a prescription; no rocket and no wall is
modelled.

- **The cabin.** No component of the cabin's metric depends on position, so a free body keeps its
  momentum along the axis. One that was at rest before stays at rest in the shell exactly when
  v = N0² u (log l. 4, 5). The paper's shift of 0.02 covers a change of velocity of v/N0² =
  0.03447 c, 10,333 km/s; pushed at one Earth gravity as seen far away that takes 12.20 days, 9.29
  on the cabin's clock (log l. 11, 12), and a body held to the shell feels nothing (log l. 23).
  Without the shift a loose body falls back at N0 u, in the end 7,871 km/s, and a held body feels
  γ³ u′, the push seen far away (log l. 6 to 8, 12). Followed with warpax through the 3D metric
  during a push of 667 ns, a loose body off the centre stays within 2.5e-9 m while the shell
  moves 5.25 m, and without the shift it falls back 3.0456 m, within 1.1e-8 m of the law (log
  l. 19, 20). This is the third of the three candidate speeds of section 4.9. The relation
  belongs to the prescription, which boosts the solution in the paper's own coordinates; with
  part of the tilt below the same shift covers more.
- **A tilt instead of the shift**, as a second prescribed history. With the lapse multiplied by
  a factor that falls towards the front in proportion to the push, and no shift, the shell's
  centre is a free path (derivation in note 21, section 5; warpax geodesic to 7.6e-9 m, log
  l. 21). Off the centre a loose body ends at rest in the shell, 3.448e-4 of its distance nearer
  the centre along the axis in the far-away coordinate, at two paces alike (log l. 46 to 49).
  This has no limit in speed. It asks the wall for up to 322.4 m × u′ × ρ0 on the sampled ray and
  388.2 near the axis, 3.5e-14 and 4.2e-14 ρ0 at one gravity, with the energy density unchanged
  (log l. 32, 51); whether matter can supply it was not tested.
- **The bill**, from the shell's mass alone: 4.485e28 N for one gravity; for an ideal rocket whose
  exhaust is light 1.344e37 W, 3.5e10 times the Sun's output, and 26.9 Earth masses for the speed
  0.03447 c at any pace, an extra 3.5 % of the shell's mass carried as fuel (log l. 13, 14). A
  slower exhaust needs more; below about 0.05 c the ejected mass exceeds the shell's own (rocket
  equation).
- **What the history asks for**, at first order in the pace at the moment u = 0, on a ray of 155
  points (closed form of note 20, section 3.1, against warpax, 1.5e-14; log l. 27): nothing in
  the cabin, at most 8.78 m × u′ × ρ0 in the wall on that ray and 10.09 near the axis (about
  1e-15 ρ0 at one gravity), and outside, where the far-away observers see no energy density,
  principal stresses of both signs at all 49 points: −4.546, +1.104 and +1.234 m × u′ × ρ0 at
  30 m, a tension of 6.74e24 Pa at one gravity, 7.93e24 near the axis and 2.26e24 across it (log
  l. 28 to 31, 51 to 55). A stress without energy density violates the null energy condition at
  any size, and observers moving along the tension measure a negative energy density. Integrated
  over a sphere around the shell, with the lapse as the conservation law requires, it carries
  momentum inward at the shell's mass times u′, to seven digits, at every radius from 28 m to
  30 km (log l. 40 to 44, 59 to 62). We read it as the push itself, arriving through the
  surrounding space, which the prescription fills with stress because it lets the outer field
  move rigidly with the shell **[ours]**; the outer field of a wall pushed by contact or by
  exhaust was not constructed.
- **Moving the centre** (l. 300). For the shell without shift, its centre moved along x = u t on
  the shell's own time slices, the energy density seen by the slices' observers changes by
  −u² f² sin²ϑ/(32π N² B r²), f = B − 1: negative everywhere off the axis. At u = 0.03447 it is
  −3.195e-6 ρ0 at 30 m, warpax and the formula agreeing to 2.3e-11 of the largest value (log
  l. 34, 35). The same metric also asks the empty space for a momentum density at first order
  in u, 6.85e-3 ρ0 at that point (log l. 56). The part of the paper's statement about moving a
  centre through the time slices is borne out in this case, in the replica's coordinates; the
  accelerated case with a growing shift was not computed in that construction. The boosted
  solution has neither the energy density nor the momentum density (log l. 36).

Not covered: a rocket, its exhaust or a contact force; a law of motion for the wall; the energy
conditions in the wall during a push; the stress of first order anywhere but on five rays and the
spheres; whether matter can supply the tilt; radiation. Two independent checks ran before
publication. The second found a wrong integrand in the sum over spheres (96 % where the flux of
the conservation law gives 100 %); the other changes are to the wording and to what was sampled
(note 21, section 11).

### 4.11 The field around a shell pushed by its own light (added 22 December, a first pass)

Source: `work/notes/22-pushed-by-its-own-light.md`, `work/photon-rocket/` (script, log, figure). "Log
l. N" is a line of `work/photon-rocket/logs/photon_rocket.txt`.

The paper says of a rocket-like solution that "creating the metric itself which describes this
situation, has not been done in detail before beyond simple photon rockets [22]" (l. 301). Section
4.10 used a history without a rocket, which asked empty space for a stress. Here the simple photon
rocket without charge (Kinnersley 1969; that the sentence points to it is our inference from the
title of [22]), with the shell's mass, is taken as the field outside the shell. The
metric is written down from memory of the literature; the original papers were not read, and the
solution stands on the verification below.

- **The solution.** A mass m on a worldline with acceleration a, in flat space plus one term
  (Kerr–Schild form), g = η + (2m/r) k k at the retarded point. Its stress-energy is pure
  radiation streaming outward (light in the ray limit, not a solved Maxwell field), q k k with
  q = (−dm/dτ − 3 m a cos θ)/(4π r²), θ counted from the direction
  of the acceleration. Verified by sympy in coordinates that move with the body (flat for m = 0;
  for m(u), a(u) the Einstein tensor is 8π q du du and nothing else; log l. 2, 3) and by warpax in
  Cartesian coordinates for a worldline accelerated in two directions with a changing mass, at
  400 points (1.3e-15 and 5.2e-15 of the largest component; log l. 6, 7).
- **Momentum.** Added up over directions the light carries off energy at −dm/dτ and momentum at
  −m a (log l. 4): the push is the recoil of the body's own light.
- **The condition.** Stress-energy q k k satisfies the four energy conditions where q ≥ 0 and
  violates them where q < 0, so they hold outside exactly when −dm/dτ ≥ 3 m a. Below that rate
  the energy density is negative in a cone ahead: at 124 of 400 points in the case run, the same
  points by warpax and by the formula (log l. 7).
- **The fuel.** At the least rate the mass falls as exp(−3 × rapidity). For the change of
  velocity 0.03447 c of section 4.10: 0.1090 of the final mass, 83.5 Earth masses, against 0.0351
  and 26.9 for a perfectly directed beam, which is the momentum balance of special relativity
  and not a solution of Einstein's equations (log l. 11). The factor three belongs to this
  solution's pattern of light **[ours]**; no solution with a better directed exhaust was looked
  for. The body loses 9.83 % of its mass in the push, so it is not a shell of fixed mass.
- **At one gravity**, at the least rate: 4.033e37 W, 1.05e11 times the Sun's output (log l. 10);
  at 30 m an observer at rest measures an energy density of the radiation of up to 3.075e25
  J/m³, 2.26e-15 of the wall's peak density (log l. 14); at 20 m a flux that a black body would
  emit at 2.15e10 K (log l. 13). Counted far away these are smaller by the factor 1 − 2m/r.

Not covered: the wall and the cabin joined to this field, the shift, what passengers feel,
gravitational radiation, other exhausts. An independent check ran before publication. It found
no wrong sign, formula or arithmetic, and it corrected how the radiation's density at 20 and 30 m
was stated, and several wordings (note 22, section 9).

## 5. Interpretation [ours]

Everything in this section is our judgement on the numbers above, labelled so that it can be
disagreed with separately.

- **The construction is self-consistent, in the sense that matters to the critique's Error 18 as
  stated.** The metric is built from smoothed inputs and the matter is read off it; Einstein's
  equations hold by construction, the energy density and the radial pressure equal the inputs, and
  the tangential pressure is whatever equilibrium demands. The phrase "not a solution to Einstein's
  equations" is not borne out; the phrase "the authors do not solve the TOV equations" is borne out
  in the sense that no equation of state or constitutive law is ever named, which is the critique's
  substantive point.
- **"Physical" holds at the level the paper checks and fails at the level it gestures at.** All
  four pointwise energy conditions are satisfied, exactly, for every observer, with a margin of 2.6
  on the dominant one. The matter that satisfies them must sustain a hoop stress of a fifth of its
  own energy density, which exceeds the strength-to-energy ratio of the strongest known material by
  about nine orders of magnitude; the paper's remedy of a less compact shell buys relief only in
  proportion to the compactness, and the shift the shell can carry falls with it.
- **The warp shift is small in the paper and smaller for anything real.** 0.02 is about 6000 km/s;
  the ceiling at the paper's compactness is 0.03; at the compactness a graphene shell could sustain
  it is about a micrometre per second. Within this construction there is no corner in which a shell
  made of anything real carries a shift worth the name. A swarm of orbiting particles removes the
  strength problem of the static shell, leaves two Jupiter masses at half light speed inside 20
  metres, and does not carry the shift.
- **The shift is a property of moving matter, and at constant velocity it moves nobody.** It exists
  only while the wall's matter circulates, the whole mass every two microseconds at the paper's
  point; no matter model we examined does that and holds the shell. A better profile buys a factor
  of two in shift, a free density a factor of six in mass against the published shell (a weak-gravity
  bound; at most twice that for any pressures). What remains inside is frame dragging
  that changes light travel times by a few percent of the delay the mass causes (section 4.8).
- **What the dispute looks like from the numbers.** The paper's descriptive claims about its own
  object are correct and understated; its word "stable" means equilibrium, and neither side offers a
  stability analysis, while the thin-shell literature finds the fluid analogue unstable (section
  4.3). The critique's specific derivation does not describe the construction, and
  its general objection does. On the comoving frame each side is right about a different thing: for
  constant subluminal velocity the frame is legitimate and the metric stationary, as the paper
  assumes; a stationary spacetime of this kind contains no motion, and the difference between u_i
  and u^i decides who the passenger is, as the critique says (section 4.8). Le's toolkit decides the energy conditions where sampling could only
  estimate them, and the two agree on every verdict that matters here.

## 6. The claim register, in one table

| | Claim | Status |
|---|---|---|
| C1 | The critique: the construction is not a solution of Einstein's equations, by Appendix B | The derivation imposes a(R1) = 0, which neither the text nor the code does, and finds tension where integration finds compression; the elementary objection and the constitutive-law point stand. The critique's authors agree and are removing the condition in a revision (appendix) |
| C2 | The paper: radial pressure equals the input; tangential pressure spikes at the inner wall | Confirmed and sized: 0.194 rho0 c^2 at the script's smoothing, 0.211 at the figures' |
| C3 | The paper: every pressure stays below the energy density | True at the authors' setting, margin 2.6; fails for walls sharper than about 2 m |
| C4 | WarpFactory's sampled observer check is sufficient | For the verdict on a case, yes; it misses 5 to 66 % of the violating cells at the first failing shift and almost none when the violation is deep |
| C5 | A shift of 0.02 satisfies all four energy conditions | Yes, for every observer, in both toolkits; the ceiling is 0.030 to 0.033 |
| C6 | The "comoving frame" obtained by a Galilean transformation is legitimate | For constant subluminal velocity, yes: d/dt + v d/dx is a Killing vector, timelike everywhere, for the Alcubierre and Van Den Broeck metrics; above light speed it is spacelike outside the bubble. The spacetime is then stationary and contains no motion, as the critique says; the paper's eq. (8) observers (u_i = 0) are not at rest in the shell. The light-time difference is an invariant: 6.84 ns here against the paper's 7.6 (section 4.8) |
| C7 | The shell is "stable" | Equilibrium by construction; no stability analysis in the paper or the critique. The thin-shell analogue needs a wall with sound speed above 0.37 c to hold its radius and, with a fluid wall, was found unstable at every multipole sampled from 2 up; a thick or solid wall is the open case (section 4.3) |
| C8 | The pressure step integrates the TOV equation | The code applies a solid-sphere closed form, and so does the paper's Figure 4; an initial guess, smoothed afterwards |
| C9 | WarpFactory's four condition maps are evaluated consistently | The Null and Weak maps use the coordinate metric where the Dominant and Strong use Minkowski; spurious violations above the paper's point, none at it |
| C10 | The published live script is the configuration behind the paper's figures | The figures were smoothed 12 % less, at ratio 1.72 against the code's 1.79, and sampled every 2 mm; every amplitude difference follows |
| C11 | Bobrick and Martire: flattening along the motion is more energy-efficient, "likely" for positive-energy drives too | For this shell the mass is fixed by the exterior; flattening the cavity by 15 % raises the shift ceiling by about 10 %, stretching lowers it by the same, more fails the dominant condition at zero shift |
| C12 | The paper: the shift 0.02 is "very conservative"; optimising the profiles could reduce the mass "by orders of magnitude" | The best shift profile carries 1.6 to 2.1 times the paper's ceiling (first-order optimum, confirmed in 3D with warpax); with density and shift both free, spherical class, weak field, the mass falls to 0.17 of the paper's at its proportions and to 0.15 at any thickness with the pressures negligible, and to no less than half of that for any pressures (section 4.8) |
| C13 | The paper: the momentum density is "indicative of a circulation pattern" | Confirmed and exact: the flux a shift requires has no divergence; at the paper's point the shell's mass circulates every 2 microseconds at up to 0.39 c; matter at rest gives no shift (section 4.8) |
| C14 | The paper: "the key question" is whether "spinning-up" moves the entire structure without energy ejection; free passengers are assumed to keep d u_i/dt = 0 | For the shell kept in place, in two prescribed histories: under the paper's assumption loose contents of the cabin end at 0.026 c relative to the shell and held ones feel a push; with the wall's clock rates tilted they stay. That the shell stays is put in; the key question rests on the cited conservation of momentum (section 4.9) |
| C15 | The paper: moving the coordinate centre "requires a negative energy density throughout space"; a "rocket-like solution" could cancel the acceleration for passengers but "likely requires large amounts of matter" | The first confirmed by computation for the shell without shift at constant velocity. For the second, in one prescribed history the shift cancels the push exactly when v = N0² u, once, up to 0.0345 c; a prescribed tilt of the wall's clock rates does the same without shift; the push costs 27 Earth masses of light for an ideal rocket; the history has no exhaust and asks empty space for a stress (section 4.10) |
| C16 | The paper: the metric of a rocket-like solution "has not been done in detail before beyond simple photon rockets" | First pass, the field outside only: the simple photon rocket with the shell's mass is an exact solution in which the space outside holds only light; the energy conditions hold there exactly when −dm/dτ ≥ 3 m a, three times the rate of a perfect beam (section 4.11) |

## 7. What we ask the people involved

- To Barzegar, Buchert and Vigneron: is (B.3) meant as a junction condition or as a normalisation?
  With the lapse normalised at infinity the cavity clock runs at 0.761; what remains of (B.6)?
- To Fuchs and Helmerich: is the closed-form pressure step intended as an equivalent initial guess?
  Which smoothing spans and grid produced Figures 4 to 10? May we open the two toolkit defects as
  issues, with the replica? And from section 4.8: which shift does the light-ray test use, 0.02 or
  the 0.04 of the caption of Table 1, and how is its time difference defined (we get 6.84 ns and
  13.68 ns, and recover the table's Alcubierre row but not both of its other reference rows with
  one reading)? Are the passengers meant to be the observers of eq. (8), who move at 0.026 c relative to
  the shell, or the observers at rest in it? Is there a matter model in view for the circulation?
  Is there a design in view, beyond spherical ones or with pressure along the flow, behind the
  "orders of magnitude"?
- To Le: may we quote the four-sentence statement of the hollow-shell impossibility? Have you
  computed the anisotropy of your own FuchsMetric? Would a comparison of WarpFactory's native
  profiles with FuchsMetric be welcome in warpax?

Letters to Le and to the critique's authors went on 27 October 2026; the letter to Applied Physics
goes with this draft. Every reply will be recorded in the appendix, verbatim with permission or
summarised without, and what is right in it will change this text.

## 8. Reproducibility

Everything is in the repository. `work/precision-probe/` holds the solver error budget;
`work/hollow-shell/` the TOV routes; `work/shell/` the replica, the identity, the smoothing sweep,
the compactness scan and the swarm; `work/stability/` the thin-shell benchmark and the stability
bound; `work/matrix/` the shift matrix from CI, its analysis, the
Null/Weak replica and the exact warpax check; `work/wf-reproduction/` the figure pairs, the
digitised curves, the smoothing fit and the workbook; `work/shift-matter/` the flux law, the
circulation, the tension law, the optimised profiles with their 3D check, the comoving frame, the
light times and the orbit experiment. Each folder's `README.md` gives the commands;
`INDEX.md` lists the sources; `CLAIMS.md` the register. The MATLAB jobs run on GitHub Actions under
MathWorks' free licence for public repositories and export their artifacts; the central-plane slices
(gitignored, re-downloadable) are the inputs to every Python step. The paper's figures are
reproduced under its CC BY 4.0 licence with attribution.

## 9. Limitations

- One geometry (R1 = 10 m, R2 = 20 m), one shift profile, the authors' smoothing and grid. The
  constant 0.09 to 0.10 belongs to that construction; the proportionality to compactness is
  structural. The authors' cartoon grid at 0.2 m was kept so the numbers are theirs; finer grids
  were not run.
- The strength law and the shift ceiling were computed at the published script's smoothing; at the
  figures' smoothing the hoop stress is 9 % higher and the ceiling would be slightly lower, not
  recomputed.
- Section 4.9 follows two prescribed histories of one shell that is kept in place. No law of motion
  for the wall's matter is solved. The loose body was followed through a smooth switch-on, while
  the wall's stress and its fastest pace are for a constant pace. In the second history the rest
  of the cabin's contents is exact at the centre only, and the wall's stress rests on one
  computation. The two histories differ in what they do to the cabin; which of them, if either, a
  wall of matter would follow is open.
- Section 4.10 follows one prescribed history of a pushed shell, with no rocket, no exhaust and no
  law of motion for the wall. The stress it asks of the empty space outside is a property of that
  prescription, and so is the change of velocity that one use of the shift covers. The stress of
  first order was sampled on five rays, and the energy conditions in the wall during a push were
  not examined.
- Section 4.11 is a first pass and covers the field outside the shell only, for one exact
  solution with one pattern of light. The wall, the cabin and the shift are not joined to it, and
  the metric was written from memory of the literature and verified by computation, not quoted.
- The energy-condition verdicts are pointwise. Averaged conditions, dynamics, acceleration and
  superluminal cases are outside this work; so is any stability analysis of our own. What section 4.3
  reports on stability is the thin-shell literature applied to our numbers: we know of no analysis
  of a thick shell with anisotropic stress and have not searched for one systematically, and
  Idrissov's paper is a preprint, not yet peer reviewed.
- The swarm model is a consistency check, not a design; collisionlessness at 660,000 times nuclear
  density is an assumption, and its stability against buckling has not been examined.
- Section 4.8: the optimised profiles are first-order optima, confirmed in 3D as profiles and not as
  optima; the mass bound covers spherical shells with a shift of the paper's form in weak field and
  takes the pressures as negligible (for any pressures it is at most twice as loose); the tension
  law assumes the paper's ansatz and weak gravity; the comparison of light-time gain and delay is a
  weak-field bound in the areal radius; the orbit experiment is a search
  over a finite library, bracketed and not pinned (its integration, averaging and linear programmes
  were each checked by a second implementation, its design was not); the
  statement about perfect fluids is a derivation, re-derived in independent checks and checked in
  pieces, with no computed fluid solution behind it, it covers steady flows that are symmetric
  about the axis and without swirl, around an empty cabin that the axis crosses, it leaves one case
  open in general relativity, and we made no systematic search for it in the literature; the
  flux law is quoted from a textbook problem from memory, with its normalisation fixed by the
  comparison with the solver; the theorems on time delay were read as abstracts and statements, not
  as proofs.
- The exactness of the warpax check is in the observer problem; the stress-energy it checks is still
  WarpFactory's finite-difference result, with its noise of about 1e-7 rho0.

## Appendix: responses received

**Barzegar, Buchert and Vigneron, 27 October 2026**, in reply to the letter of the same day on
Appendix B (`work/notes/03-email-drafts.md`). Summarised pending their permission to quote: they
agree that what the letter raised is an imprecision; setting a(R1) = 0 is in general a loss of
generality, and they have removed it in the forthcoming version of their paper. They add that other
mistakes in Fuchs et al. remain and that the broader message of Error 18 remains valid, and that a
significantly revised version, with improved discussion and structure, will be uploaded to arXiv in a
few weeks. This text will be revisited against that version.

The two-week comment window for this draft opens when it is sent to all three parties.
