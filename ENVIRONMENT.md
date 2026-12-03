# Reproduction environment and numerical limits

Author: Anonymous. Internal replay: 2 December 2026, macOS arm64.

- Python 3.13.5; NumPy 2.4.4; SciPy 1.17.1; SymPy 1.14.0; mpmath 1.3.0.
- Figure: Matplotlib 3.10.8.
- PDF: XeLaTeX, TeX Live 2026; TeX Gyre Termes and Heros.
- Numerical-library threads: one. Each check is short; the runner sets a 60-second subprocess timeout. No large simulation or new environment is required.
- The exact certificate was also internally replayed with Python 3.14.7, including optimized mode and the failing control.

The exact certificate’s two rational endpoints and outward decimal bounds must agree exactly across supported Python platforms. Elapsed times and floating-point diagnostic output are not byte-stable. Use the checks’ explicit predicates, rather than diffing all logs.

| Check | Main acceptance tolerance or exact predicate |
|---|---|
| `certify_band.py` | Integer/Fraction inequalities only. Both negative controls must fail with the specified capacity message. |
| `check_alr.py` | Branch jump relative `1e-8` / absolute `1e-9`; alternate cut `2e-10`, cumulative integral `3e-10`, spacelike flow `5e-10` relative; infrared coefficient `3e-14` relative. |
| `check_model.py` | Absolute error below `1e-43 * max(1,abs(target))`, high-precision diagnostic. |
| `check_kernel.py` | Exact polynomial identities, infrared continuum magnitudes `17/20` and `61/30`, and the doubled-kernel lower bound `5/3`; doubled-reading closed form versus quadrature residual below `1e-55`. |
| `check_consequences.py` | Band inequalities; finite Weyl part within `1e-8`; reconstructed coefficient rounds to `0.0037`; scalar crossing between 270 and 280. |
| `reviewer_check.py` | Cost absolute `1e-10`; pole energy `2e-9`; finite coefficient `3e-10`. |
| `check_cut_mass.py` | Order/refinement and residue-decomposition comparisons absolute `1e-12`. |

For the timelike cut at `Z=1`, increasing the inner Gaussian order and outer logarithmic switching point gives:

| Inner order | Switch | Continuum mass | Continuum Stieltjes value at x=1 | Analytic outer-tail replacement/omission bound |
|---|---|---|---|---|
| 24 | 45 | 0.5837274139748714 | 0.1740420039439368 | 1.97e-17 |
| 44 | 50 | 0.5837274139748561 | 0.1740420039439272 | 1.59e-19 |
| 64 | 55 | 0.5837274139748581 | 0.1740420039439257 | 1.56e-21 |

The outer quadrature’s reported error estimates were about `6.7e-15` for mass and `2.1e-15` for the Stieltjes value. The analytic tail bound does **not** bound the inner numerical quadrature. This table supports convergence at the displayed practical precision; it is not a rigorous enclosure of the complete computation.

## Release CI (0.1.0-candidate)

The GitHub workflow `.github/workflows/replay.yml` runs on Linux with Python 3.13 and the pinned `requirements.txt`. It requires all 16 expected outcomes from `checks/run_checks.py` (each check’s own exact predicate or the tolerance in the table above, in ordinary and `-O` mode, and the deliberate certificate failure in both modes) and byte equality of the exact certificate output with `results/ordinary-certify_band.txt`. Floating-point diagnostic logs are not required to be byte-identical across platforms; the release replay on macOS (`REPLAY_RECEIPT.md`) reproduced all seven retained outputs byte for byte.
