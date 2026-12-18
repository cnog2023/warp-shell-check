# Note 17: Le's elastic shell, first pass (stopped on the clock)

14 December 2026, 12:43 to 13:00. Carlos asked for the elastic-shell step to be started and stopped
at 13:00, whatever its state. This note records what was done in those minutes and what was not.
Source: An T. Le, "Relativistic elastic shells: material support and cavity geometry",
arXiv:2605.25417v3, text in `sources/papers-text/2026_le_relativistic_elastic_shells_2605.25417.txt`
("l. N" is a line of that file); code and data in the local warpax clone,
`repos/warpax/examples/11_elastic_shell.py` and `repos/warpax/results/elastic_shell/` (MIT, read
only). Judgements are marked **[mine]**.

## 1. The answer for Carlos

- **The solid wall is not settled either, and the author says so himself.** Le proves that his solid
  shell holds its radius when nudged, for weak gravity only, and that it cannot be made to grow by
  twisting. For the wrinkling kind of disturbance, the one that destroys thin fluid shells, he
  writes that stability is unresolved. He also warns that results for thin shells cannot simply be
  carried over to a thick solid one. So the open question of note 16 is open in the literature, not
  only in our reading.
- **His example runs here and gives his numbers.** Nine seconds, identical to twelve digits.
- **A properly balanced solid needs about a quarter of the peak stress the paper's construction
  needs,** at the same compactness: 0.18 times the compactness against our 0.76. That softens our
  strength number by a factor of four and changes nothing about the conclusion: the gap to a real
  material is still a factor of about a hundred million.
- **One of our own checks got a caveat.** The thin-shell formula matches our hoop stress to one
  percent, and that holds at every compactness we scanned. It misses Le's shell by 16 percent. So the
  match belongs to the paper's construction and is not a law for every thick shell; why the two
  shells differ is not worked out.

- **The same solid carries the paper's compactness, on paper** (section 7, added in the last
  minutes). Turning gravity up in Le's own equations, with his benchmark material unchanged, gives
  balanced shells up to a compactness of at least 0.47, past the paper's 1/3. Near 1/3 the wall is
  squeezed by about 20 percent and its peak sideways pressure is about 0.09 of its energy density,
  less than half of the 0.19 the paper's construction needs. The material is an idealised solid in
  which sound travels at 0.58 of light speed, pushed far beyond the small strains its law was
  written for, and nothing here says the result is stable.

## 2. What Le's benchmark is

From `repos/warpax/results/elastic_shell/README.md`: units G = c = 1; reference radii (10, 20);
relaxed energy density m0 = 1e-6; bulk modulus m0/5; shear modulus m0/10. Result: free faces at
9.98529 and 19.98318, mass 0.0292968, compactness 2M/b = 2.93e-3, cavity lapse 0.99811338;
longitudinal sound speed squared 0.3333 to 0.3334 (`numerics.json`,
`radial_longitudinal_speed_squared_range`). The proportions are the Fuchs shell's; the compactness
is a hundredth of the paper's 1/3, and the material is relativistically stiff (sound at 0.58 c).

## 3. Reproduction

A scratch copy of example 11 with its input data (`work/elastic/_le_copy/`, ignored by git, never
committed) was run in our `.venv` (scipy 1.18.1, sympy 1.14.0, numpy 2.5.4): 9 seconds, exit code 0.
Against the packaged results: inner and outer radius, mass, inner stretch, maximum compactness and
the cluster's cavity lapse identical to the printed 12 digits; the 1001-row static profile agrees to
1.1e-12 in r, m, rho and p_t.

## 4. Stress ratios (`work/elastic/le_benchmark_ratios.py`, run on our regenerated profile)

