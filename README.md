# A finite-energy consistency test for the Lorentzian graviton propagator

*An inverse spectral sum rule applied to a graviton flow at zero cutoff*

Author: Anonymous. Version 0.1.0-candidate, 3 December 2026. DOI [10.5281/zenodo.24767903](https://doi.org/10.5281/zenodo.24767903) (all versions: [10.5281/zenodo.24767902](https://doi.org/10.5281/zenodo.24767902)). Text and original figure: CC0 1.0. Code: MIT.

**Status: unrefereed research candidate.** The evidence is analytic argument, one exact integral certificate and numerical diagnostics. The review behind it was internal and AI-assisted; it is not external peer review (see [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md)).

A positive spectrum is often used to reconstruct a propagator, the function that describes how a field responds across spacetime. A proposed calculation must also reproduce the reciprocal of the inverse propagator that its flow equations determine. A singularity away from the timelike cut can make these two answers differ.

This paper applies a classical inverse spectral sum rule to the printed on-shell transverse-traceless flow of Assant, Litim and Reichert, arXiv:2606.19321v1. On the energy band from one to three unreduced Planck masses, an exact arithmetic enclosure puts the dimensionless inverse absorption above 1.558. The specified massless pole permits at most one. A separate construction proves the smallest weighted change needed on a finite band for prescribed finite total spectral weight.

The claim concerns the printed approximation and its explicit normalization and subtraction assumptions. It does not decide the existence or unitarity of a gravitational ultraviolet fixed point, reconstruct the source authors’ software, or supply a new gravitational flow. The PRW appendix compares two printed regulator-line normalisations in arXiv:2507.22169v1. Only the doubled graviton contribution matches the stated infrared continuum magnitude; its kernel is strictly positive. This comparison does not describe the converged iteration. The signed-tail application requires a common renormalization scale.

## Files and evidence

| Path | Content | Licence |
|---|---|---|
| `manuscript/manuscript.pdf` | The paper (10 pages) | CC0 1.0 |
| `manuscript/*.tex` | Editable XeLaTeX source | CC0 1.0 |
| `manuscript/finite-energy.pdf`, `manuscript/make_figure.py` | Original figure and its generator | CC0 1.0 / MIT |
| `checks/certify_band.py`, `CERTIFICATE.md` | Exact integral enclosure and its analytic justification | MIT / CC0 1.0 |
| `checks/run_checks.py` and the other `checks/*.py` | Seven checks in ordinary and optimized Python, plus the expected-failure controls | MIT |
| `results/` | Retained replay outputs and `summary.json` | CC0 1.0 |
| `ENVIRONMENT.md`, `requirements.txt` | Versions, numerical tolerances and convergence limits | CC0 1.0 |
| `AI_INDEX.md` | Machine-oriented map of claims, evidence and limits | CC0 1.0 |
| `REVIEW_SUMMARY.md` | Objections raised in the internal AI-assisted review and how each was resolved | CC0 1.0 |
| `RESEARCH_GATES.json` | Contribution map, sources read and limitation triage | CC0 1.0 |
| `REPLAY_RECEIPT.md` | Release replay record | CC0 1.0 |
| `refs.bib`, `CITATION.cff`, `.zenodo.json` | Bibliography and citation metadata | CC0 1.0 |
| `.github/workflows/replay.yml` | Release CI | MIT |
| `MANIFEST.sha256` | SHA-256 of every other file | CC0 1.0 |

The manuscript contains the analytic arguments. The integer certificate establishes one stated integral inequality conditional on its derivation and the integer runtime. The remaining quadratures and roots are numerical diagnostics. Internal AI-assisted drafting/review and successful replays are not external validation or formal proof verification. The reciprocal-representation results are cited from Berg’s author manuscript. Every PRW equation reference is to preprint arXiv:2507.22169v1; the paper’s Limitations paragraph records that the published journal version was not compared.

## Assurance

Codex (model gpt-6-astra) led the internal review panel, the revision and the replay. Claude (Opus 5.5) carried out a cross-model proof audit of the frozen revision, recorded as AI-assisted adversarial review; every audit action was then verified and incorporated, and the checks were rerun. None of this is human peer review or independent reproduction. Details: [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md) and [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md).

## Reproduce

Use Python 3.13 with the versions in `requirements.txt` in an existing suitable environment. The exact certificate needs only the standard library. From this directory:

```sh
python3 -B checks/certify_band.py
python3 -B checks/run_checks.py --out ../replay/new-run
```

The output directory must be new. The runner caps numerical-library threads at one, runs isolated subprocesses and preserves each output. A deliberate control can be run directly with `python3 -O -B checks/certify_band.py --negative-control`; exit 1 with the capacity-failure message is expected.

Build from `manuscript/` with XeLaTeX twice. TeX Live’s TeX Gyre Termes and Heros fonts are required. To regenerate the figure, run `python3 -B make_figure.py --output NEW_PATH.pdf`; it refuses to overwrite an existing file. Set `MPLCONFIGDIR` to a writable scratch directory if needed. No network call is part of the checks or figure generation.

**Comparison policy (CI and replay).** The release CI runs on Linux with Python 3.13 and the pinned packages. It checks `MANIFEST.sha256`, runs `checks/run_checks.py`, which must report all 16 expected outcomes (seven checks in ordinary and `-O` mode, each passing its own exact predicate or declared tolerance from `ENVIRONMENT.md`, and the certificate’s deliberate failure in both modes), and requires the exact certificate output to equal `results/ordinary-certify_band.txt` byte for byte. Floating-point diagnostic logs are compared through the checks’ predicates and tolerances, not by byte equality, because their last digits and timings are platform dependent.

`MANIFEST.sha256` binds the exact bytes of this release.

## Cite

Anonymous (2026). *A finite-energy consistency test for the Lorentzian graviton propagator* (Version 0.1.0-candidate). Zenodo. https://doi.org/10.5281/zenodo.24767903
