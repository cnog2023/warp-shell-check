# 22. The field around a shell pushed by its own light

22 December 2026, 15:26 to 16:00, a first pass on Carlos's word of the same day ("same approach",
stop at 16:00). Script, log, figure and README: `work/photon-rocket/`. "Log l. N" is a line of
`work/photon-rocket/logs/photon_rocket.txt`. Register row C16.

## 1. In plain words

- **The question.** Note 21 pushed the shell in a prescribed history that had no rocket in it. The
  push arrived through the empty space around the shell as a stress that matter obeying the energy
  conditions cannot supply. What does the space around the shell contain if the push comes from the
  shell's own exhaust, with light as the exhaust?
- **There is an exact answer for one kind of exhaust.** Kinnersley's photon rocket (1969) is an
  exact solution of Einstein's equations for a body of any mass on any path that loses mass as
  light. Taken as the field outside a body with the shell's mass, the space outside contains light
  streaming outward and nothing else (light as rays that leave the body's centre: pure radiation,
  not a solved electromagnetic field). We verified the solution twice: by algebra, and with the
  second toolkit to 15 digits.
- **The price is three times the fuel of a perfect beam.** In this solution the light goes out in
  all directions, more of it backward. Its energy density is nowhere negative only if the body
  turns mass into light at three times the rate of a perfectly directed beam. For one use of the
  paper's shift in note 21's history (3.4 % of light speed) that is 83.5 Earth masses of fuel,
  10.9 % of the shell's mass, against 26.9 Earth masses for a perfect beam. The factor three
  belongs to this solution's pattern of light, not to rockets in general.
- **The scale of the light.** At one Earth gravity the least rate is the output of 105 billion
  Suns. At 20 m from the centre, where the paper's wall ends, that is a flux a black body would
  emit at about 20 billion kelvin (21.5 for an observer standing there, 19 as counted far away).
- **What this does not say.** It is the field outside only. How the paper's wall and cabin join to
  it, what the shift does, and what passengers feel are not in this note. The body also loses a
  tenth of its mass during the push, so it is not the paper's shell of fixed mass.

## 2. The claim, quoted

P16 (l. 301 of `sources/papers-text/2024_fuchs_constant_velocity_physical_warp_drive_2405.02709.txt`),
its last sentence: "In addition, creating the metric itself which describes this situation, has not
been done in detail before beyond simple photon rockets [22]." Reference [22] is Wang and Lin,
"Field of an arbitrarily accelerating charged point mass" (l. 459 to 462).

What is tested: nothing of the paper's own. The note takes the simple photon rocket without
charge, puts in the shell's mass and asks what it requires of the space outside. That the paper's
sentence points to this solution is our inference from the title of [22]: neither [22] nor
Kinnersley's paper was read for this note (they are not in `sources/`). The metric below is written down from memory of the literature and stands here on
the verification of section 4, not on a quotation.

## 3. The solution

Units G = c = 1. A body moves on a worldline z(τ) with proper time τ, velocity ż, acceleration a
and mass m(τ). For a point x, the retarded moment u is the one at which light from the body
reaches x: (x − z(u))² = 0. With σ = x − z(u), the distance r = −σ·ż(u) and the null vector
k = σ/r, the metric is flat space plus one term (Kerr–Schild form):

    g = η + (2 m(u)/r) k k.

In coordinates (u, r, θ, φ) that move with the body, θ counted from the direction of the
acceleration, the same metric reads

    ds² = −(1 + 2 a r cos θ − a² r² sin² θ − 2m/r) du²
          − 2 du dr − 2 a r² sin θ du dθ + r² dθ² + r² sin² θ dφ².

Its stress-energy is pure radiation streaming outward along k (light in the ray limit, also
called null dust; not a solved Maxwell field),

    T = q k k,   q = (−dm/dτ − 3 m a cos θ) / (4π r²),

where a cos θ stands for a·k in general. With a = 0 it is Vaidya's radiating star, and with
dm/dτ = 0 as well it is Schwarzschild's solution.

## 4. What was verified

- Algebra (sympy, retarded coordinates, arbitrary functions a(u) and m(u)): for m = 0 all
  components of the Riemann tensor vanish, so the coordinates describe flat space seen from an
  accelerated body (log l. 2). For m(u) the Einstein tensor is 8π q du du and nothing else, and
  the curvature scalar is zero (log l. 3).
