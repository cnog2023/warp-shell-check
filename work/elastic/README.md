# work/elastic: Le's elastic-shell benchmark, reproduced and compared

| File | What |
|---|---|
| `le_benchmark_ratios.py` | Reads the static profile written by warpax's example 11 and prints the stress ratios we compare with our own: peak and integrated tangential pressure over energy density, in units of the compactness, and the thin-shell junction value of note 16 |
| `_le_copy/` | Scratch copy of `repos/warpax/examples/11_elastic_shell.py` with its input data, and what it regenerates. Ignored by git: Le's code and data stay in his repository |

Reproduce (from the repository root; the example needs scipy and sympy, both in `.venv`):

```
mkdir work\elastic\_le_copy\examples, work\elastic\_le_copy\results
copy repos\warpax\examples\11_elastic_shell.py work\elastic\_le_copy\examples\
xcopy /e /i repos\warpax\results\elastic_shell work\elastic\_le_copy\results\elastic_shell
.venv\Scripts\python work\elastic\_le_copy\examples\11_elastic_shell.py
.venv\Scripts\python work\elastic\le_benchmark_ratios.py work\elastic\_le_copy\results\elastic_shell\elastic_static.csv
```

The example writes next to itself (`..\results\elastic_shell`), which is why it is run from a copy:
`repos/` is never edited. Without an argument the ratio script reads the profile packaged with the
warpax clone. Write-up: `../notes/17-elastic-shell-first-pass.md`.
