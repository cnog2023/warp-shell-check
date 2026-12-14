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

## 6. Not done (stopped at 13:00)

1. The elastic solver at higher compactness, towards the paper's 1/3: whether solutions exist, and
   where the material law, the energy conditions or causality give out. This is the run "at our
   parameters" and it has not been attempted.
2. Why Le's shell sits at 0.84 of the thin-shell junction value and the Fuchs construction at 1.00
   (section 4, third reading): a virial accounting of both profiles.
3. Le's radial-stability criterion (Theorem I.1, eq. 85) evaluated along elastic equilibria of
   rising compactness: the statement was read, the proof and appendix K were not, and no evaluation
   was made.
4. Mourão, Natário and Vicente on elastic membranes: identified, not fetched or read.
5. Report section 4.3 and the wiki: one paragraph of the report updated today; no wiki section and
   no figure yet.
