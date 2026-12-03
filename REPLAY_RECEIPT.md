# Replay receipt

A finite-energy consistency test for the Lorentzian graviton propagator - version 0.1.0-candidate, DOI 10.5281/zenodo.24767903. Author: Anonymous.

## Release replay (publisher, 3 December 2026)

- Input: the approved candidate snapshot (31 files), every SHA-256 verified before copying.
- Fresh copy; interpreter printed inside the run: Python 3.13.5, macOS-27.2.1-arm64; numpy 2.4.4, scipy 1.17.1, sympy 1.14.0, mpmath 1.3.0, matplotlib 3.10.8. Numerical-library threads 1; no bytecode written.
- Command (from the package root): `python -B checks/run_checks.py --out <new directory>`. Exit 0 in about 14 s; all 16 expected outcomes: seven checks passed in ordinary and in `-O` mode, and the certificate's deliberately false capacity (`--negative-control`) exited 1 with "band exceeds specified pole capacity" in both modes.
- All seven ordinary outputs were byte-identical to `results/ordinary-*.txt`, including the exact certificate (`results/ordinary-certify_band.txt`: rational endpoints 11771577479402533179886054776545/7553910119719390437434456014848 and 2943473043680697120717101943325/1888477529929847609358614003712).
- Figure: `python -B manuscript/make_figure.py --output <new file>` regenerated `manuscript/finite-energy.pdf` byte for byte.
- After the replay only release records changed: the DOI line on the manuscript title page (`manuscript/manuscript.tex`), the rebuilt PDF, README.md, AI_INDEX.md, ENVIRONMENT.md (release CI section), one sentence of LICENSE-TEXT.md and the new metadata files. No check, result, figure or scientific statement changed.
- Manuscript: XeLaTeX (TeX Live 2026) twice with `-halt-on-error`; 10 pages, Author Anonymous; no warnings. Extracted PDF text differs from the approved PDF only by the line "DOI 10.5281/zenodo.24767903". Every page was inspected.

## Comparison policy

Exact outputs (the rational certificate) compare byte for byte. Floating-point diagnostics are accepted through each check's own predicate and the tolerances listed in `ENVIRONMENT.md`; their logs are not required to be byte-identical across platforms (last digits and timings vary). The GitHub workflow `.github/workflows/replay.yml` applies this policy on Linux with Python 3.13 and the pinned `requirements.txt`, and also checks `MANIFEST.sha256` and that the comparator rejects a changed certificate.

## Earlier internal replays

The reviser's replays (2-3 December 2026, Python 3.13.5 and, for the certificate, 3.14.7) recorded the same 16 expected outcomes; those logs are retained privately.
