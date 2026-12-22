# 21. Pushing the shell while the shift grows (22 December 2026)

Register row C15. Script, log and figure: `work/pushed-shell/` (README there). "Log l." means a line of
`work/pushed-shell/logs/pushed_shell.txt`. Paper lines are lines of
`sources/papers-text/2024_fuchs_constant_velocity_physical_warp_drive_2405.02709.txt`.

## 1. In plain words

- **The question.** Note 20 kept the shell in place and switched its shift on. Here the shell
  gains speed, as it would if a rocket pushed it, while the shift grows. The paper names this
  possibility itself: a "rocket-like solution" that "cancels out the acceleration effects for
  passengers inside", and doubts it because of the matter and the fuel it would take (P16 below).
- **What is put in.** One prescribed history. At every moment of the far-away observers' time the
  metric is the paper's solution as observers see it whom it passes at the velocity of that moment,
  with the shift of that moment. For a constant velocity and shift this is exactly the paper's
  solution. For changing ones it is a prescription, as in note 20. No rocket and no wall is modelled.
- **The shift can spare the cabin's contents the push, once.** In this history a loose body stays
  where it is in the cabin exactly when the shift v and the shell's velocity u keep v = N0² u (N0 =
  0.7617, the clock rate in the cabin). The paper's shift of 0.02 therefore covers one change of the
  shell's velocity of 0.0345 of light speed (10,333 km/s). Pushed at one Earth gravity as seen far
  away, that takes 12.2 days (9.3 days on the cabin's clock), and nothing in the cabin feels the
  push. Without the shift, in the same history, held bodies feel the push and loose ones fall back.
  Followed in the full 3D metric, a loose body stays within 3 billionths of a metre while the shell
  moves 5.25 m.
- **Tilted clock rates do the same without the shift.** In a second prescribed history the wall's
  clock rates are tilted along the axis while the velocity changes, and there is no shift at all.
  A body at the cabin's centre then also stays, with no limit on the speed; elsewhere in the cabin
  a loose body ends at rest in the shell, 0.034 % nearer the centre along the axis as far-away
  observers measure it. At one gravity the tilt asks the wall for a change of stress of about 4
  parts in 10^14 of its peak energy density (3.5 on the sampled ray, 4.2 near the axis). Whether
  matter can supply that tilt was not tested. With part of the tilt the same shift covers more
  speed, so the 3.4 % belongs to the first history, not to the shell.
- **The push still has to be paid.** One gravity for 2.4 Jupiter masses is a force of 4.5e28 N. An
  ideal rocket whose exhaust is light would radiate 1.3e37 W, the output of 35 billion Suns, and
  turn 27 Earth masses into light for this one change of speed, at any pace: fuel carried on top
  of the shell, an extra 3.5 % of its mass.
- **Where this history is not a rocket.** Einstein's equations say what the history asks for. In
  the cabin nothing, in the wall little, but in the empty space outside a stress where the
  far-away observers see no energy density: at one gravity a tension of 2 to 8e24 Pa at 30 m from
  the centre, depending on the direction. Matter that obeys the energy conditions cannot supply
  that. Added up over a sphere around the shell, this stress hands the shell momentum at its
  mass times its acceleration, to seven digits, through every sphere computed from 28 m to
  30 km. So in this history
  the surrounding space does the pushing; a real push comes from exhaust or from contact, and
  that is not modelled here.
- **The paper's remark on moving the centre, computed.** The paper says that simply moving the
  centre through the time slices "requires a negative energy density throughout space" (P15). For
  the shell without shift at 0.0345 of light speed we find that: the energy density outside is
  negative at every sampled point, −3.2 millionths of the wall's peak density at 30 m, falling off
  outwards, and the empty space is also asked for a momentum density, 7 thousandths of the peak
  density at 30 m. The boosted solution used here has neither.

## 2. The claims, quoted

- **P15** (l. 300): "One possible approach is to have the bubble accelerate by simply accelerating
  the coordinate center and increasing the magnitude of the shift vector accordingly. However, this
  approach gives the exact same issue as the Schwarzschild Drive [16], which takes a regular black
  hole solution and simply moves its center through the timeslices. This approach changes the
  metric such that it now requires a negative energy density throughout space, asymptotically
  approaching zero at infinity." Reference [16] is Schuster, Santiago and Visser (l. 435 to 438).
- **P16** (l. 301): "An obvious alternative is to imagine that some basic momentum transfer occurs,
  where mass is shed in the process of creating the momentum flux in the bubble. In this way, a kind
  of rocket-like solution could be possible that cancels out the acceleration effects for passengers
  inside. However, this approach also presents its own problems since the bubble likely requires
  large amounts of matter to cancel out acceleration inside, thus requiring an even larger ejection
  of mass to accelerate itself which becomes quickly untenable. In addition, creating the metric
  itself which describes this situation, has not been done in detail before beyond simple photon
  rockets [22]." Reference [22] is Wang and Lin (l. 459 to 462).
- **P14** (l. 303), already in note 20: "In the work here, we assumed that d u_i/dt = 0 in the
  passenger region during the acceleration phase of the warp drive, but this is not a requirement
  in general solutions." The formula is written as in note 20, and the spaces that the text file
  has inside its reference marks ("[ 16 ] ,") are left out in P15 and P16.

What is tested: of P15, the centre moved through the time slices, for the shell without shift and
at constant velocity (section 7). Of P16, the part that can be given numbers: what one use of the
paper's shift cancels, and what the push costs (sections 4 and 6). "The metric itself which
describes this situation" is not created here: the history below has no exhaust.

## 3. The history

Units G = c = 1, lengths in metres, t is c times the time of observers at rest far away. In the
shell's own coordinates (t′, x′, y, z) the paper's solution with shift v is, as in note 20,

    g_t′t′ = −N(r)²,   g_t′x′ = −v S(r),   g_ij = δ_ij + (B(r) − 1) x_i x_j / r².

Observers whom this shell passes at the constant velocity u use t and x with

    t′ = γ (t − u x),   x′ = γ (x − u t),   γ = 1/√(1 − u²),

a Lorentz boost: the same solution in other coordinates, flat far away, with the shell's centre at
x = u t. The history replaces the constants by functions of time. At every moment t the metric is
this boosted solution with the velocity u(t), the shift v(t) and the centre at ξ(t), ξ′ = u
(`boost_far` in the script).

- For constant u and v it is exactly the paper's solution. Its stress-energy is the paper's, and
  the energy conditions, which do not depend on the observer, hold as they do there. The space
  outside is empty: 3.5e-12 of the wall's peak density ρ0 at the sampled points, which is the
  accuracy of the replica's tables (the shell at rest gives 1.5e-12 at the same points; log l. 36).
- For changing u and v it is a prescription. Far away the metric goes over into the flat one, in
  which the observers at fixed x are free, but only as 1/r: at a finite distance those observers
  are still pushed a little (at u = 0, d g_tx/dt = u′ (N² − g_xx), about −u′ (2M/r)(1 + n_x²) far
  away; by hand, after the second independent check), and the stress of section 6.2 carries the
  whole push through every sphere computed, out to 30 km. The shell of this history is therefore
  not an isolated body. What the history asks of the wall and of the space outside is in
  section 6.
- In the cabin (N = N0, B = 1, S = 1) no component of the metric depends on position (log l. 3).
  The components depend on time, so the cabin is flat only up to terms of second order in the pace.
  During the fast push of section 4.4 (667 ns) with the shift in step these terms amount to a
  stress-energy of up to 1.4e-4 ρ0 at the cabin's centre, 1.0e-4 half-way (log l. 24, 57). At a
  steady pace they scale with its square, which makes about 1e-29 ρ0 at one gravity (my arithmetic
  from the half-way value, where the pace is at its largest and does not change).

## 4. The cabin

### 4.1 Loose bodies

Because the cabin's metric does not depend on x, a free body keeps its covariant momentum along x.
A body that was at rest before the push has none, and then (log l. 4)

    dx/dt − u = (v − N0² u)(1 − u²) / (1 + 2uv − N0² u²).

It stays at rest in the shell exactly when v = N0² u. The same condition makes the shell's centre
a free path: the centre's momentum along x per unit rest mass is γ (N0² u − v)/N0 (log l. 5).

- With the shift in step, v(t) = N0² u(t), loose bodies keep their place. The paper's shift 0.02
  covers a change of the shell's velocity of v/N0² = 0.03447 (10,333 km/s); the largest shift found
  allowed for this shell, 0.0304 (note 20, section 8), covers 0.0524 (log l. 11).
- Without the shift a loose body falls back. An observer held to the shell measures its speed as
  exactly N0 u (log l. 6), in the end 0.02626 of light speed, 7,871 km/s (log l. 12). Seen from
  far away it is still carried along, at u (1 − N0²)/(1 − N0² u²), 42 % of the shell's velocity
  (the formula above with v = 0); that belongs to the prescription. The speed N0 u is the speed w
  of note 20 with the opposite sign: the shift growing in a shell at rest sets loose bodies
  moving forward at w, the push without shift sets them moving backward at N0 u, and for
  v = N0² u the two agree to first order in the speeds (0.02625 and 0.02626).
- Of the three speeds that note 20, section 8, left open (0.02, 0.0262, 0.0345), this history
  gives the third. It is the velocity v/N0² of note 19, section 10.
- The relation v = N0² u belongs to this prescription, which boosts the solution in the paper's
  own coordinates. With the clock rates tilted the relation is another (section 5). So which
  change of velocity one use of the shift covers in a shell made of matter is open.
- Off the centre the place is kept in the far-away coordinate: the body's distance from the centre
  along x at one far-away time does not change. In the shell's own coordinate x′ = γ (x − ξ) that
  distance is larger at the end by the factor γ, 0.059 %, and measured with rods at rest in the
  shell by the factor √((1 + N0² u²)/(1 − u²)), 0.094 %, whatever the pace (my arithmetic from
  u = 0.03447; with v = N0² u the x direction of the far-away slices lies in the rest space of the
  floating bodies, and g_xx there is that factor squared).

### 4.2 Bodies held to the shell

A body held at the centre feels (log l. 7, 8)

    a = c² |d/dt [γ (N0² u − v)]| / (N0 √(N0² + v²)),

with t in metres. Without shift this is γ³ c² u′, the push that far-away observers see, as in
special relativity. With the shift in step it is zero. With the shell at rest it is the law of
note 20, section 5.

### 4.3 Numbers at one gravity

Pushed at 1 g as seen far away, the shell reaches 0.03447 of light speed after 1.0537e6 s, 12.20
days on the far-away clock and 9.29 days in the cabin (log l. 12). Note 20, section 5, found 12.19
and 9.29 days for the shift growing alone with a push of 1 g on held bodies. The two agree to
0.01 %, the second order in the speeds, as they must: there the growing shift pushed held bodies
with 1 g; here the push of 1 g is what the growing shift cancels.

### 4.4 The check in the 3D metric

Free bodies were followed by warpax's geodesic integration in the 3D metric of the history, in
far-away coordinates, through a push of 667 ns to the velocity 0.03447, during which the shell's
centre moves 3.447 m (log l. 18).

- Shift in step, body released off the centre at (−1, 0.5, 0.2) m: it moves 5.252476 m with the
  shell; its distance from the centre along x changes by at most 2.5e-9 m, y and z not at all (log
  l. 19).
- No shift, body released at (1, 0.5, 0.2) m: it falls back by 3.045601 m, within 1.1e-8 m of the
  law of section 4.1 throughout, and ends at 0.02625584 of light speed against the shell (law
  0.02625584) (log l. 20).
- A body held at the centre while u = 0.02 changes at 0.001 per metre: 1.000600300140e-3 per metre
  from warpax's connection without shift, the same thirteen digits from the law; zero with the
  shift in step; 9.995660412564e-4 with the shift fixed at 0.02, again the law's thirteen digits
  (log l. 22, 23).

## 5. Tilted clock rates instead of the shift

Note 20's second history tilted the wall's clock rates. The same works here, as a second
prescribed history. Multiply the lapse of the far-away time slices by

    1 − s γ³ u′ (1 − N0² u²) X S(r′),   X = γ (x − ξ),

with s = 1 and no shift (`tilted` in the script). In the cabin the metric then depends on x
through this factor only. By the geodesic equation the momentum along x of a free body at the
centre that moves with the shell then grows at the rate N0 γ³ u′, and that is the rate at which
the momentum of the shell's centre, N0 γ u, has to grow. So the centre is a free path. In the 3D
metric a body released at the centre moves 5.252476 m with the shell and stays
within 7.6e-9 m of the centre (log l. 21).

- The tilt lowers the clock rates towards the front while the shell speeds up. In the cabin that
  is a gravitational field pointing forward with the strength of the push **[my picture]**.
- It asks the wall for a change of stress of at most 322.4 m × u′ × ρ0 on the sampled ray and
  388.2 near the axis, with the energy density unchanged; at one gravity that is 3.5e-14 and
  4.2e-14 ρ0 (log l. 32, 51 to 55). Whether matter can supply it was not tested. On the Newtonian
  scale, a mass of 3.3e13 kg at 15 m pulls with one gravity, and that is 7e-15 of the shell's mass
  (log l. 16).
- It has no limit in speed: the tilt lasts as long as the push.
- With only a share s of the tilt, the shift needed is v = (1 − s) N0² u, to first order in the
  speeds. This follows from the law of section 4.2. We did not run it; the first independent
  check ran s = 0.5 with its own integrator and found the relation to hold to first order, the
  body not ending exactly at rest (section 11).
- The body stays exactly at the centre only. Off the centre a loose body ends at rest in the
  shell, a little nearer to the centre along the axis in the far-away coordinate: by 3.448e-4 of
  its distance for bodies released at (1, 0.5, 0.2) m and at 2 m ahead of the centre, the same
  for a body released at (1, 0, 0) m in a push twice as slow, and not at all for a body released
  1 m to the side (log l. 46 to 49). That is 0.034 % in the far-away coordinate, the size of the
  coordinate change in note 20's second history. Rods at rest in the shell read γ times the
  far-away coordinate distance, so by those rods the body ends 0.025 % farther from the centre
  (my arithmetic). Both independent checks reproduced the 3.448e-4 with integrators of their own;
  the second found, by fitting and without a derivation, that it is 1 − γ^(−N0²) to seven digits
  in its runs (3.4483e-4 from that formula with the numbers of log l. 10 and 11; section 11).

## 6. What the push asks for

### 6.1 The bill

These follow from the shell's mass, 4.573e27 kg (log l. 10), and the laws of motion as they hold
for the far-away observers; nothing of the history enters.

- Force for one gravity: 4.485e28 N (log l. 13).
- An ideal rocket whose exhaust is light radiates the force times c: 1.344e37 W, 3.51e10 times the
  Sun's output, and turns 1.496e20 kg into light every second (log l. 13).
- Its fuel for the speed 0.03447, at any pace: 0.0351 of the shell's mass, carried on top of it,
  1.604e26 kg, 26.9 Earth masses (log l. 14; the same as note 20's log l. 32). For the largest
  allowed shift, 0.0524 of light speed: 41.2 Earth masses (log l. 15).

On P16: with light as exhaust, the most economical kind, the mass shed for one use of the paper's
shift is an extra 3.5 % of the shell's mass, carried as fuel. A slower exhaust needs more: by the
rocket equation the ejected mass exceeds the shell's own when the exhaust is slower than about
5 % of light speed (0.03447/ln 2 = 0.050; my arithmetic). Either way what makes it large is the shell: 2.4 Jupiter
masses have to be pushed whatever is inside.

### 6.2 The history's own demand, at first order in the pace

Taken at the moment u = 0 with u changing at the rate u′, the part of the stress-energy that is of
first order in u′ was computed twice on a ray of 155 points from 1 to 39.5 m: by warpax from the
history's metric (half the difference between the rates +0.001 and −0.001 per metre), and from the
closed form of note 20, section 3.1, with the boost's shift profile in place of the paper's. The
two agree to 1.5e-14 of the largest component (log l. 26, 27).

- Energy density and momentum density do not change at first order (log l. 28).
- Cabin (r < 2.7 m): nothing (log l. 29).
- Wall (the replica's smoothed wall holds matter from 2.74 to 27.26 m): the largest principal
  change of the stress on the ray is 8.78 m × u′ × ρ0 at r = 19.75 m; at one gravity, u′ =
  1.091e-16 per metre, that is 9.6e-16 ρ0 (log l. 30). Near the axis it is 10.09 at r = 20.00 m,
  1.1e-15 ρ0 at one gravity, and across the axis 3.06 (log l. 51 to 55). The shift growing in step
  adds the stress of note 20 with v′ = N0² u′; the two were not computed together.
- Outside (r > 27.3 m, 49 points): the far-away slices' observers see no energy density and no
  momentum density, and at every one of the 49 points the three principal changes of the stress
  have both signs. At 30 m they are −4.546, +1.104 and +1.234 m × u′ × ρ0: at one gravity a
  tension of 6.74e24 Pa and pressures of 1.64e24 and 1.83e24 Pa. At 39.5 m they are −2.618,
  +0.637 and +0.707 m × u′ × ρ0 (log l. 31), smaller by about the square of the distance. The
  size depends on the direction: at 30 m the tension is 7.93e24 Pa near the axis and 2.26e24 Pa
  across it (log l. 51 to 55).

A stress where there is no energy density violates the null energy condition whatever its size,
for speeding up and for braking alike, because both signs occur. An observer who moves at a
speed β relative to the far-away ones, along the tension, measures a negative energy density,
β²/(1 − β²) times the tension. Against the scale of this project the amount is small: 5e-16 ρ0
at 30 m and one gravity (my arithmetic from log l. 31), where the verdicts of earlier parts use
a threshold of 1e-4 ρ0. But this is space that should be empty.

The momentum along x that passes outward through a sphere around the shell per unit far-away
time is the integral of N T_xj n^j over the sphere. The lapse N belongs to it because the
conservation law is written for √(−g) T^j_x, and √(−g) is the lapse times the volume element of
the slice. The integral is −3.396048 m × u′ at 28, 30, 33, 36 and 39.5 m, from warpax's stress
and from the closed form alike, and with the exact exterior field in place of the tables, which
end at 40 m, it is the same at 300 m, 3 km and 30 km (log l. 40 to 44, 59 to 62). The shell's
mass is 3.3960 m (log l. 10), and the log gives the ratio as −1.000000. So momentum flows inward
through every sphere at the shell's mass times the rate of change of its velocity. The draft of
this note integrated T^x_j n^j, with the index raised and without the lapse, and read 96 to 97 %
from it; the second independent check found the mistake (section 11), and the same log lines
keep the old integrand's value.

**[mine]** So in this history the push is the momentum that arrives through the surrounding
space, which the prescription fills with stress because it lets the outer field move rigidly
with the shell. For a wall pushed by contact or by its own exhaust, the outer field would differ
from the boosted one at first order in the acceleration; that field was not constructed.

## 7. The paper's remark on moving the centre

Take the shell without shift and move its centre along x = u t on the shell's own time slices,
without the boost: N and B as functions of the distance from the moving centre, nothing else
changed. The slices then have the extrinsic curvature K_ij = u ∂_x h_ij / (2N), and the constraint
gives the change of the energy density seen by the slices' observers, (K² − K_ij K^ij)/(16π). With
h = diag(B, 1, 1) along the radius and across it, f = B − 1 and ϑ the angle to the axis,

    change of the energy density = − u² f² sin²ϑ / (32π N² B r²),

which outside, where N² B = 1 and f = 2M/(r − 2M), is negative everywhere off the axis and falls
off as the fourth power of the distance.

- warpax's stress-energy of that metric against the constraint formula, 155 points, u = 0.03447:
  they agree to 2.3e-11 of the largest value (log l. 34).
- Outside it is negative at all 49 points: −3.195e-6 ρ0 at 30 m, the exterior formula giving the
  same four digits, and −9.277e-7 ρ0 at 39.5 m (log l. 35). With ρ0 = 1.512e23 kg/m³ (note 20)
  the value at 30 m is −4.8e17 kg/m³.
- The boosted solution at the same velocity has no energy density outside (log l. 36).

So the part of the paper's statement about moving a centre through the time slices is borne out
in the one case computed: no shift, constant velocity, the coordinates of the replica (areal
radius, the form of the paper's metric used throughout this project). Outside the wall the energy
density seen by the slices' observers is negative everywhere off the axis, at second order in
the velocity. It is zero on the axis and in the cabin, and inside the wall it is a small change
of a positive density. The same metric also asks the empty space for a momentum density at first
order: 6.85e-3 ρ0 at 30 m on the ray for u = 0.03447, and half of that for half the velocity
(log l. 56; found by the first independent check). Observers who move relative to the slices
therefore measure a negative energy density of first order in the velocity. The accelerated case
with a growing shift was not computed in that construction, and moving the centre in other
coordinates of the same shell is a different construction. At constant velocity the boost avoids
both. Section 6.2 shows what remains when the velocity changes: at the moment u = 0 the far-away
observers see no energy density at first order, but a stress in empty space, which observers in
motion measure as an energy density of either sign.

## 8. What the shift is good for, again [mine]

Note 20 ended with one use for the shift: a difference in velocity between the shell and what
floats in it. This note gives it numbers in one history. The paper's shift, switched on while the
shell gains speed, lets the cabin's contents float through a change of velocity of 3.4 % of light
speed. Four things limit what that is worth. The number belongs to the prescription (section
4.1). A tilt of the wall's clock rates, also prescribed, does the same for a body at the centre,
with no shift and no limit. The push costs the same with or without the shift: 27 Earth masses
of light for an ideal rocket. And nothing here says that a wall of matter and a real rocket
would follow this history; the stress it asks of empty space says that as it stands they would
not.

## 9. What was checked against what

| Statement | First | Second |
|---|---|---|
| A loose body floats when v = N0² u | algebra (sympy, log l. 4, 5) | warpax geodesic in the 3D metric (log l. 19) |
| Without shift it falls back at N0 u | algebra (log l. 6) | warpax geodesic (log l. 20) |
| The push on a held body | algebra (log l. 7, 8) | warpax's connection, thirteen digits (log l. 22, 23) |
| With tilted clock rates the centre is a free path | derivation in section 5 | warpax geodesic (log l. 21) |
| With tilted clock rates, off the centre | warpax geodesics, four starting points, one of them at half the pace (log l. 46 to 49) | both independent checks' own integrators in the cabin's metric (section 11) |
| The stress of first order in the pace | closed form of note 20 with the boost's profile | warpax from the history's metric (log l. 27) |
| The momentum that flows in through a sphere outside | the closed form integrated over the sphere (log l. 40 to 44, and with the exact exterior field l. 59 to 62) | warpax's stress integrated (same lines); the second independent check's own curvature code and quadrature (section 11) |
| Moving the centre: the change of the energy density | constraint formula and the exterior formula | warpax (log l. 34, 35) |
| Force, power and fuel | arithmetic from the mass | none; they are textbook laws applied to the mass of note 19 |

WarpFactory is not used here.

## 10. Conditions and what is not covered

- One prescribed history. No law of motion for the wall's matter and no model of a rocket, its
  exhaust or a contact force. The stress that the history asks of empty space (section 6.2) is a
  property of the prescription.
- The relation v = N0² u and the 3.4 % of light speed belong to the prescription (section 4.1).
  Whether matter can supply the tilt of section 5 was not tested.
- The demand of section 6.2 is the part of first order in the pace, at the moment u = 0, on five
  rays; it is not a maximum over the wall. The energy conditions in the wall during a
  push, and the fastest push, were not examined.
- The cabin is flat only up to terms of second order in the pace (section 3).
- The history with tilted clock rates was run for s = 1 without shift. Off the centre it has
  warpax's geodesics and the two checks' integrations in the cabin's metric, and no derivation.
- The metric's tables end at 40 m, so the space outside was sampled from 27.5 to 39.5 m; beyond
  that the integral over spheres uses the exact exterior field.
- Gravitational radiation, a wall that changes shape, and velocities that are not small are not
  covered. Nothing here concerns speeds above that of light.

## 11. What the independent checks changed

Two checks by fresh agents ran on 22 December before publication, each with code of its own
(their scripts are not kept in the repository). Their findings were recomputed here before they
went into the text, and log l. 50 to 62 were added for that; where a result is a check's own
and was not recomputed, the text says so.

**The first** read the whole note, the script and the log. The bodies off the centre (section 5)
and the integral over spheres (section 6.2) were added while it ran, and it looked at them last.
By hand it redid the cabin's
metric, the law for a loose body, the floating condition, the speed N0 u, the push on a held
body, the factors for rods, the tilt (the centre as a free path, the share law, its direction)
and the formula of section 7. With an integrator and curvature code of its own, in the cabin's
metric and with the exact exterior field, it found the same 5.252476 m and 3.045601 m for the
loose bodies, the same principal stresses at 30 and 39.5 m, the same −3.1945e-6 ρ0 for the moved
centre, and the arithmetic of sections 4.3 and 6.1. It found no wrong number. It changed these:

1. The stresses of sections 5 and 6.2 were given for one ray as if for the wall. They depend on
   the direction: 388.2 against 322.4 m × u′ × ρ0 for the tilt, 10.09 against 8.78 for the push
   in the wall, and at 30 m a tension of 7.9e24 Pa near the axis, 6.7e24 on the ray and 2.3e24
   across the axis (log l. 51 to 55).
2. "The energy density is zero and stays zero" holds for the far-away observers. Observers in
   motion measure an energy density, negative along the tension. Sections 1, 6.2 and 7 say so
   now.
3. The moved centre of section 7 also asks the empty space for a momentum density, at first
   order in the velocity (log l. 56). The draft had not seen it.
4. Section 2 said that P15 was tested "as stated". What is tested is the centre moved through
   the time slices, without shift and at constant velocity.
5. "A lopsided wall" worded a second prescribed lapse as a wall. Whether matter can supply the
   tilt was not tested. Sections 1, 5 and 8 and the figure are reworded.
6. The cabin's own stress-energy during the fast push is up to 1.4e-4 ρ0; the draft gave the
   1.0e-4 of the half-way moment (log l. 57).
7. The figure showed a push arrow although nothing pushes in this history, and labelled a change
   of position as a position. Redrawn.
8. Smaller: P14 was quoted from the middle of its sentence. A loose body without shift is still
   carried along at 42 % of the shell's velocity as seen from far away (now in section 4.1). For
   the tilt, the script's rate of 0.001 per metre is not exact: the check's full curvature gives
   322.369 at that rate and 322.348 at a rate a hundred times smaller, the same in the digits
   quoted. With half the tilt and half the shift its integration confirmed the share law of
   section 5 to first order, the body ending with a speed of 1.7e-6 against the shell.
9. It raised, without computing it, that v = N0² u depends on taking the boost in the paper's
   own coordinates. Section 4.1 now says that the relation belongs to the prescription.
10. For the integral over spheres it computed the limit far away with the exact exterior
    field, with the draft's integrand, which the second check found to be the wrong one.

**The second** checked what was added while the first ran: the integral over spheres, the bodies
off the centre in the tilted history, the remark on the rocket equation, and two rewordings.

1. An error. The draft integrated T^x_j n^j over the spheres and read from it that 96 to 97 % of
   the push arrives through them, more the larger the sphere. The flux that the conservation law
   prescribes is N T_xj n^j, with the lapse and the lower index. With its own curvature code and
   a quadrature over the whole sphere the check found −1.00000 times the mass times u′ at 28, 30
   and 39.5 m, and out to 100 km with the exact exterior field. Recomputed here: −1.000000 from
   28 m to 30 km (log l. 40 to 44, 59 to 62). Neither the check nor we derived why the flux is
   the same at every radius.
2. Section 7 worded the result as bearing out the paper's statement. That statement is about an
   accelerating centre with a growing shift; computed is a constant velocity without shift, and
   the energy density is not negative on the axis or in the cabin. Reworded.
3. "Far away the metric goes over into the flat one" is a limit that is reached slowly, and the
   stress carries the whole push through every sphere, so the shell of this history is not
   isolated (section 3).
4. Smaller: the fuel of the light rocket is 3.5 % of the shell's mass on top of the shell. The
   0.034 % of the tilted history compares coordinates; by rods the body ends 0.025 % farther
   out. The table of section 9 counted three starting points where there are four. The check's
   own integrations gave −3.448301e-4 m per metre at the three starting points on or near the
   axis, and it found by fitting that this is 1 − γ^(−N0²) to seven digits.

Not checked by either: the 3D geodesics through the wall region (their integrations stay in the
cabin), the "closed form" column of log l. 40 to 44 and 59 to 62 by the second, the report's and
the wiki's texts, and reference [16] itself.

## 12. References

- Fuchs, Helmerich, Bobrick, Sellers, Melcher and Martire, "Constant velocity physical warp drive
  solution", arXiv:2405.02709 (CC BY 4.0): section 5.3, quoted above.
- Notes 19 (section 10) and 20 (sections 3.1, 5 and 8) of this repository.
- Schuster, Santiago and Visser, "ADM mass in warp drive spacetimes", arXiv:2205.15950, the
  paper's reference [16]: cited by the paper for the Schwarzschild Drive; not read for this note.
