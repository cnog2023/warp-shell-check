# Index of sources

Retrieved 18 October 2026 unless stated. Paths are relative to this folder. When one of our documents
cites a source, it gives the path and the location inside it: section, equation, figure, error number
or source line. `sources/papers/MANIFEST.tsv` lists every arXiv PDF with the title arXiv states for it,
so a mis-named file can be caught; PDFs from elsewhere are listed in the `PDFS` table of
`tools/fetch_sources.py`, which extracts their text with PyMuPDF, one `=== page N ===` marker per page.

## A. The two toolkits (`repos/`, local clones, excluded from git)

### WarpFactory, `repos/WarpFactory/`

MATLAB, MIT licence, Applied Physics (Christopher Helmerich, Jared Fuchs). Clone of `main` at
`03b10cb`, 23 May 2024; no commits since. No test suite. Documentation at
https://applied-physics.gitbook.io/warp-factory.

| Where | What it is and why it matters |
|---|---|
| `Solver/getEnergyTensor.m`, `Solver/utils/met2den.m`, `ricciT.m`, `takeFiniteDifference1.m`, `takeFiniteDifference2.m`, `c4Inv.m`, `cDet.m`, `einT.m`, `einE.m` | The metric-to-stress-energy pipeline: fourth-order central differences with edge fill, cofactor 4x4 inverse, Ricci loops, c^4/(8 pi G) scaling to J/m^3. Ported line for line in `work/precision-probe/` |
| `Metrics/WarpShell/metricGet_WarpShellComoving.m` | The Fuchs shell as actually built. Constant-density profile between R1 and R2; pressure from `TOVconstDensity`; four passes of moving-average smoothing on density (width 1.79 x) and pressure; mass recomputed from the smoothed density; lapse from `alphaNumericSolver`; the "warp" added to g_01 only, through `compactSigmoid` scaled by `vWarp` |
| `Metrics/utils/TOVconstDensity.m` | One line. The closed-form interior-Schwarzschild pressure of a uniform solid sphere of radius R2 and mass M, multiplied by the shell's density profile so it vanishes outside R1..R2. It is not an integration of the hollow shell's own TOV equation, which the paper's text says it is (§3.1 step 2, eq. 21) |
| `Metrics/utils/alphaNumericSolver.m` | Lapse by cumulative trapezoid of da/dr from r = 0 outward, then shifted so a matches Schwarzschild at the outer edge of the radial sample. The cavity's lapse is whatever results, below zero. Nothing imposes a(R1) = 0, which is the condition (B.3) the 2026 critique uses |
| `Analyzer/getEnergyConditions.m`, `Analyzer/utils/getEvenPointsOnSphere.m`, `generateUniformField.m` | The sampled observer check, directions times speeds, that Le 2026 measures against his matrix-inequality test |
| `Examples/4 Warp Shell/W1_Warp_Shell.mlx` | The live script that builds and analyses the shell. Binary; needs MATLAB to open |
| `LICENSE`, `CONTRIBUTING.md` | MIT; forks and derivative works welcome "so long as Warp Factory is properly cited"; contact create@appliedphysics.org |

### warpax, `repos/warpax/`

Python 3.12 or newer, JAX 0.10, Equinox; MIT licence; An T. Le (VinUniversity, TU Darmstadt). Clone
of `main` at `cb68eee`, 9 October 2026, version 1.5.1. Has tests, lint, a docs build and
`reproduce_all.sh`. Install: `pip install warpax`.

| Where | What it is and why it matters |
|---|---|
| `src/warpax/metrics/fuchs_construction.py`, `_fuchs_legacy.py`, `_tov_scan.py` | Le's reimplementation of the Fuchs construction: TOV integrated inward, kernel smoothing, a and b from the spherical Einstein equations, Schwarzschild imposed analytically outside. His own regularisation choices are documented in the module docstring. The legacy module keeps the unsmoothed intermediate |
| `src/warpax/constraints/source_consistency.py` | The diagnostic this project needs: Delta T = T_input - G/(8 pi) at a point. Its docstring calls it "the central diagnostic from Barzegar-Buchert-Vigneron (2026)" |
| `src/warpax/tov/residuals.py` | Anisotropic (Bowers-Liang) TOV equilibrium residual, derivatives by autodiff |
| `src/warpax/io/warpfactory.py` | Reads a WarpFactory `.mat` export (v7.3 through mat73, older through SciPy) into an interpolated ADM metric |
| `src/warpax/energy_conditions/slemma.py`, `certificate.py`, `interval_lmi.py`, `observer.py`, `sweep.py` | The S-lemma matrix-inequality tests, exact certificates, interval bounds, and the observer sampling he compares against |
| `scripts/run_construction_verification.py`, `src/warpax/analysis/construction_adapter.py` | Produces the paper's Table 9: Alcubierre, Rodal, Fuchs and Garattini under standardised kinematics |
| `docs/how-to/reproduce_warpshell_paper.md`, `docs/reference/metric_catalog.md` | States the hollow-shell impossibility in four sentences ("vacuum matching requires p(a) = 0, while the TOV equation makes nonnegative pressure nonincreasing outward") and the limits of his earlier S-/T-shell prescriptions |
| `examples/11_elastic_shell.py`, `results/elastic_shell/` | The Einstein-elastic shell boundary-value problem of Le's second paper, the material-support question |