- warpax, Cartesian coordinates, Kerr–Schild form, for a worldline accelerated in two directions
  with a changing mass (the shell's mass, 3.396 m, times an exponential), 400 points on the
  light cones of the worldline, 25 to 60 m from the retarded position in the coordinates
  (retarded distance r from 23.5 to 66.8 m): the stress-energy from warpax's exact
  differentiation agrees with q k k to 1.3e-15 and 5.2e-15 of the largest component over all
  points, and to 1.5e-15 and 3.6e-15 of the size of the stress-energy at each point, in two
  cases (log l. 6, 7).
- Added up over all directions the light carries off energy at the rate −dm/dτ and momentum at
  the rate −m a (log l. 4). So the body gains momentum at m a: the push is the recoil of its own
  light.

## 5. The condition, and the fuel

Stress-energy of the form q k k with k null satisfies the null, weak, dominant and strong energy
conditions where q ≥ 0 and violates them where q < 0. Since cos θ runs from −1 to 1, q is nowhere
negative exactly when

    −dm/dτ ≥ 3 m a.

Below that rate the light's energy density is negative in a cone ahead of the body: in the
second case of section 4, where the rate is 0.38 to 0.39 of the threshold, at 124 of the 400
points, the same points by warpax and by the formula, and exactly those where the cosine of the
angle to the acceleration exceeds that ratio (log l. 7).

For a push along a straight line a dτ is the change of the rapidity, so at the least rate the
mass falls as exp(−3 × rapidity). A perfectly directed beam gives exp(−rapidity).

- For the change of velocity 0.03447 c of note 21 (rapidity 0.03448): fuel 0.1090 of the final
  mass, 4.984e26 kg, 83.5 Earth masses, at any pace; a perfect beam 0.0351, 26.9 Earth masses;
  the ratio is 3.106 (log l. 11). The perfect beam's figure is the momentum balance of special
  relativity, not a solution of Einstein's equations.
- The body is not one of fixed mass. If its own mass is spent, it loses 9.83 % of it during the
  push (log l. 11); at one gravity and the least rate the mass falls by the factor e in 117.9
  days (log l. 12). If the fuel is carried on top, the body is 10.9 % heavier at the start. So
  "a body with the shell's mass" holds at one moment, and the paper's shell of fixed mass is not
  what sits inside.
- The factor three belongs to this solution: its radiation is the same in all directions plus a
  part proportional to cos θ, and such a pattern stays non-negative only from that rate on. A
  better directed exhaust would need less fuel. No exact solution for one was looked for. The
  literature has further photon rockets that we did not read (section 10), and the independent
  check notes from the abstract of Damour's paper that the absence of gravitational radiation in
  Kinnersley's solution is special to its pattern, so other patterns are not simply the same
  with less fuel (not verified here).

## 6. Numbers at one gravity

From the shell's mass, 4.573e27 kg (log l. 9), at the least rate:

- 4.488e20 kg turned into light every second, 4.033e37 W, 1.05e11 times the Sun's output (log
  l. 10). The change of velocity takes 12.20 days as seen far away (log l. 12), as in note 21.
- At 30 m an observer at rest there measures an energy density of the radiation that is zero
  straight ahead, 3.075e25 J/m³ straight behind and 1.538e25 J/m³ on average, 2.26e-15 and
  1.13e-15 of the wall's peak density (log l. 14). Note 21's history asked the same place for a
  tension of 2 to 8e24 Pa with no energy density.
- At 20 m such an observer measures a flux of 1.215e34 W/m², which a black body would emit at
  2.15e10 K (log l. 13). This is a scale, not a model of the wall: a hot surface radiates into a
  half-space, not along rays from the centre.
- As far-away observers count them (q in q k k, with k normalised at the body) the same
  quantities are smaller by the factor 1 − 2m/r: 2.379e25 and 1.190e25 J/m³ at 30 m, 8.024e33
  W/m² and 1.94e10 K at 20 m (same log lines). The first version of this note gave these as if
  measured on the spot; the independent check found it (section 9).

## 7. What it means, and what it does not [mine]

