# Note 20: switching the shift on

22 December 2026. Carlos gave a budget and left the step to me. Note 19 ended with "Everything is at
constant velocity. The acceleration phase is where the open physics is, and nothing here models it."
This note takes the smallest step into that phase that can be done exactly: the paper's own shell,
kept in place, while its shift grows from zero to the paper's value. It does so in two ways, because
an independent check of the first draft showed that one way is not enough (section 11).

Code and output: `work/spin-up/spin_up.py` (command in `work/spin-up/README.md`);
`work/spin-up/logs/spin_up.txt` is its printed output and is what "log l. N" means below. The paper:
Fuchs et al. 2024,
`sources/papers-text/2024_fuchs_constant_velocity_physical_warp_drive_2405.02709.txt`
("l. N" is a line of that file; CC BY 4.0). Lines marked **[mine]** are my reading, not a result.

## 1. In plain words

- **The question.** The paper models its shell at constant velocity and leaves open how it gets
  there. It names "the key question": whether the "spinning-up" of the warp drive moves the entire
  structure forward without ejecting anything (P11 below). Note 19 answered with a remark: total
  momentum is conserved. Here the switch-on itself is followed, for the cabin and for the wall.
- **What is put in.** In both histories computed here the shell keeps its place and its shape (as
  measured in the slices of constant far-away time), and the field outside it never changes. That
  is prescribed, not found. So these histories do not
  answer the key question; they show what switching the shift on does in a shell that stays. For the
  key question itself we cite the conservation of total momentum, to which the paper itself points
  (section 7).
- **First way: every moment is one of the paper's solutions.** This satisfies the paper's assumption
  for the acceleration phase (free passengers keep zero momentum along the shift, P6), taken in the
  shell's own coordinates. Then whatever floats in the cabin is set moving forward relative to the
  shell without feeling a force, at 2.6 % of light speed (7,869 km/s) once the paper's full shift is
  on, and whatever is held to the shell feels a push for as long as the shift changes, as in a
  vehicle that accelerates backwards. For the cabin this needs only the assumption and the end
  state; what is said about the wall below belongs to this particular history.