| Quantity | Le's elastic shell | Ours, Fuchs construction |
|---|---|---|
| Peak tangential pressure / peak energy density | 5.30e-4 = **0.181 x compactness** | 0.76 x compactness (`work/shell/RESULTS.md` 6) |
| Tangential pressure across the wall | 3.03e-10 to 5.31e-10, a factor 1.75 | peaked at the inner wall |
| Integrated tangential pressure / integrated energy density | 3.96e-4 = 0.135 x compactness | 0.0774 at compactness 1/3 (note 16) |
| Integrated radial pressure / integrated energy density | 1.04e-4 = 0.035 x compactness | 0.0510 at compactness 1/3 (note 16) |
| Thin-shell junction value (1 - s)/(4s) | 4.73e-4; the shell is at 0.84 of it | 0.0782; the shell is at 0.99 of it |

Reading **[mine]**:

- The comparison is not like for like: uniform relaxed density against the Fuchs smoothed profile,
  one choice of moduli, compactness 0.003 against a scan that ends at 1/3. With that said, the
  factor of four in peak stress is large enough to report: the paper's construction concentrates
  the hoop stress at the inner wall, and an elastic equilibrium spreads it.
- Graphene's strength-to-energy ratio of 6e-10 (`REPORT.md` 4.2) would then allow a compactness of
  about 3e-9 instead of 8e-10. Against 1/3 that is still a factor of 1e8.
- The thin-shell benchmark of note 16 agreed to one percent for the Fuchs shell at compactness 1/3
  and is 16 percent off here. Checked the same day across our compactness scan
  (`work/stability/thin_shell_scan.py`): for the Fuchs construction the integrated tangential
  pressure is 0.990 of the junction value at compactness 1/3 and 1.004 to 1.008 of it from 1/10 down
  to 1e-4, where it equals 0.162 x compactness against Le's 0.135. The one-percent agreement is
  therefore a property of the Fuchs construction at every compactness, and not of thick shells in
  general. The difference between the two shells (their pressure split and density profile, in the
  sense of a virial balance) is not worked out.

## 5. What the paper says about stability (section 6.1, l. 880-925; abstract l. 88-93)

- Radial: a positive energy bound gives a lower bound on squared oscillation frequencies; the
  sufficient criterion "holds at sufficiently small coupling" (l. 904-905), that is, for weak
  gravity. Nothing is claimed at compactness 1/3. The theorem itself (Theorem I.1, l. 1543-1551) is
  a sufficient condition that can be evaluated for any given equilibrium: if the quantity in its
  eq. 85 has a positive lower bound across the wall, every radial eigenfrequency squared is at least
  that bound; for the benchmark the paper gives about 1.8e-3 in its units (l. 905-906).
- Twisting (odd parity): exponentially growing modes are excluded for every angular harmonic, with
  no bound on decay (l. 907-911).
- Shape-changing: "Nonspherical even-parity and rotating stability remain unresolved." (l. 913).
  The paper cites the perfect-fluid thin-shell result (growing even-parity modes at every sampled
  compactness, adiabatic index and multipole from 2 up, l. 914-916: Pitre, Schneider and Poisson,
  reference at l. 2388, our note 16) and a result on elastic membranes that are radially stable but
  unstable to dipolar displacements (l. 916-918: Mourão, Natário and Vicente, "Relativistic elastic
  membranes: rotating disks and Dyson spheres", reference at l. 2391, not read by us), and concludes: "Neither result decides the stability of this
  finite-thickness, self-gravitating solid." (l. 918-919).
- On transferring results: the limit of vanishing thickness "is singular" (l. 922), and neither the
  thin-shell instabilities nor his own estimates "can be transferred across that limit without a
  separate derivation" (l. 924-925). This applies to our note 16 as well: the sound-speed bound of
  0.37 c and the wrinkling instability are statements about thin shells, which is how note 16 and
  the report label them.

## 7. The benchmark material at rising compactness (`work/elastic/elastic_compactness_scan.py`)

The script executes, in memory and unmodified, the constitutive law and structure equations of Le's
example 11 with the relaxed energy density m0 multiplied by a factor (moduli kept at m0/5 and m0/10,
reference radii 10 and 20), and shoots on the inner tangential stretch with our own wider bracket.
At factor 1 it returns Le's benchmark (compactness 2.9321e-3, inner stretch 1.00147, faces 9.9853
and 19.9832, cavity lapse 0.99811). Ten seconds for the table.

