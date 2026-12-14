# Resume here

**Status check, 9 December 2026** (checks only, at Carlos's request; no work session):

- The critique (arXiv:2602.16495) is still at version 1 of 18 February 2026. The revised version its
  authors announced on 27 October has not been posted (arXiv API and listing page; web search).
- No reply from An T. Le to the letter of 27 October, and no bounce. Carlos answered the critique's
  authors himself on 27 October (thanks, and the wiki link), so the "E-mail 4" draft in note 03 is
  superseded; permission to quote their reply has not been asked.
- Still unsent: the letter to Applied Physics (note 03) with `REPORT.md`, which Carlos has not yet
  read end to end. The two WarpFactory issues (note 10) wait on that letter.
- **14 December, elastic-shell step started and stopped on the clock** (Carlos: work until 13:00,
  then no further credits on this task). Done: note 17, `work/elastic/`. Le's example 11 reproduced
  exactly; his benchmark needs a peak stress of 0.18 x compactness against our 0.76; his paper
  proves radial stability at weak gravity only and calls shape-changing stability unresolved.
  Last minutes: Le's benchmark material has elastic equilibria up to compactness 0.47
  (`work/elastic/elastic_compactness_scan.py`, note 17 section 7), with a peak stress near 1/3 of
  about 0.09 of the energy density against our 0.194; our shooting is validated at the benchmark
  only, so treat this as a first result to be checked.
  The thin-shell benchmark of note 16 holds within 1 % at every compactness of our scan
  (`work/stability/thin_shell_scan.py`), while Le's shell sits at 0.84 of it: unexplained.
  **Next, on Carlos's word only:** the five items of note 17 section 6, first the elastic solver at
  higher compactness; then report 4.3 and a wiki section with a figure.
- Found in passing and read the same day (note 16, `work/stability/`): arXiv:2610.17629 (Idrissov,
  13 October 2026), the thin-shell version of the Fuchs shell, with Pitre, Schneider and Poisson 2026
  and Yang, Bonga and Pan 2023. Its junction formula reproduces our integrated hoop stress (0.078
  predicted, 0.077 measured); radial stability needs a wall with sound speed above 0.37 c at the
  paper's mass (0.24 x compactness in general; formula re-derived to 1e-15); a fluid thin shell was
  found unstable at every multipole sampled; the thick anisotropic case is open. `REPORT.md` sections 4.2, 4.3, 5,
  6 and 9, register row C7, `INDEX.md` B8 and the wiki (Findings 13) were updated. The draft report's
  "nuclear density" for the paper's shell was wrong: it is 660,000 times nuclear.
- **History rewritten once, on 9 December 2026** (git-filter-repo, `--replace-text`, to take
  Carlos's contact details out of three files in every revision). 13 of 36 commits changed their
  hash; the other 23, and every file at the head, are unchanged. Carlos published it himself with a
  forced push and this checkout was moved onto the new history the same day; the wiki was not
  affected. Local only: the old-to-new commit map in this checkout's `.git` folder, and one
  follow-up for Carlos drafted in the locally ignored folder `private/`. Rule: none of Carlos's own
  addresses in any file of this repository; write "his personal address" or "his work address".
- Notes 11 to 15 (the readings and the flattened shell) were added on 27 and 30 October by a side
  session. Proposed and not started: Le's elastic-shell solver at our parameters; the comoving-frame
  test (C6); an analytic derivation of the shift ceiling; a review of the report by a second model
  family.
- No outside activity on the repository (no issues, forks or stars).

**Last work session: 27 October 2026** (readings added 30 October). Parts 2 and 3 of `PLAN.md`
section 7a are closed and Part 4 is begun. State:

- `REPORT.md` at the root is the draft report for the two-week comment window (PLAN section 2 and
  Step 7). It is a draft: Carlos has not yet read it end to end.
- Letters to An T. Le and to Barzegar, Buchert and Vigneron were **sent on 27 October** (note 03 has
  the texts as sent and the Gmail ids), from his work address through the Gmail connector.
  Carlos had wanted them from his personal address and said so minutes after; they cannot be
  recalled. **Rule from now on: nothing outward goes without Carlos naming the sending address, and
  only he sends from gmail.com** (the connector cannot). Replies land in the heimhero.de mailbox; an
  optional two-line note from his personal address is drafted in note 03.
- The letter to Applied Physics (Fuchs, Helmerich) is drafted in note 03 for Carlos to send from
  his personal address with `REPORT.md` attached and linked.
- The two WarpFactory issues are drafted in note 10, to be posted by Carlos once the authors have
  answered question 3 of that letter (or declined to).
- Everything else of Parts 1 to 3 is in the three RESULTS files, the register, the wiki and
  `work/wf-reproduction/comparison.xlsx` (the numbers behind the figure pairs).

**Next, on Carlos's word:** his read of `REPORT.md`; the Applied Physics letter sent by him; then
the waiting. When replies arrive (heimhero.de mailbox, or wherever he moves the threads): record each
in the report's appendix, verbatim only with permission; change the text where a reply is right; say
where we disagree and why. After the window: Zenodo DOI (his account), the issues posted, a short
note where the field reads.

## Inputs already on this machine, not in the repository

- `work/matrix/run-fine/slice_f<a>_b<b>.mat` and `run-coarse/`: the Part 1 CI export, gitignored,
  the only copies (artifacts expire). a = 1..4 over compactness {1/3, 1/10, 1/30, 1/100}; fine
  b = 1..11 over shift/compactness {0, 0.02, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10, 0.12, 0.15},
  coarse b = 1..6 over shift {0, 0.01, 0.02, 0.04, 0.08, 0.16}. The paper's point is `f1_b5`. Saved
  with `-v7` (SciPy reads them); the y-axis line is column 150 (1-based), x = -0.1 m; `beta` and
  `g33` are uint8 where integral. `profiles_f<a>.csv` next to them are the 1D construction.
- `sources/papers/*.pdf`: local only; Part 3 reads the Fuchs PDF's vector paths with PyMuPDF.
- `.venv`: numpy 2.5.4, scipy 1.18.1, jax 0.10.2, warpax 1.5.1, pymupdf 2.0, openpyxl (JAX: pin
  float64 first; `JAX_PLATFORMS=cpu`).
- `wiki/`: clone of the GitHub wiki, own git repository on `master`; push main first, the figures
  are linked from raw.githubusercontent.
- The Gmail connector sends as his work address. Replies to that address are forwarded into the
  connector's mailbox with the domain's no-reply address shown as sender, so search for them by
  subject or keyword, never by the sender's domain; the thread list also drops the dots from
  addresses (display only). No e-mail address of Carlos's belongs in any file of this repository.

## Traps a fresh session would otherwise rediscover

- WarpFactory's `null` and `weak` maps lower indices with the coordinate metric; `strong` and `dominant`
  use Minkowski (C9). Compare against the latter, or the consistent replicas in `exact_conditions.py`.
- WarpFactory's null vectors are k = (1, n)/sqrt 2, so its Null map is half the contraction at the
  normalisation the dense check and warpax's `null_deficit` use (mistaken for a factor two on 26 Oct).
- warpax's `certify_point_lmi` DEC margin is tetrad-dependent in magnitude; compare it by sign.
- The published live script is not the configuration behind the paper's figures (C10): spans 6100
  and 3540 (ratio 1.72) against 7160 and 4000 (1.79); lines sampled every 2 mm through r = 0. Parts 1
  and 2 are at the script's setting; the hoop stress is 0.194 rho0 c^2 there and 0.211 at the figures'.
- Digitising a MATLAB PDF figure: calibrate on the tick marks (short segments in the axes colour),
  not the label boxes, which sit 0.2 pt below them.
- Patching Python through a bash heredoc eats backslashes; use the editor tool or `Write`.
- The two outermost cells on every grid line are stencil artefacts; drop them.
- Same object, same points: the slices are the authors' construction at the script's settings;
  warpax's native `FuchsMetric` is a separate comparison, not a substitute.
- Carlos does not give verdicts that need physics judgement; give him the numbers (a workbook) and
  my judgement with the scale, and ask him only for decisions that are his.