- **Floating to the end and a bearable push exclude each other.** A body is still afloat when the
  shift is fully on only if the push on whatever is held reaches several hundred billion gravities
  at some moment (9e11 for 3.4 m of room, 3e11 for 10 m; at a steady pace the switch-on is then over
  in 0.9 and 2.5 microseconds on the cabin's clock). At a push of one Earth gravity, loose things
  have fallen to the
  front wall after 1.4 seconds, arriving at 14 m/s; from then on they ride with the shell and feel
  the push for the 9.3 days, on the cabin's clock, that the paper's shift then takes (in one second
  it would be 800,000 gravities). At the end nothing in the cabin moves relative to the shell; the
  shell was kept in place throughout.
- **Second way: the wall's clock rates tilted.** If, while the shift changes, clocks towards the
  front run faster than clocks towards the rear, in step with the pace (at one gravity by one part
  in 10^15 over ten metres), a body floating at the centre does not move at all and a body held
  there feels nothing; elsewhere in the cabin a loose body ends at rest in the shell, a third of a
  millimetre nearer the centre for every metre of its distance from it. The start, the end, the
  shell's shape, the shift at every moment and the field
  outside are those of the first way. The paper names this freedom: its assumption "is not a
  requirement in general solutions", and a "spatially varying lapse" in the passenger volume could
  change the transport (P14). With the tilt the other way round the body ends at 5.2 %.
- **So what the cabin feels depends on the wall, and nothing computed here decides between the two
  ways.** At a pace of one gravity the first asks the wall for a passing stress of 7 parts in 10^15
  of its energy density and the second for 4 parts in 10^14. No law of motion for the wall's matter
  is solved, in the paper or here. The first way satisfies the paper's assumption and asks the wall
  for the smaller passing stress; neither fact says what a wall of matter would do.
- **The energy conditions hardly limit the pace.** All four keep holding down to a switch-on in 13
  nanoseconds in the first way and 79 in the second, on a far-away clock (10 and 60 on the cabin's);
  the strong condition is the first to fail. At that limit the passing stress is about half the
  wall's peak energy density; it is below 1 % of it for a switch-on slower than 0.7 microseconds in
  the first way and 3.9 in the second. What the conditions limit is the size of the shift (Part 1),
  not how fast it comes.
- **What the shift is, then [mine].** By itself, not a drive. In these histories the shell stays by
  construction, and by the conservation of total momentum, which we cite and do not derive, no way
  of switching on moves an isolated shell that sends nothing out. In the first way the shift is a
  difference in velocity put between the shell and whatever floats in the cabin: 2.6 % of light
  speed at the paper's point, about 4 %
  at most for this shell within the energy conditions, about a micrometre per second for a real
  material (note 19). Its one use is the one the paper names: if something else pushes the shell
  while the shift grows in step, the passengers could float along without feeling the push. That is
  not computed here, and the push still has to move 2.4 Jupiter masses: an ideal rocket whose
  exhaust is light would turn 15 to 27 Earth masses into light to bring the shell to 0.02 to 0.0345
  of light speed, three candidate speeds for using the paper's shift once; which of them applies is
  not computed. In the second way the shift leaves the cabin's contents where they are.
- **Not shown.** A shell that is pushed, or that sheds mass, at the same time; a switch-on in which
  the wall changes shape; radiation; a full cycle of on and off with a load that has met the wall;
  the paper's other routes (P14, P15); a matter model for the wall (note 19 found none that carries
  the constant flow among those it examined, and this note adds none).

## 2. The claims, quoted and located

From the paper:

- P6 (l. 143): "Although we do not model the acceleration phase here, it may be considered similar
  to the Alcubierre case. Specifically, the passenger region of this shell interior in constant
  velocity case will need to be flat, so we can again assume that d u_i/dt = 0. We will also let
  u_i = 0, just as we did for the case of Alcubierre metric, to consider possible solutions
  connected
  to some prior acceleration phase which maintained d u_i/dt = 0." Equation (8) (l. 144) follows:
  "d x^i/dt = −β^i = −γ^ij β_j". (Index positions are lost in our text extraction; read as in note
  19, section 2.)
- P13 (l. 146): "In the case of a constant velocity warp drive, where the metric is not changing in
  the comoving frame, the bubble matter itself will always by definition “move” aligned with the
  passenger volume."
- P7 (l. 113): "if the warp drive is always at a constant velocity with its passengers having always
  existed comoving inside the warp drive, then no shift vector is needed since the passengers
  u i / u 0 = v s by definition."
- P11 (l. 301, 302): "a kind of rocket-like solution could be possible that cancels out the
  acceleration effects for passengers inside. However, this approach also presents its own problems
  since the bubble likely requires large amounts of matter to cancel out acceleration inside, thus
  requiring an even larger ejection of mass to accelerate itself which becomes quickly untenable.";
  "Insight might be gathered by considering the ADM momentum [2] where conservation of the
  4-momentum
  might be a key element to understanding the constraint to warp solutions when creating physically
  accelerating solutions with ADM mass. The key question in this regard is whether the ‘spinning-up’
  of the warp drive results in the forward motion of the entire structure without the need for any
  energy ejection. Analyzing non-vacuum spacetimes with non-Schwarzschild boundary conditions might
  yield valuable insight." Reference [2] is Arnowitt, Deser and Misner (l. 379 to 381).
- P14 (l. 303): "Another alternative is to explore the use of focused gravitational radiation
  emission as a way to accelerate drives over traditional momentum transfer methods"; "In the work
  here, we assumed that d u_i/dt = 0 in the passenger region during the acceleration phase of the
  warp drive, but this is not a requirement in general solutions. It is possible that the presence
  of non-zero shift vector may not be the key source of geodesic transport in all solutions if
  carefully constructed spatially varying lapse and metric spatial terms exist in the passenger
  volume."
- P15 (l. 300): "One possible approach is to have the bubble accelerate by simply accelerating the
  coordinate center and increasing the magnitude of the shift vector accordingly. However, this
  approach gives the exact same issue as the Schwarzschild Drive [16] [...] This approach changes
  the metric such that it now requires a negative energy density throughout space, asymptotically
  approaching zero at infinity."
- P12 (l. 305): "the first constant velocity subluminal physical warp drive solution to date that is
  fully consistent with the geodesic transport properties of the Alcubierre metric. It provides
  geodesic transport of observers while also satisfying the NEC, WEC, DEC, and SEC."

Nobody disputes P11, P14 or P15; they are the authors' own open questions. The critique's objection
to the comoving frame was register row C6, settled as a result in note 19. The histories below keep
the shell's
centre where it is, so they are not the route of P15.

## 3. The two histories

The paper's metric in its comoving coordinates (units G = c = 1, t is c times the time of a far-away
clock; N, B and S are the profiles of the replica at compactness 1/3, as in note 19):

    g_tt = −N(r)²,   g_ij = δ_ij + (B(r) − 1) x_i x_j / r²,   g_tx = −v S(r).

Written in slices of constant t it has the lapse α with α² = N² + β_k β^k, the shift β_j = g_tj,
the slices' metric h_ij, and the extrinsic curvature K_ij = (D_i β_j + D_j β_i)/(2α), since h_ij
does not depend on t.