Note 21 ended with the missing piece: the field outside a shell that is pushed by exhaust. For
light as exhaust, in the pattern of this solution, the piece exists as an exact solution, and the
energy conditions hold in the space outside from a definite rate of mass loss on. So the stress
that note 21's history asked of empty space is a property of that prescription, as that note
said, and not of pushing a body of this mass, as far as the space outside goes.

The note does not join the paper's shell to this field. The solution is that of a point mass; it
is used here only outside the body, where for this mass (3.396 m) it is regular: the radius 2m
is 6.8 m, inside the paper's cabin. Gravity at 20 to 30 m is strong, though (2m/r is 0.34 and
0.23), and that is where the factors of section 6 come from. Which wall, with which stresses, emits this light
and holds together under the push is open, and so is everything about the cabin: what passengers
feel, and what the shift adds.

## 8. Conditions and what is not covered

- The field outside only; one exact solution; light as exhaust in one pattern, in the ray limit
  (pure radiation along rays from the centre, not a Maxwell field); a body whose mass falls
  during the push.
- No wall, no cabin, no shift, no passengers. Not examined: whether a wall can emit this light,
  gravitational radiation, other patterns of exhaust, exhaust that is not light.
- The metric and its attribution are from memory of the literature (section 2). The verification
  in section 4 does not depend on that; the attribution does.
- Force, power, fuel and temperature are arithmetic from the mass and the condition of section 5.

## 9. What the independent check changed

One check by a fresh agent ran on 22 December before publication, with code of its own (its
scripts are not kept in the repository). It derived the metric in retarded coordinates from the
flat metric and a uniformly accelerated worldline, signs included (θ = 0 is the direction of the
acceleration, and more radiation goes backward), recomputed the Einstein tensor with its own
sympy code, and tested the Kerr–Schild form with its own curvature code on a worldline with a
closed-form retarded time (2.0e-13 and 7.1e-14 of the largest component, and negative density at
the same points as the formula). It checked that the Newton steps that carry derivatives give
exact second derivatives (two would do; the script uses three), the logic of section 5 and the
arithmetic of the log. It found no wrong sign, formula or arithmetic. It changed these:

1. The energy densities, the flux and the temperature at 20 and 30 m were given as far-away
   observers count them, as if measured on the spot. An observer at rest there measures 1.51 and
   1.29 times as much. Recomputed here; the log now gives both (l. 13, 14) and the text leads
   with the local values.
2. "Not of pushing a shell" (section 7) said more than was computed, which is the space outside
   a body of this mass. Reworded.
3. "Light" is pure radiation along rays from the centre (null dust), not a solved Maxwell field.
   Said in sections 1, 3 and 8 and in the script.
4. That the paper's sentence points to this solution is an inference from the title of [22],
   which is Wang and Lin's charged point mass. Said in section 2; the script's header had named
   Kinnersley's solution as if it were [22].
5. "We know of no exact solution" for a better directed exhaust: none was looked for, and the
   perfect beam's fuel is the momentum balance of special relativity, not a solution (section 5).
6. The body's mass falls by a tenth during the push, so the paper's shell of fixed mass is not
   what sits inside (section 5).
7. Smaller: the script now prints the range of the retarded distance and the agreement at each
   point (log l. 6, 7); the sampled distances are 25 to 60 m from the retarded position in the
   coordinates; Kinnersley's page numbers.

Not checked by it: the figure, the report's and the wiki's texts, warpax's curvature code (it
used its own), the content of the papers named in sections 2 and 10, and `profile(1/3)`.

## 10. References

- Fuchs, Helmerich, Bobrick, Sellers, Melcher, Martire (2024), arXiv:2405.02709, l. 301.
- W. Kinnersley, "Field of an arbitrarily accelerating point mass", Physical Review 186,
  1335–1336 (1969). Not held, not read for this note; the bibliographic details were confirmed by
  a web search on 22 December.
- W. B. Bonnor, "The photon rocket", Classical and Quantum Gravity 11, 2007–2012 (1994). The same.
- T. Damour, "Photon rockets and gravitational radiation", arXiv:gr-qc/9412063. Not read; listed
  because gravitational radiation is not examined here.
- Further photon rockets, as named by the independent check; not read and not verified by us:
  W. B. Bonnor, "Another photon rocket", Classical and Quantum Gravity 13 (1996); J. Podolský,
  arXiv:0806.2966 and arXiv:1006.1583.
- Notes 20 and 21 of this folder.