## B. Papers (`sources/papers/` as PDF, `sources/papers-text/` as greppable text)

### B1. The Applied Physics line

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2021_bobrick_martire_introducing_physical_warp_drives_2102.06824` | Bobrick, Martire. CQG 38, 105009 (2021) | The framework the shell paper builds on: warp drives as shells of material; the claim that subluminal positive-energy drives are possible. Critiqued in Santiago et al. 2022 App. A and B, and in Barzegar et al. 2026 Errors 4, 10, 12, 14, 27. Read closely for note 12 §2.2: §3 the spherical positive-energy case (time dilation is the only effect, l. 135, 227), §4.2 flattening, §5.2-5.4 propulsion, sources and "mass requirements ... still enormous"; Santiago App. A on its pressure-free hollow fluid shell |
| `2023_helmerich_warpfactory_aiaa_2404.10855` | Helmerich et al. AIAA SciTech 2023 | The first WarpFactory paper |
| `2024_helmerich_warpfactory_cqg_2404.03095` | Helmerich, Fuchs, Bobrick, Sellers, Melcher, Martire. CQG 41, 095009 (2024) | The methods paper. Fourth-order differences, 1 m grid, four error sources, drop two edge cells; Figs 21-22 error analysis; §4 the "comoving frame" (Barzegar Error 12); §6 the energy-condition sampling claim (Barzegar Error 20) |
| `2024_fuchs_constant_velocity_physical_warp_drive_2405.02709` | Fuchs, Helmerich, Bobrick, Sellers, Melcher, Martire. CQG 41, 095013 (2024) | **The paper under test.** §3.1 metric creation in five steps (Fig. 3, eqs 19-21); the text admits the isotropic-pressure assumption "is not valid for the R1 boundary" and that Einstein's equations then give "the true rho and P_i"; §4 the shift beta_warp = 0.02; Fig. 4 density and pressure before and after smoothing; Figs 6-7 static shell; Figs 8-10 warp shell; Fig. 15 and Table 1 light-ray test, 7.6 ns. Parameters R1 = 10 m, R2 = 20 m, M = 4.49e27 kg |

### B2. The critiques

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2022_santiago_schuster_visser_generic_warp_drives_violate_nec_2105.03079` | Santiago, Schuster, Visser. PRD 105, 064038 (2022) | Generic null-energy violation for a broad class; Appendices A and B critique Bobrick and Martire. Barzegar et al. call it the best prior critique and note its own minor errors (their Errors 9 and 29) |
| `2023_schuster_santiago_visser_adm_mass_warp_drive_2205.15950` | Schuster, Santiago, Visser. Gen. Relativ. Gravit. (2023) | ADM mass in warp spacetimes; the "transported Schwarzschild drive" the Fuchs paper cites |
| `2025_barzegar_buchert_restrictions_of_current_warp_drives_2407.00720` | Barzegar, Buchert. Universe 11, 293 (2025) | Precursor of the 2026 critique; defines the S-Warp and T-Warp classes it refers back to |
| `2026_barzegar_buchert_vigneron_classification_demystification_2602.16495` | Barzegar, Buchert, Vigneron. arXiv, 18 Feb 2026, 33 pp. | **The critique.** Classification (S-Warp, R-Warp, Natário, Alcubierre); 37 numbered Errors; Theorems IV.31-33; **Error 18 and Appendix B**: the TOV and junction argument, eqs B.1-B.6, including the condition a(R1) = 0 (B.3) that we must assess against what the code does; Errors 12, 13, 20, 31, 33, 37 on Fuchs and Helmerich; Error 35 on Clough et al.; §IV.6 the Synge G-method; §V discussion and conclusions |
| `2025_celmaster_rubin_wec_violations_lentz_warp_drives_2511.18251` | Celmaster, Rubin. arXiv, 23 Nov 2025 (fetched 27 Oct 2026) | Direct computation of the Eulerian energy density of Lentz's soliton: negative in places; derivation errors listed; a corrected geometry still violates the weak energy condition; the original potential's total energy is infinite (l. 954); §7 on the no-go theorems. Le's reference [22]. Note 12 §2.4 |