### 3.1 First history: the clock rates kept

We let v depend on time, v(t), and change nothing else. At every moment this is the paper's solution
for the shift of that moment. What the matter must then do follows from Einstein's equations, and
has a short exact form:

- The energy density and the momentum density that the observers at rest in the slices measure are,
  at every moment, those of the stationary solution with the same shift. The two constraint
  equations fix them, and these contain h_ij and K_ij only, with no derivative in time.
- The stresses differ from the stationary ones by

      ΔS_ij = −λ (K_ij − h_ij K) / (8π α),   λ = (v′/v) N²/α²,

  where v′ = dv/dt. This follows from the evolution equation for K_ij, in which the time derivative
  of K_ij is the only term that the change of v adds; K_ij is proportional to v/α. By the momentum
  constraint the divergence of K_ij − h_ij K is 8π times the momentum density, so, up to a term with
  the gradient of the lapse, the divergence of ΔS_ij is −λ/α times the momentum density: ΔS_ij is
  the stress whose force changes the momentum of the circulating matter at the pace asked for.
- The second derivative of v does not enter.

Check against warpax, which differentiates the metric exactly and knows none of this (log l. 44 to
48): at 109 points on a ray off the axes, with v = 0.012, v′ = 0.001 per metre and v″ = 3e-5 per
square metre, the stress-energy of the changing metric minus that of the stationary one equals the
closed form to 3.2e-15 of its largest component, the energy and momentum densities change by 3.3e-15
and 3.6e-16 of that, and adding v″ changes nothing (8.4e-17).

### 3.2 Second history: the clock rates tilted

Keep h_ij and β_j as they are and multiply the lapse of the first history by 1 + s ε x S(r), with
ε = v′/(N0² + v²) and s = 1; that is, g_tt = −α² (1 + s ε x S)² + β_k β^k. S is the paper's own
shift
profile, 1 in the cabin and 0 beyond 21.6 m. So the exterior is untouched, and before and after the
switch-on, where v′ = 0, the metric is that of the first history. In between, clocks held to the
shell run faster towards the front: over a length L along the axis their rates differ by the
fraction v′ L/N0², which is a L/c² for the push a of section 5 (to 3 parts in 10^4), the ordinary
difference between clocks at two heights; 1.1e-15 for one Earth gravity and 10 m.

In the cabin the metric is −(N0² + v²)(1 + ε x)² dt² + (dx − v dt)² + dy² + dz². It is flat again
(log l. 7), now in the coordinates of an accelerated frame, with the acceleration such that the
point x = 0 of the shell falls freely.