| Factor on m0 | Compactness 2M/b | Faces a, b | Inner tangential n_t | Cavity lapse | Peak p_t / peak rho | Same / compactness | (rho - max abs p) / peak rho, minimum | Radial sound speed squared |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.93e-3 | 9.985, 19.983 | 1.0015 | 0.9981 | 5.30e-4 | 0.181 | 0.999 | 0.333 |
| 3 | 8.80e-3 | 9.956, 19.949 | 1.0045 | 0.9943 | 1.60e-3 | 0.182 | 0.997 | 0.333 to 0.334 |
| 10 | 2.93e-2 | 9.851, 19.829 | 1.0152 | 0.9810 | 5.42e-3 | 0.185 | 0.989 | 0.333 to 0.334 |
| 30 | 8.80e-2 | 9.535, 19.469 | 1.0488 | 0.9418 | 1.72e-2 | 0.195 | 0.965 | 0.334 to 0.337 |
| 60 | 0.177 | 9.012, 18.873 | 1.1096 | 0.8795 | 3.78e-2 | 0.214 | 0.923 | 0.336 to 0.344 |
| 100 | 0.298 | 8.199, 17.928 | 1.2197 | 0.7869 | 7.42e-2 | 0.249 | 0.847 | 0.344 to 0.368 |
| 150 | 0.466 | 6.838, 16.251 | 1.4623 | 0.6384 | 0.152 | 0.327 | 0.688 | 0.371 to 0.454 |
| 200, 300 | no equilibrium found with inner stretch between 0.99 and 1.60 | | | | | | | |

Reading **[mine]**, with the limits stated first:

- Limits. The shooting is ours and is validated only at factor 1. The material law is Le's
  quasi-Hookean model, written for small strain and here taken to stretches of 1.2 to 1.5. Only the
  radial longitudinal sound speed and the static-frame dominant-condition margin are reported; the
  other wave speeds, the conditions for all observers, and stability are not examined. Whether the
  missing equilibria at factors 200 and 300 mean a maximum compactness or a bracket that is too
  narrow is not determined.
- Within those limits: the same idealised solid that Le uses at compactness 0.003 has equilibria
  on both sides of the paper's 1/3 (0.298 and 0.466), with the dominant-condition margin positive
  and the radial sound speed below light. Interpolating between the two, the peak tangential
  pressure at 1/3 is about 0.09 of the peak energy density, against 0.194 for the Fuchs
  construction (`work/shell/RESULTS.md`).
- So the strength demand of the paper's shell is in part a property of its construction: an elastic
  equilibrium of the same proportions needs about half the peak stress at the paper's compactness
  and about a quarter of it in weak gravity. The material that does it is hypothetical: a solid
  with sound at 0.58 c and a strength of nearly a tenth of its rest energy.

## 6. Not done (stopped at 13:00)

*Added 18 December 2026 (note 19, section 4): an elastic solid at rest relative to the shell can be
a source for the static matter shell only. Matter that does not flow produces no shift, so the items
below concern the matter shell, not the warp shell.*

1. The elastic sequence of section 7 done properly: a run exactly at compactness 1/3, a check of
   our shooting against a boundary-value solver, the other wave speeds, the energy conditions for
   all observers with warpax, the maximum compactness of this material, and other moduli.
2. Why Le's shell sits at 0.84 of the thin-shell junction value and the Fuchs construction at 1.00
   (section 4, third reading): a virial accounting of both profiles.
3. Le's radial-stability criterion (Theorem I.1, eq. 85) evaluated along elastic equilibria of
   rising compactness: the statement was read, the proof and appendix K were not, and no evaluation
   was made.
4. Mourão, Natário and Vicente on elastic membranes: identified, not fetched or read.
5. Report section 4.3 and the wiki: one paragraph of the report updated today; no wiki section and
   no figure yet.