### B3. Robust verification and shells

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2026_le_observer_robust_energy_conditions_warpax_2602.18023` | Le. arXiv v6, 24 Sep 2026 | S-lemma matrix inequalities replace observer sampling. §3.4: WarpFactory's sampling found 93.4% of the points his method flags in a Rodal case; the Eulerian frame alone misses most violations for some metrics. Table 9: the Fuchs row is Type I throughout with positive minimum (rho + p). Appendix D "Fuchs constant-velocity shell", eqs 53-55, his regularisation. Related work: "Our pointwise tests of G/8 pi do not resolve that source-consistency question." Code and data: github.com/anindex/warpax, doi 10.5281/zenodo.18715933 |
| `2026_le_relativistic_elastic_shells_2605.25417` | Le. arXiv v3 (2026) | The material-support question for a shell with two free faces, solved as an Einstein-elastic boundary-value problem. What the interpretation step leans on |

### B4. Dynamics

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2024_clough_dietrich_khan_warp_drive_collapse_gw_2406.02466` | Clough, Dietrich, Khan. Open J. Astrophys. 7 (2024) | The only time-evolution of a warp bubble. GRChombo, CCZ4; ad hoc stiff-fluid closure; burst at f ~ 1/R, 300 kHz for 1 km, strain 1e-21 at 1 Mpc, about 0.01 solar masses released; a steady bubble emits nothing and has zero ADM mass. Barzegar et al. Error 35, and "the only sound numerical GR work" |

### B5. Other 2026 papers

| File | Citation | Why it matters |
|---|---|---|
| `2026_buchert_frackowiak_novel_realizations_2605.03653` | Buchert, Frackowiak. Universe 12, 132 (2026) | Natário subclass, Synge G-method constraints, "expected generic instability of the warp field" in the geodesic example |
| `2026_particle_geodesics_warp_drive_2608.08213` | Sanches, Morris, Brandt (LSU). arXiv v2, 12 Aug 2026, accepted in CQG | Geodesics of dust, meteors and photons in Alcubierre and Natário-class bubbles at 0.5 c: debris is picked up, focused or reflected at up to 0.8 c (§3), "slippage" (§4-5), a "deflector shield" of transverse shift with its co-moving points (§6); open-source Rust integrator. No matter computed (l. 130); all its metrics "violate all the energy conditions" (l. 308). Read closely 30 Oct 2026: no path for the shell, note 15 §2.1 |

### B6. Foundations