What this history asks of the wall, against the stationary solution of the moment (log l. 50 to 52;
warpax's exact differentiation at shift 0.02 and constant v′): a largest principal change of the
stress of 591.8 m × v′ × ρ0, on the axis at 12.6 m on the rear side, which is 5.6 times that of the
first history (section 6); the energy density of the slices changes by at most 0.019 m × v′ × ρ0.
Unlike in the first history the second derivative of v enters here; the numbers are for constant v′.

A picture from weak-field gravity **[mine]**, continuing the one of note 19 (section 10), where the
wall is a coil and the shift in the cabin is the potential that its current leaves there. A current
that changes induces a field along the axis; in the first history that field is what sets the
cabin's contents moving. In the second the wall adds an ordinary gravitational field that cancels
it.

### 3.3 What the histories are not

They are prescribed, with the matter read off from the metric, as in the paper itself; no law of
motion of any material is solved. That the wall keeps its shape and its place is put in: S is
exactly zero beyond 21.6 m, so out there the metric does not depend on time at all. "Shape" is the
metric of the slices of constant t; measured with rods at rest in the shell, the cabin is longer
along the axis by the factor √(1 + v²/N0²) once the shift is on, 0.034 % at the paper's shift, in
both histories. The two
histories differ at first order in v′, which is the order of everything they do to the cabin; s = −1
is a third of the same kind, and any s is one. Nothing here selects among them. The first
satisfies the paper's assumption (P6), which the paper itself calls "not a requirement" (P14).

## 4. The cabin: loose bodies

**First history.** Where N = N0, B = 1 and S = 1 the metric is

    ds² = −N0² dt² − 2 v(t) dt dx + dx² + dy² + dz² = −(N0² + v²) dt² + (dx − v dt)² + dy² + dz².

With X = x − ξ(t), ξ′ = v, and dT = √(N0² + v²) dt this is −dT² + dX² + dy² + dz²: flat space, for
every history v(t) (log l. 3 and 6: all 256 components of the curvature vanish). A uniform shift
that
changes in time is a change of coordinates inside the cabin. What is not a matter of coordinates is
the motion of the wall's inner face against the bodies in the cabin. Hence:

- A free body moves on a straight line in (T, X). One that was at rest in the shell before the
  switch-on stays at fixed X: in the shell's coordinates it moves as x = x0 + ∫ v dt, and its
  covariant velocity component u_x stays zero (log l. 4). It feels nothing.
- Its speed as measured by an observer held to the shell is w = v/√(N0² + v²). For the paper's shift
  and N0 = 0.761735: w = 0.02625 c = 7,869 km/s; on the far-away clock dx/dt = v = 5,996 km/s (log
  l. 9, 10). The natural measure is the rapidity asinh(v/N0) = 0.02625.
- After a switch-on that is fast against a microsecond, a body that started at the centre is 3.4 m
  out (up to there the clock rate is uniform to 1e-9 and the radial metric to 6e-8, log l. 76) after
  0.57 microseconds on the far-away clock, where the smoothed wall's density reaches a thousandth
  of its peak (4.2 m) after
  0.70, and would be at the nominal inner face (10 m) after 1.67 (log l. 12 to 15; the density is
  above a millionth of the peak from 3.0 m on, log l. 24, 25). Note 19 gave "about a microsecond"
  for the same crossing, and 0.69 microseconds for 4.16 m.
- To be still afloat when the shift is fully on, the body must not have used up its room before:
  with v′ constant the switch-on must then take less than 1.13 microseconds on the far-away clock
  for 3.4 m of room and 3.34 for 10 m, which is 0.86 and 2.54 on the cabin's clock (log l. 22, 23).
  For
  any other course of v(t) the condition is on the push of section 5: its largest value has to reach
  c² (cosh η − 1)/d for a room d, with η the rapidity above, which gives the pushes of log l. 22,
  23.
- Counted far away, the body's energy per unit rest energy rises from 0.76174 to 0.76200. Leaving
  the shell takes 1, which is a speed of 0.648 c in the cabin (log l. 26). The switch-on launches
  nothing out of the shell.
- The law holds for a falling shift as for a rising one. A body that floated at rest in the shell
  while the shift was on is a straight line in (T, X) too, and after a switch-off it is left moving
  backwards at the same w.

Check in the 3D replica (log l. 34 to 37): a free body started at rest off the centre and followed
with warpax's geodesic integrator through a switch-on lasting 667 ns keeps |u_x| below 8.2e-11,
follows x0 + ∫ v dt to 9.1e-9 m over 3.05 m, does not move in y or z, and ends with dx/dt = v to ten
digits and with w = 0.02624680 against the law's 0.02624680.

**Second history.** The same switch-on, with a body released at the centre (log l. 40): it moves by
6e-16 m and ends with dx/dt = −3e-18, at rest against an observer held to the shell. Its component
u_x is then −v u^t and not zero: it is at rest in the shell, and it is not one of the observers of
the paper's equation (8). With s = −1 the body has moved 4.2 m by the time the shift is on, to where
the wall's density reaches a thousandth of its peak, and ends with dx/dt = 0.0400, at 5.2 % of light
speed against the shell (log l. 41). By algebra: the cabin of this history is flat, and the
connection component that accelerates a body at rest at the centre vanishes (log l. 7).

Off the centre the rest is not exact. Free bodies at rest against each other keep their distance,
while rods at rest in the shell come to measure √(1 + v²/N0²) = cosh η per unit of x along the axis
(section 3.3). A loose body released at x0 therefore ends at rest in the shell at x0/cosh η: nearer
the centre by 3.4e-4 of x0, a third of a millimetre per metre, whatever the pace. A body held off
the centre feels a push of second order in the pace. Both were found by the second independent
check with a calculation of its own (section 11); the first follows from the cabin's metric as
given here, the second is not computed in this folder.

**On the paper's statements.** P6 sets u_i = 0 "to consider possible solutions connected to some
prior acceleration phase which maintained d u_i/dt = 0". In the first history d u_x/dt = 0 holds for
every free body in the cabin, at any pace, so it is such a phase; in the second it does not hold.
For a body with u_i = 0 the condition says that the lapse does not vary across the cabin, and that
is where the two histories differ. What the first history does to the cabin's loose contents needs
no more than the condition and the end state: a body that keeps u_i = 0 moves, in the end state, at
the speed w given above against the shell, whatever the wall did in between. The
passengers the first history produces are the observers of equation (8), and equation (8) is their
motion through the cabin: dx/dt = v relative to the coordinates in which the wall stays in place.
P13 says the bubble matter moves aligned with "the passenger volume"; for the volume, the region
inside the wall, that holds in these coordinates by construction (the wall stays at fixed
coordinates; its matter circulates within it, note 19, section 4). It does not hold for the
observers of equation (8). In Alcubierre's own coordinates the observers with u_i = 0 inside the
bubble move at the bubble's velocity, so region and observers stay together; in the shell's comoving
coordinates they do not. Note 19 (section 10) called passengers at rest in the shell "the consistent
reading **[mine]**" and noted that the paper motivates its shift by a prior acceleration phase
instead. What this note adds: that phase, carried out on the paper's shell as it stands, produces
the observers of equation (8), who cross the cabin; a history that leaves the contents at rest in
the shell (the second) does not produce them. **[mine]** Read through equation (8) and the first
history, "geodesic transport" in the shell is transport of the cabin's contents across the cabin.

## 5. Bodies held to the shell

**First history.** A body at fixed x, y, z in the cabin has the proper acceleration

    a = c v′ / (N0 √(N0² + v²))        (v′ per second of the far-away clock),

directed against the motion of the free bodies (log l. 5; from warpax's connection at a point of the
replica: 1.723209505524e-3 per metre against the same twelve digits from the formula, log l. 38). It
is the same everywhere in the cabin. For those inside this cannot be told apart from the shell being
accelerated backwards: loose things fall towards the front wall, and a seat has to push its
passenger backwards to keep them in place.

At a constant felt acceleration a the switch-on takes (c/a) asinh(v/N0) on the cabin's clock. For
the paper's shift (log l. 17 to 20): 9.29 days at one Earth gravity (12.19 days on the far-away
clock); 9.3 gravities if it is to take one day; 223 gravities for one hour; 802,600 gravities for
one second.

