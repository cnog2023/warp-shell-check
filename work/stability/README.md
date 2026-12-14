# work/stability: the thin-shell limit as a benchmark and a stability bound

| File | What |
|---|---|
| `thin_shell_benchmark.py` | (1) Re-derives the radial-stability stiffness bound and the causal threshold of Idrissov (arXiv:2610.17629) from the effective potential, without using the paper's closed form. (2) Maps our thick shell (the validated replica, `../shell/replicate_profiles.py`) onto an equivalent thin shell through its cavity clock rate, and compares the junction-condition surface pressure with our integrated tangential pressure. (3) Evaluates the stiffness bound for our shell and across the compactness scan |
| `thin_shell_benchmark.png` | The two results as a figure |
| `thin_shell_scan.py` | The hoop-stress benchmark at every compactness of our scan: 0.990 to 1.008 of the junction value (note 17, section 4). Run: `.venv\Scripts\python work\stability\thin_shell_scan.py` |

```
.venv\Scripts\python work\stability\thin_shell_benchmark.py --png work\stability\thin_shell_benchmark.png
```

The write-up is `../notes/16-thin-shell-stability.md`; the sources are in `INDEX.md` section B (Idrissov
2026; Pitre, Schneider and Poisson 2026; Yang, Bonga and Pan 2023).