| File | Citation | Why it matters |
|---|---|---|
| `1994_alcubierre_warp_drive_gr-qc_0009013` | Alcubierre. CQG 11, L73 (1994) | The metric. Its closed-form Eulerian energy density is the exact answer our precision probe tests against |
| `1997_pfenning_ford_unphysical_nature_of_warp_drive_gr-qc_9702026` | Pfenning, Ford. CQG 14, 1743 (1997) | Quantum inequalities applied to the Alcubierre bubble; the wall-thickness bound |
| `1999_van_den_broeck_warp_drive_reasonable_energy_gr-qc_9905084` | Van Den Broeck. CQG 16, 3973 (1999) | The pocket construction; in WarpFactory's metric set |
| `2002_natario_warp_drive_zero_expansion_gr-qc_0110086` | Natário. CQG 19, 1157 (2002) | Theorem 1.7: these models violate the weak or the strong energy condition; Barzegar et al. Theorem IV.31 cites it |
| `2021_lentz_breaking_the_warp_barrier_2006.07125` | Lentz. CQG 38, 075015 (2021) | Positive-energy soliton claim, sourced by "an electric plasma consisting of a massive fluid and electromagnetic fields" (§4, l. 138-159), the literature's one named ordinary-matter source for a warp geometry; energy "(few) x 10^-1 M_sun v_s" at R = 100 m (l. 131); not a solution of Einstein's equations per Santiago et al. App. C-D, Barzegar et al. Errors 3, 16, 17, 24, 30, 36, and Celmaster and Rubin 2025 (B2); in WarpFactory's metric set. Note 12 §2.3 |
| `2021_fell_heisenberg_positive_energy_warp_drive_2104.06488` | Fell, Heisenberg. CQG 38, 155020 (2021) | "Hidden geometric structures"; Barzegar et al. Errors 12, 19, 24, 36 |
| `2017_alcubierre_lobo_warp_drive_basics_2103.05610` | Alcubierre, Lobo. Fundam. Theor. Phys. 189 (2017) | The standard review chapter; Barzegar et al. Error 5 concerns its eq. (11.26) |
| `2011_white_warp_field_mechanics_101_ntrs_20110015936` (not on arXiv; `PDFS` in `tools/fetch_sources.py`; fetched 27 Oct 2026) | White. NASA JSC, 100 Year Starship Symposium, Orlando, 2 Sep 2011; ten pages plus 23 slides (pp. 11-33, read from rendered images) | Alcubierre review; thicker bubble walls lower the peak and total negative energy (p. 3, p. 9-10, slide 9); "canonical form" and boost gamma = cosh(phi) (pp. 4-5); negative mass in mission planning (p. 7); the White-Juday interferometer with a 1 cm capacitor ring and a target boost of 1.0000001 (p. 8, slide 21). States that the metric violates the strong, weak and dominant conditions (p. 9). No Jupiter-mass figures in this document. Note 12 §2.1 |
| `2013_white_warp_field_mechanics_102_energy_optimization_ntrs_20130011213` (not on arXiv; `PDFS` in `tools/fetch_sources.py`; fetched 27 Oct 2026) | White. "Warp Field Mechanics 102: Energy Optimization", NASA JSC Eagleworks, 2013; 32 slides, no paper; slides 6, 11, 16, 17 are images whose text does not extract | The source of the "Jupiter to Voyager" figures. Slide 16, "Exotic Mass Warp Requirements, 10 m diameter, v_apparent = 10c": total exotic (negative) mass against shell thickness fraction; the general-relativity curve (bulk velocity dU/dt = 0) runs from about 1e27 kg (Jupiter, 1.9e27) at the thinnest wall to about 1e20 kg (4 Vesta, 2.6e20) at the thickest; the lower curves, down to about 1e3 kg (Voyager), need the "hyperspace oscillation" of slides 9 and 14, a Chung-Freese extra-dimensional model ("space-time is really stiff: c^4/8 pi G ... we need to engage higher dimensional models"). Note 13 §4. Digitised in `work/white-chart/` on 18 Dec 2026: each lower curve is the top one times (1 - (dU/dt)^2/c^2)^2 to within 0.03 decade at every thickness, a rule the deck does not state; the top curve falls as the inverse square of the thickness for thin walls and lies 8.5 decades below the standard total for the title's parameters. Note 18 |
| `2006_white_davis_alcubierre_warp_drive_higher_dimensional_spacetime_staif` (not on arXiv; `PDFS` in `tools/fetch_sources.py`, the copy hosted by the co-author's institute; fetched 18 Dec 2026) | White, Davis. "The Alcubierre Warp Drive in Higher Dimensional Spacetime", STAIF 2006, AIP Conf. Proc. 813, 1382-1389; eight pages, equations read from rendered pages | The paper the 2013 deck cites for its extra-dimensional step. Draws "a parallel" between the canonical Alcubierre metric and the Chung-Freese brane metric: null rays dX/dt = (c e^(kU)/a) sqrt(1 - (dU/dt)^2/c^2) (eq. 6) and "gamma ~ e^U" (eq. 7); comments on the limit of large U only; its energy argument is the first law, rho_s = -p_s (eqs 8-9). No formula in which dU/dt enters an energy or a mass. Note 18 §4.2 |
| `2000_chung_freese_geodesics_extra_dimensions_horizon_problem_hep-ph_9910235` | Chung, Freese. PRD 62, 063513 (2000) | The brane metric White borrows. A proposal for the cosmological horizon problem: a signal leaves our brane, runs along a second brane at u = L where it covers e^(kL) times more distance, and returns; no continuous path beyond the horizon found (l. 243-245), the shortcut "must not be accessible today" (l. 472-473), "a fine tuned solution" (l. 506). Nothing on warp bubbles or on the energy needed to curve space. Note 18 §4.1 |
| White 2003 is **not held**: closed access; the publisher's abstract page is `sources/web/springer_white_2003_metric_engineering_abstract.md` | White. "A Discussion of Space-Time Metric Engineering", Gen. Relativ. Gravit. 35, 2025-2033 (2003) | The source of the "canonical form" and of the boost gamma that the 2006 and 2011 papers use. Abstract and reference list only (four references, none on extra dimensions); the paper itself has not been read. Note 18 §4.3 |

### B7. Readings at Carlos's request, 27 October 2026: energy, measurement, emergence, and one on atmospheric signatures

Seven papers from an AI-generated list, read in `work/notes/11-energy-sources-reading.md` to ask whether
anything in them points to a way of supplying the shell's stress-energy other than 4.5e27 kg of orbiting
matter. None does; the rows say what each paper is actually about. Two ids resolve to titles other than
the ones on the list (noted in the rows), and two of the list's descriptions do not match the papers.
The Fell and Loeb row is a separate request, read in `work/notes/14-atmosphere-radiation-reading.md` for
the stability question (register row C7). The last three rows are the four-paper request of 30 October
2026, read in `work/notes/15-four-papers-paths.md` for an explorable path beyond the elastic-shell
session (the fourth of those papers, Sanches et al., is in B5): none found.

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2012_kauffmann_self_gravitational_upper_bound_1212.0426` | Kauffmann. arXiv physics.gen-ph, v5 Jan 2014; no journal | A Newtonian model with energy feedback: a cap E < c^4 r/G on the energy a sphere can hold (eq. 4b) and a "dark energy" estimate of 1.7e-9 J/m^3 (eq. 8b). A cap, not a source; the shell sits at one sixth of it; not general relativity. Note 11 §2.1 |
| `2014_aboueldahab_tawfik_measurable_maximal_energy_1401.3164` | Abou El Dahab, Tawfik. Can. J. Phys., doi 10.1139/cjp-2013-0661 (per arXiv) | Largest measurable energy and smallest measurable time from the generalised uncertainty principle, both Planck-scale (§II-III); §IV.4 reviews minimum-mass bounds from the cosmological constant. Not loop quantum gravity, as the list said. No bearing on sourcing stress-energy. Note 11 §2.2 |
| `2015_ali_khalil_vagenas_minimal_length_gravitational_measurements_1510.06365` | Ali, Khalil, Vagenas. EPL (2015, per arXiv) | A GUP-modified Schwarzschild metric (eq. 29) tested against light deflection, Shapiro delay, perihelion and redshift; bounds on alpha_0 in Table 1. §IV writes the effective stress-energy of the modified metric: at the shell's mass and radius it is at most 1e-3 of the shell's density and negative. Not a source. Note 11 §2.3 |
| `2016_seveso_peri_paris_quantum_limits_mass_sensing_1603.09559` | Seveso, Peri, Paris. J. Phys. A, doi 10.1088/1751-8121/aa6cc5 (per arXiv) | How precisely a quantum particle's mass can be inferred from its motion under gravity (quantum Fisher information); position measurements of a falling packet carry no gravitational information (§3.1). Measuring mass, not making it. Note 11 §2.4 |
| `2025_dobkowski_quantum_free_fall_equivalence_principle_2502.14535` | Dobkowski, ..., Folman. arXiv v4 Dec 2025; v1-v3 titled "Observation of the quantum equivalence principle for matter-waves" | Atom interferometer with one packet held and one in free fall; the -m g^2 T^3/(3 hbar) phase measured (eq. 2, §3-4). Gravity is a "passive background" by the authors' own statement (Supplement N). Not relevant to sourcing. Note 11 §2.5 |
| `2025_carney_quantum_mechanics_entropic_forces_2502.17575` | Carney, Karydas, Scharnhorst, Singh, Taylor. Phys. Rev. X 15, 031038 (2025); the list called it "Emergent Gravity in the Thermodynamic Limit" | Quantum models in which Newton's law between two masses emerges from the free energy of thermal qubits (§II, eqs 15-17), with noise, decoherence and entanglement predictions (§III). The one paper on where gravity comes from: the mechanism acts between given masses and is non-relativistic; it does not replace mass. Quotable for the question "could the mass be emergent?". Note 11 §2.6 |
| `2026_guo_quantum_limits_ultrahigh_frequency_gw_2501.18146` | Guo, Miao, Wang, Yang, Zhou. Phys. Rev. D 113, 044020 (2026) | Quantum limit on detecting gravitational-wave backgrounds above 10 kHz (Table 1, Fig. 1); the detectable backgrounds carry about 2e-18 J/m^3, 58 orders below the shell. Detection, not production. Note 11 §2.7 |
| `2026_fell_loeb_radiative_signatures_warp_drives_atmosphere_2608.10800` | Fell, Loeb (Applied Physics; Harvard). arXiv v1, 11 Aug 2026, 16 pp. | Relativistic hydrodynamics (Athena++) of air flowing past a static Alcubierre bubble, source term dropped, no back-reaction (§II.1, l. 84); bow shock, 144 MeV per nucleon at 0.5 c, luminosities 1e13 to 1e19 W, stratospheric glow up to 7460 W/m^2 (§III); written to constrain warp-drive readings of UAP (§I, §V). "Strictly for zero ADM mass warp drives"; massive shells deferred (l. 342). "Stability" appears only for the numerics; nothing for C7. Note 14 |
| `2023_abellan_bolivar_vasilev_anisotropic_matter_alcubierre_2302.13826` | Abellán, Bolívar, Vasilev. Gen. Relativ. Gravit. 55:60 (2023); physics.gen-ph | Sets a shear-free anisotropic fluid equal to the Einstein tensor of the Alcubierre metric and reads the fluid's missing yz stress as a constraint on the shift (eqs 21, 25); concludes dust and isotropic fluids give zero density and that negative energy is "spurious" (§2.1), repeated for cylindrical and spherical "warps" (§3-5). No number. Barzegar et al. l. 1113, 1223, 1307. The anisotropy the shell needs is measured in `work/shell/`. Note 15 §2.2 |
| `2022_joseph_alcubierre_bohmian_quantum_gravity_2205.02780` | Joseph. arXiv, 28 Apr 2022; no journal; physics.gen-ph | The Alcubierre energy density mapped into a fourth-order equation for a quantum density in a Weyl-geometry scalar-tensor theory (eqs 22-28); a flat toy equation solved; the real one not. A different theory of gravity; no number. Cites White's 2011 paper as JBIS 66, 242. Note 15 §2.3 |
| `2022_alias_jalar_braneworld_hyperdrive_2203.05989` | Alias, Jalar (UKM). arXiv v2, 5 Apr 2023; no journal; physics.gen-ph; no HTML, text from the PDF | A fifth coordinate added to the Alcubierre metric and dropped (pp. 2-5); the energy density is Alcubierre's (p. 12); a "hyperdrive velocity" as brane plus bulk velocity by a kite-surfing analogy (p. 10); "the hyperdrive requires much more energy than that of a warp drive" (p. 14). The opposite sign to White's extra-dimensional claim, with no calculation behind either. Note 15 §2.4 |

### B8. Thin-shell stability (found 9 December 2026; `work/notes/16`)

| File | Citation | Why it matters, and where to look |
|---|---|---|
| `2026_idrissov_radial_stability_minkowski_schwarzschild_thin_shell_2610.17629` | Idrissov. arXiv v1, 13 Oct 2026, CC BY 4.0; submitted to Phys. Lett. B, a preprint | The thin-shell version of the Fuchs shell, "the simplest model of a subluminal warp drive", solved exactly: wall stresses from the junction conditions (eq. 7), interior clock rate s (section II), radial stability as a lower bound on the wall's sound speed (eq. 19), causal threshold 2.3703931 M (eq. 25). Our hoop-stress benchmark and stiffness bound come from it; re-derived in `work/stability/thin_shell_benchmark.py` |
| `2026_pitre_schneider_poisson_thin_shells_unstable_all_angular_scales_2604.05980` | Pitre, Schneider, Poisson. arXiv v1 (2026); cited by Idrissov as Phys. Rev. D 113, 124055 | Quasinormal modes of exactly that configuration with a perfect-fluid wall: a growing mode for every sampled multipole (2, 3, 4), compactness and adiabatic index; Newtonian shell unstable too (sections I.4, I.6, VII, X); the introduction notes a disagreement with Pani et al., who found no unstable mode with a de Sitter interior. The source for register row C7's non-radial statement. Read for those passages, not in full |
| `2023_yang_bonga_pan_instability_self_gravitating_membranes_2207.13754` | Yang, Bonga, Pan. Phys. Rev. Lett. 130, 011402 (2023); arXiv v2 | Warping instability of any membrane whose in-plane pressure and surface density share a sign; the discussion names the remedies (rigidity, thickness; not dissipation) and says the dynamics of a thick shell with anisotropic stress is "currently unknown", which is our shell's case |

### B9. Time delay, dragging and circulation (found 17 and 18 December 2026; `work/notes/19`)

**Not held.** Read on their arXiv abstract pages only; cited in note 19 for their statements, not for their proofs. All six are open access.

| arXiv | Citation | Why it matters |
|---|---|---|
| gr-qc/9805003 | Olum. "Superluminal travel requires negative energies", Phys. Rev. Lett. 81, 3567 (1998) | A definition of superluminal travel under which it needs a violation of the weak energy condition |
| gr-qc/9810026 | Visser, Bassett, Liberati. "Superluminal censorship", Nucl. Phys. B Proc. Suppl. 88, 267 (2000) | With the null energy condition, weak gravitational fields delay light relative to flat space; the shell's light times are a case of it |
| gr-qc/0007021 | Gao, Wald. "Theorems on gravitational time delay and related issues", Class. Quantum Grav. 17, 4999 (2000) | Under the null energy and null generic conditions, the fastest null geodesic between two sufficiently distant points cannot enter a given compact region |
| gr-qc/9812033 | Lynden-Bell, Bičák, Katz. "On Accelerated Inertial Frames in Gravity and Electromagnetism", Annals Phys. 271, 1 (1999) | Inertial frames inside an accelerated massive shell are dragged along to some degree (abstract only; no size taken from it): the one use we see for a shift, in an acceleration phase |
| 1011.5475 | Birkl, Stergioulas, Müller. "Stationary, Axisymmetric Neutron Stars with Meridional Circulation in General Relativity", Phys. Rev. D 84, 023003 (2011) | Stationary bodies whose matter circulates in the meridional plane exist as solutions; filled stars, not hollow shells |
| gr-qc/0603009 | Gourgoulhon. "An introduction to relativistic hydrodynamics", EAS Publications Series 21, 43 (2006) | Lecture notes; the abstract names the relativistic generalisations of Bernoulli's theorem, which note 19, section 8, uses for a fluid wall (the derivation there is written out and does not rest on this text) |

## C. Web pages (`sources/web/`, tag-stripped text with URL and date)

| File | What |
|---|---|
| `warpfactory_docs_overview.md`, `warpfactory_docs_installing.md`, `warpfactory_docs_a1_energy_conditions.md` | The GitBook: Cartesian-only limitation; Parallel Computing Toolbox listed as required. **It is required**: `takeFiniteDifference1.m` line 4 calls `isgpuarray()` unconditionally, a toolbox function, so the CPU path fails without it (first CI run, 18 Oct 2026). An earlier note here said the toolbox was only touched on the GPU path; that was wrong |
| `mathworks_file_exchange_warpfactory.md` | R2022a or later; toolbox "recommended"; v1.0.1, 17 Apr 2024. Written by hand: the page refuses scripted fetches |
| `github_warpfactory_readme.md`, `github_warpfactory_issue1_python_version.md` | README; the April 2024 request for a Python version, open, unanswered |
| `github_warpax_readme.md`, `pypi_warpax.md` (empty, page is script-rendered), `zenodo_warpax_record.md` | warpax's own description, install, citation |
| `github_matlab_actions_setup_matlab_licensing.md` | MathWorks licenses MATLAB free on GitHub-hosted runners for public repositories, Parallel Computing Toolbox included; not for private repositories without a batch token; no external language interfaces |
| `appliedphysics_warp_grants.md` | Half a million dollars in Phase I grants; PhD or publications expected; proposals must stay within classical relativity with positive energy |
| `oja_clough_collapse_published.md` | The journal page of the collapse paper |
| `springer_white_2003_metric_engineering_abstract.md` | The publisher's page of White 2003 (closed access): abstract, reference list, affiliation, price; fetched 18 Dec 2026 |

## D. Our own work (`work/`)

| Where | What |
|---|---|
| `work/precision-probe/` | WarpFactory's solver arithmetic ported to NumPy and run against exact answers. `RESULTS.md` has the tables; `precision_probe.py` regenerates them and the figure |
| `work/hollow-shell/`, `work/shell/` | Steps 2 and 4: the TOV routes for the hollow shell; the 1D identity, 3D confirmation, smoothing sweep, compactness scan and the Einstein-cluster swarm, each with its `RESULTS.md` |
| `work/matrix/` | Parts 1 and 2: the shift-against-compactness matrix from CI (`matlab/shift_matrix.m`), its analysis, the Null/Weak replica, and warpax's exact energy conditions on the same slices (`exact_conditions.py`, `exact_maps.py`). `RESULTS.md` sections 1-6 are Part 1, section 7 is Part 2; `README.md` has the commands |
| `work/elastic/` | 14 December, first pass: Le's elastic-shell example 11 reproduced from a scratch copy, and its stress ratios next to ours (0.18 against 0.76 x compactness). Write-up in `work/notes/17-elastic-shell-first-pass.md` |
| `work/stability/` | 9 December: the thin-shell limit as a benchmark for the hoop stress (0.078 predicted, 0.077 measured) and as a radial-stability bound on the wall's stiffness; independent re-derivation of Idrissov's formula. Write-up in `work/notes/16-thin-shell-stability.md` |
| `work/wf-reproduction/` | Part 3: the paper's Figures 4 to 10 next to ours from the slices (`pairs/`), the paper's curves digitised from the PDF (`digitise_paper.py`, `comparison.csv`), and the smoothing behind the figures fitted with the replica (`fit_smoothing.py`); `RESULTS.md` has the verdicts |
| `work/oblate-shell/` | Does a flattened shell carry more shift? The shell rebuilt in NumPy with an ellipsoidal cavity and inner wall (`oblate_shell.py`, validated against the CI export at ratio 1), the shift ceiling against the axis ratio; `RESULTS.md` has the tables and the figure `ceiling_vs_ratio.png` |
| `work/notes/` | Session notes, dated; 03 holds the letters as sent, 10 the two WarpFactory issue drafts, 11 and 12 the readings on energy sources (seven papers from an AI list; White, Bobrick-Martire, Lentz), 13 the flattened-shell test and White 2013, 18 White's 2013 chart digitised and the three papers behind it, 19 the shift and its matter (register rows C6, C12, C13 and three corrections to our own statements), 20 switching the shift on (register row C14), 21 pushing the shell while the shift grows (register row C15), 22 the field around a shell pushed by its own light, a first pass (register row C16) |
| `work/shift-matter/` | 17 and 18 December: what the shift needs from the matter (exact flux law against WarpFactory, the circulation, the tension along the flow, the complete swarm test, an orbit experiment), how much a better design could carry (linear programmes, checked in 3D with warpax), and what a passenger gains (Killing vector, observers in the cavity, light times by formula and by geodesics, the reference rows of the paper's Table 1 under two readings, a weak-field bound on the gain against the delay). Note 19, section 12, lists what an independent check changed before publication. `RESULTS.md` has the tables, `README.md` the commands, `logs/` the printed output of every script; six figures. Added later on 18 December, with checks of its own: a perfect fluid, at rest or in steady flow that is symmetric about the axis and has no swirl, does not enclose an empty cabin on the axis, with one case left open in general relativity (`fluid_bernoulli.py`: Bernoulli's theorem on the axis of the paper's shell; the derivation for a body made of fluid is in note 19, section 8) |
| `work/spin-up/` | 22 December: the paper's shell kept in place while its shift grows from zero to 0.02, in two prescribed histories (the clock rates kept, which satisfies the paper's assumption for the acceleration phase; the clock rates tilted, found by the independent check). `spin_up.py` does the cabin by sympy and by warpax geodesics, the stress by a closed form against warpax's exact differentiation, and the fastest pace by two routes; `logs/spin_up.txt` is its output, `spin_up.png` the figure of the wiki's Findings section 17, `README.md` has the command. Note 20 has the result and, in its section 11, what two independent checks changed |
| `work/pushed-shell/` | 22 December: the paper's shell pushed while its shift grows, in one prescribed history (at every moment of far-away time the Lorentz-boosted solution with the velocity and the shift of that moment). `pushed_shell.py` does the cabin by sympy and by warpax geodesics (a loose body floats exactly when v = N0² u), the tilt of the clock rates that does the same without shift, the bill of the push, the stress of first order by the closed form of note 20 against warpax's exact differentiation, and the paper's remark on moving the centre through the time slices; `logs/pushed_shell.txt` is its output, `pushed_shell.png` the figure of the wiki's Findings section 18, `README.md` has the command. Note 21 has the result and, in its section 11, what two independent checks changed |
| `work/photon-rocket/` | 22 December, a first pass: the field outside a body with the shell's mass that is pushed by its own light (Kinnersley's photon rocket), verified by sympy and by warpax; the least rate of mass loss for which the light's energy density is nowhere negative (three times that of a perfect beam) and the numbers at one gravity. `photon_rocket.py`, its log, a figure for the wiki (`photon_rocket.png`), README. Note 22 |
| `work/white-chart/` | The chart on slide 16 of White's 2013 deck digitised from the page image (`digitise.py`): axes calibrated on the chart's grid lines, the six curves found by colour, their spacing measured two ways against five candidate rules, the top curve set against Pfenning and Ford's total; `RESULTS.md` is generated, `README.md` has the method; `plot_chart.py` draws `chart_measured.png` from the measured points, the figure of the wiki's Findings section 16 |
| `REPORT.md` (root) | The draft report for the comment window, 27 October 2026; its appendix will hold the replies |

## E. Still to add

- Rodal's papers on curvature invariants and the irrotational profile (Le's reference [6] and [27, 28]).
- Abellán et al., Bolívar et al., Garattini and Zatrimaylov: cited on both sides, not yet fetched.
- Kuwahara and Cannon 2023 on searching detector data for exotic bursts, cited by Clough et al.
- Any reply by Applied Physics to the February 2026 critique. None found as of 18 October 2026.
- The six papers of B9, read as abstracts only: fetching them into `sources/` waits for Carlos's word.
- The problem to section 95 of Landau and Lifshitz, *The Classical Theory of Fields*, cited in note 19 from memory for the form of the flux law; to be checked against the book.