The two results of the first history, the 2.6 % and the bearable push, do not occur together in this
cabin (log l. 17, 21 to 23). At one gravity a loose body reaches the front face, 10 m away, after
1.43 s
at 14 m/s, and is a held body from then on; to float through the whole switch-on at one gravity it
would need a cabin 3.2e12 m long. To be afloat at the end in the cabin as it is, a held body has to
feel 9.3e11 to 3.2e11 gravities at some moment (3.4 to 10 m of room); at a steady pace the switch-on
is then over in 0.86 to 2.54 microseconds on the cabin's clock. So for any switch-on a person could
bear, everything in the cabin ends up held,
feels the push for the whole time, and is at rest in the shell at the end.

**Second history.** A body held at the centre has no proper acceleration (log l. 42: 0.0 against
1.7e-3 per metre in the first history, same v and v′). Off the centre what remains is of second
order in the pace (section 4).

## 6. The wall

**First history.** The extra stress of section 3.1 is largest on the axis in the middle of the wall.
On the central plane (which, by the symmetry about the axis, represents every point; 15,186 points
on a 0.3 m grid) its largest principal value is 105.8 m × v′ × ρ0, at r = 14.4 m (log l. 54, 55; v′
per metre of light travel, ρ0 the peak energy density, 1.512e23 kg/m³ × c²).

- At a felt acceleration of one gravity v′ = 6.33e-17 per metre and the extra stress is 6.7e-15 ρ0
  (log l. 56). The static shell's own largest stress is 0.194 ρ0 (report, section 4.2).
- It reaches 1 % of ρ0 when the paper's shift is switched on in 706 ns on the far-away clock (log
  l. 57).
- All four energy conditions hold at every point of the plane while v′ stays below 5.11e-3 per
  metre at shift 0.02 (5.20e-3 at 0.01, 5.22e-3 at 0.005): the paper's shift in 13.1 ns on the
  far-away clock, 9.9 ns on the cabin's, with an extra stress of 0.54 ρ0 (log l. 60 to 62; margin
  −1e-4 ρ0 as in Parts 1 and 2). Above that the strong condition fails first, on the axis at 14.4 m,
  on the rear side while the shift rises and on the front side while it falls (log l. 63).
- This limit was found twice. First with warpax throughout: its exact differentiation of the
  changing metric and its test over all observers. Second from the stationary stress-energy (which
  is warpax's too; the metric, the grid and the threshold are shared) plus the closed form of
  section 3.1 for everything that depends on v′, with each condition decided from the energy density
  and the principal pressures (the eigenvalues of the mixed stress-energy tensor): 5.112e-3,
  5.201e-3 and
  5.223e-3 per metre at the three shifts, against 5.112e-3, 5.201e-3 and 5.222e-3 by the first (log
  l. 65 to 67). Independent of the first route are the part of the stress-energy that depends on v′
  and the test of the conditions.
- Taken one at a time at shift 0.02 (second route, log l. 67, 68): the strong condition holds up to
  5.11e-3 per metre (13.1 ns on the far-away clock), the dominant up to 8.93e-3 (7.5 ns), the null
  and the weak up to 9.23e-3 (7.2 ns). warpax's test agrees at 2 % below and above each of these
  limits (log l. 69).

**Second history** (log l. 51, 52, 70, 71). The extra stress is 591.8 m × v′ × ρ0 at its largest,
3.7e-14 ρ0 at a pace that would press with one gravity in the first history. The four conditions
hold while v′ stays below 8.46e-4 per metre: the paper's shift in 78.9 ns on the far-away clock,
60.1 on the cabin's; the strong condition fails first, on the axis at 12.9 m on the front side.
Decided from the eigenvalues of the same stress-energy the limit is 8.457e-4 per metre. At that
limit the extra stress is 591.8 m × 8.46e-4 per metre = 0.50 ρ0, and it is 1 % of ρ0 at v′ = 1.69e-5
per metre, the paper's shift in 3.9 microseconds on the far-away clock. These numbers rest on one
computation of the stress-energy in this folder (warpax's), with the conditions decided two ways;
the first independent check obtained 592 m and 79 ns with code of its own, which is not kept
(section 11).

So in neither history do the energy conditions put a useful limit on the pace. Two cautions. At the
fast end a history is no longer a slow passage through equilibria: 13 ns is less than the 133 ns
light needs for 40 m of empty space (180 ns through the shell, note 19, section 10), and a real
wall could follow such a history only if every part of it
were set to act on its own at the agreed moment. And the conditions say nothing about whether any
material can do it; for the constant flow itself note 19 found none among those it examined.

## 7. Mass, momentum and the paper's key question

Beyond 21.6 m the metric of both histories does not depend on time, and beyond the last of the
smoothed matter it is the Schwarzschild field of the same mass, 4.573e27 kg (log l. 29), at every
moment. That is how the histories are built, not something they show. A static exterior carries no
momentum; nothing is emitted, the shell stays where it is, and the field outside does not change.
(Signals sent through the shell do register the shift once it is on: light along it and against it
differs by 6.84 ns, note 19, section 10.)

P11 asks whether spinning up moves "the entire structure" forward "without the need for any energy
ejection". The histories here cannot answer that, because the structure's staying is put in. What
they show is narrower: histories exist in which the paper's shift is switched on in a shell that, by
construction, stays in place, with the energy conditions holding at any pace slower than tens of
nanoseconds.

Whether some other way of switching on could move it is a question for the conservation law that
P11 itself points to. For an isolated system in a space that is flat far away, the total momentum
measured far away (the ADM momentum of the paper's reference [2]) does not change. The momentum of
the structure itself can therefore change only by the momentum of what it sends out. That is a
standard result which we cite and do not derive. Under it a structure that starts at rest and
ejects nothing stays at rest as a whole; its parts can move against each other,
and that is what the first history does with the cabin's loose contents. The paper's next sentence
looks beyond that setting, to "non-vacuum spacetimes with non-Schwarzschild boundary conditions".
Our exterior is Schwarzschild by construction, and that case is not examined here.

## 8. What the shift is good for **[mine]**

Read through the first history the shift is a store: the difference in velocity that switching it on
puts between the shell and whatever floats freely in the cabin. Its size is the rapidity
asinh(v/N0): 0.026 for the paper's shift; 0.039 to 0.040 at the largest shift found allowed for this
shell (0.030 passed in Part 1 where 0.0333 failed, `work/matrix/RESULTS.md`, table of section 1;
0.0304 by bisection in note 19, `work/shift-matter/ceiling_3d.csv`, first row; log l. 27, 28, which
print the speed w, equal to the rapidity to three digits); about
1.6 to 2.1 times more with the best shift profile of note 19 (section 9); and about a micrometre per
second for a wall of a real material (note 19, section 6). Read through the second history the store
is empty: the same shift is on and the cabin's contents are where they were (section 4).

The use the paper names in P11 fits the first reading. If something pushes the shell forward while
the shift grows in step, the wall and the cabin's free contents could stay together and the
passengers feel nothing, until the store is used up. We did not compute a pushed shell, so this is
an expectation, not a result. Two things could change it: inside an accelerated heavy shell the
contents are also dragged along to some degree by the shell's mass alone (Lynden-Bell, Bičák and
Katz 1999, abstract only), by an amount we do not know for this shell; and the second history shows
that passing stresses of very small size in the wall change what the contents do.

The push itself is ordinary thrust on the whole mass. For scale: an ideal rocket whose exhaust is
light, bringing a mass to the speed u, turns e^(atanh u) − 1 times that mass into light. Which speed
of the shell, seen from far away, uses up the paper's shift depends on the dragging just named. For
three candidate speeds, 0.02, 0.0262 and 0.0345 (the shift itself, the speed w, and the v/N0² of
note 19, section 10), the fuel is 0.020 to 0.035 of the shell's mass, 15 to 27 Earth masses turned
entirely into light (log l. 29 to 32); which of them applies, or whether another does, is not
computed. The paper calls the rocket-like route "quickly untenable" (P11); its sentence is about
the matter needed to cancel the acceleration inside, which these numbers do not test. They are our
scale for one use of the paper's shift.

So in these histories the switch-on adds no engine and no trip. The verdict of note 19 stands: at
constant velocity the shell transports nothing. Switching the shift on in a shell that is kept in
place moves the cabin's contents by at most a few per cent of light speed relative to it in the
first history, and leaves them where they are in the second.

## 9. What was checked against what

| Statement | First | Second |
|---|---|---|
| First history: cabin flat for every v(t); free body x = x0 + ∫ v dt, u_x = 0 | sympy, exact (log l. 3, 4, 6) | geodesic in the 3D replica with warpax: 9.1e-9 m over 3.05 m (log l. 35 to 37) |
| First history: push on a held body | sympy, exact (log l. 5) | warpax's connection at a point of the replica: twelve digits (log l. 38) |
| First history: extra stress while the shift changes; energy and momentum density unchanged | closed form from the 3+1 equations (section 3.1) | warpax's exact differentiation: 3.2e-15 (log l. 45 to 47) |
| First history: fastest pace with the energy conditions holding | warpax's stress-energy and its test over all observers (log l. 60 to 62) | the closed form for the part that depends on v′, added to warpax's stationary stress-energy and decided by eigenvalues (log l. 65 to 67, 69) |
| Second history: a body at the centre stays, a held one feels nothing | sympy: cabin flat, no acceleration of a body at rest at the centre (log l. 7) | geodesic and connection in the 3D replica with warpax (log l. 40, 42) |
| Second history: extra stress | warpax's exact differentiation (log l. 51) | none in this folder; the independent check's own code gave 592 m (section 11) |
| Second history: fastest pace | warpax's stress-energy and its test over all observers (log l. 70) | eigenvalues of the same stress-energy (log l. 71); the independent check's own code gave 79 ns (section 11) |

WarpFactory is not used in this part. The replica metric it rests on was compared with WarpFactory's
slices in note 19 (`work/shift-matter/local_solver.py validate`).

## 10. Conditions, and what is not covered

- Both histories keep B and S, the shell's place and its exterior, and change v; the first keeps N
  as well. A switch-on in which the wall changes shape, or its matter bunches, also pulls on the
  cabin's contents by ordinary gravity; not covered.
- The two histories are members of a family (any s), and other families exist. Nothing computed
  here says which of them a wall of real matter would follow.
- Loose bodies are test bodies. A real load pushes back on the shell by its own small momentum; not
  computed.
- The law for free bodies is exact where N, B and S are uniform. In the replica N is uniform to 1e-9
  below 3.4 m, and B to 5e-10 below 3.0 m and 6e-8 below 3.4 m (log l. 75, 76); S is exactly 1 below
  8.4 m; the smoothed wall's density is above a millionth of its peak from 3.0 m and above a
  thousandth from 4.2 m (log l. 24, 25). In the cabin of the replica the
  stationary stress-energy is 9.9e-6 ρ0 and changes by 3.9e-8 ρ0 while v changes at 0.001 per metre
  (log l. 48).
- Second history: the rest of loose and held bodies is exact at the centre only (section 4); the
  wall's stress and limit are for constant v′ and shift 0.02, with one computation of the
  stress-energy in this folder. Where v′ itself changes, at the two ends of a switch-on, a further
  term with v″ appears that is not evaluated here.
- Energy conditions: central plane, 0.3 m grid, r between 0.5 and 29.5 m; first history at shifts
  0.005, 0.01 and 0.02 by two routes, second history at 0.02.
- Switching off: the cabin's law and the wall's limits hold for a falling shift as for a rising one
  (sections 4 and 6). A full cycle with a load that has met the wall is not followed.
- No radiation: the histories have none by construction. Changing mass currents emit gravitational
  waves in general; how much a real switch-on would emit is not estimated.
- A shell pushed from outside, or one that ejects mass (P11), is not computed (section 8). The
  paper's other routes, focused gravitational radiation and a varying lapse or spatial metric in
  the passenger volume beyond the one tilt used here (P14), are not examined; moving the coordinate
  centre (P15) is the route the paper itself sets aside.
- The stationary shell's own difficulties are untouched: note 19 found no kind of matter, among
  those it examined, that both holds the shell and carries the flow.

## 11. What an independent check changed

Before publication a fresh reader, a separate session of the same model that saw the files and not
my reasoning, was asked to find what is wrong. It re-derived the cabin's law, the push and the
closed form, reproduced the closed form with code of its own (exactly on a test metric, to 2.7e-15
on the replica), reran the geodesic, reproduced the stored log, and reproduced the fastest pace of
the first
history with its own implementation (5.110e-3, 5.201e-3 and 5.222e-3 per metre; strong condition
first, at the same point). It found no error in a number, a derivation, a quotation or the script.
It found seven things wrong with what the draft concluded, and each changed the text:

1. **The cabin's result belonged to the prescription.** The draft had one history and called it
   "the one" way of switching on. The check built the second history of section 3.2, with the same
   start, end, shell and exterior, in which the contents do not move, and obtained
   592 m × v′ × ρ0 for its stress and 79 ns for its fastest pace with code of its own, which is not
   kept. I recomputed it (log l. 7, 40 to 42, 50 to 52, 70, 71) and it stands. Sections 1, 3, 4, 5
   and 6 now carry both, the paper's
   own caveat is quoted (P14), and the conclusion is conditional on the paper's assumption.
2. **"Ends up at 2.6 %" and "9.3 days at one gravity" excluded each other** in a cabin of this
   size, and the draft gave both as if they belonged together. Sections 1 and 5 now say which holds
   when (log l. 21 to 23).
3. **"Seen from outside nothing happens" and "the key question gets the answer no" were inputs.**
   The shell's staying and the static exterior are prescribed. Section 7 now says what the histories
   show and what rests on the cited law alone, quotes the paper's next sentence, and no longer says
   that an observer outside cannot tell that anything happens (light through the shell does differ,
   note 19).
4. **A reading was stated as fact.** "These loose bodies are the paper's own passengers" is now "the
   observers of equation (8)", with note 19's reading beside it. "The wall's matter is at rest in
   the coordinates" was wrong (it circulates, note 19, section 4) and is corrected, and the sentence
   on the Alcubierre metric now names the coordinates it holds in.
5. **The 13 ns** carried no clock, was the strong condition alone, and rested on one implementation
   while being quoted as a headline. Section 6 now names the clocks, gives each condition, and has a
   second route.
6. **The rocket.** The 20 Earth masses assumed which speed of the shell uses up the shift; the
   range is 15 to 27. "The number says how quickly" claimed more than the number shows. Section 8.
7. **Smaller.** "First matter at 4.2 m" was a threshold of a thousandth of the peak density; "0.033"
   as the largest allowed shift had failed in Part 1 (0.0304 by bisection); a table row in the
   report had two cells of three; a label in the figure sat on the wall; "no material is known" is
   "none among those examined"; switching off and the paper's other routes were missing from what
   is not covered.

A second fresh reader then went over the rewritten text. It confirmed the quotations, the log
references and the new derivations by calculations of its own, and found four statements wrong as
written and a number of places that still claimed more than is shown.

- Corrected after it: the conservation law of section 7 (the total momentum measured far away does
  not change at all; what changes by the amount sent out is the momentum of the structure); "every
  free body keeps u_x = 0" in the report (every free body keeps its u_x, and one that was at rest
  has
  zero); the uniformity of the cabin (the 1e-9 held for the clock rate, not for the radial metric;
  log l. 75 to 77); references to this section for numbers it did not contain.
- Added after it: that the second history leaves loose bodies exactly at rest only at the centre
  (section 4); what the two routes of section 6 share; the clock of several times; that the second
  history's stress and limit rest on one computation in this folder; that the cabin's result of the
  first history needs only the paper's assumption and the end state (section 4).
- Reworded after it: "is the paper's assumption" to "satisfies"; "not a drive" to "by itself, not
  a drive"; the fuel range as three candidate speeds; "thrown forward" to "set moving forward";
  sentences that still worded the prescription as an outcome.

What the checks do not replace: nobody outside this project has read this note.

## 12. References

- R. Arnowitt, S. Deser, C. W. Misner, "The Dynamics of General Relativity", the paper's reference
  [2] (l. 379 to 381). Cited for the conservation of total momentum; not read for this note and not
  in `sources/`.
- D. Lynden-Bell, J. Bičák, J. Katz, "On Accelerated Inertial Frames in Gravity and
  Electromagnetism", Annals Phys. 271, 1 (1999), arXiv:gr-qc/9812033. Abstract only (note 19).
