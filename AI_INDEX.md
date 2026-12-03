# AI index: A finite-energy consistency test for the Lorentzian graviton propagator (v0.1.0-candidate)

Author: Anonymous. DOI 10.5281/zenodo.24767903 (concept 10.5281/zenodo.24767902). Status: unrefereed candidate; internal AI-assisted review (Codex gpt-6-astra review panel, revision and replay; Claude cross-model proof audit, recorded as AI-assisted adversarial review), one exact rational certificate, numerical diagnostics with declared tolerances and a clean replay. No external validation is asserted.

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) and the paper [manuscript/manuscript.pdf](manuscript/manuscript.pdf) (source [manuscript/manuscript.tex](manuscript/manuscript.tex), with [manuscript/alr.tex](manuscript/alr.tex), [manuscript/signed.tex](manuscript/signed.tex) and [manuscript/kernel.tex](manuscript/kernel.tex)). Section 1 states the question and prior work; Section 2 proves Proposition 1 (the classical representation-based inverse budget) and Proposition 2 (the sharp finite-mass repair construction); Section 3 evaluates the printed ALR scheme (iii); Section 4 isolates the omitted spacelike pole and the convention-dependent Weyl coefficient; Section 5 states what an improved calculation must do; Appendices A-B qualify the PRW comparisons, Appendix C the signed-tail case and Appendix D a closed-form model.

## Notation

`s = omega^2` timelike squared mass; `x > 0` Euclidean squared momentum; `M_Pl = G_N^(-1/2)` (unreduced). `G(z) = integral mu(dt)/(z+t)` a positive Stieltjes propagator with massless residue `R = mu({0})` and total weight `M = mu([0,infinity))`; `F = 1/G`; absorption `b(s) = -Im F(-s-i0)` on the lower timelike lip. ALR scheme (iii): `g* = 380 pi/1017`, `Z = 1.6`, kernel `P(w) = 5+56w-64w^2`. PRW refers only to arXiv:2507.22169v1.

## Claims and where they are proved

| ID | Claim | Location | Status / evidence |
|---|---|---|---|
| BUDGET | For a positive Stieltjes propagator, the inverse absorptive integral `(1/pi) integral b(s)/s^2 ds` is at most `1/R - 1/M` | Proposition 1, Eq. (3) | written proof (Berg, Thm. 4.10, Rem. 4.11, proof of Thm. 5.4) |
| REPAIR | Least weighted change on a compact band for fixed finite `0 < R <= M` is `max(C0 - (1/R - 1/M), 0)`, attained | Proposition 2, Eq. (4) | written proof; transform class only, not a gravity flow |
| KERNEL | ALR scheme (iii) zero-cutoff absorptive kernel and infrared normalisation `61 G_N/(30 Z)` | Section 3, Eq. (5) | algebra from the source; [checks/check_alr.py](checks/check_alr.py), [results/ordinary-check_alr.txt](results/ordinary-check_alr.txt) |
| CROSSING | Cumulative cost reaches the unit-weight bound at `1.1264 M_Pl` and the pole-only bound at `1.9837 M_Pl` | Section 3 | numerical roots (diagnostic) |
| CERT | Exact rational enclosure `1.558342274 < I < 1.558648699` of the dimensionless cost on `[1,3] M_Pl`, against a pole capacity of 1; reductions exceed 35.8% (pole only) and 75.9% (unit weight) | Section 3, Eq. (7) | [CERTIFICATE.md](CERTIFICATE.md), [checks/certify_band.py](checks/certify_band.py), [results/ordinary-certify_band.txt](results/ordinary-certify_band.txt); integer arithmetic, conditional on the derivation |
| COUPLING | Any nonnegative running coupling with positive `integral g(q) dq/q` on a finite interval forces a logarithmically divergent inverse budget | Section 3, after Eq. (7) | written inequality; fixed on-shell kernels, zero initial absorption |
| POLE | With ALR's two mass-shell subtractions the integrated inverse has one spacelike zero at `sqrt(x) = 1.2496 M_Pl`; the timelike reconstruction omits the corresponding pole | Section 4, Eqs. (8)-(10) | written factorisation and representation argument; position numerical ([results/ordinary-reviewer_check.txt](results/ordinary-reviewer_check.txt)); timelike cross-check [results/ordinary-check_cut_mass.txt](results/ordinary-check_cut_mass.txt) |
| WEYL | Finite infrared Weyl form-factor coefficient shifts from `-0.00638` to `+0.00371` | Section 4 | [results/ordinary-check_consequences.txt](results/ordinary-check_consequences.txt); convention and scheme dependent |
| PRWA | At fixed positive cutoff the shifted bound `1/R_k - 1/M_k` is exceeded by a positive `c s log s` absorption | Appendix A | written proof; same-cutoff weights |
| PRWB | Of two printed regulator-line normalisations in arXiv:2507.22169v1, only the doubled graviton term matches the stated infrared continuum magnitude (61/30 vs 17/20, in `G_N` units); its kernel is at least 5/3, so no continuum sign change | Appendix B | exact identities, [checks/check_kernel.py](checks/check_kernel.py); no inference about the authors' implementation or converged iteration |
| SIGNED | Timelike consistency test for finite signed spectral measures with logarithmic tails | Appendix C | written proof; source application conditional on a common renormalisation scale |
| MODEL | Closed-form model in which a positive cut conceals a spacelike pole | Appendix D | written; [checks/check_model.py](checks/check_model.py) high-precision check |

## Replay and evidence

- All checks: [checks/run_checks.py](checks/run_checks.py) runs seven programs in ordinary and `-O` isolated Python plus the certificate's deliberate failure; summary in [results/summary.json](results/summary.json). Tolerances: [ENVIRONMENT.md](ENVIRONMENT.md).
- Release replay and CI policy: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [.github/workflows/replay.yml](.github/workflows/replay.yml).
- Review objections and dispositions: [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md). Prior work, sources read and limitations: [RESEARCH_GATES.json](RESEARCH_GATES.json), bibliography [refs.bib](refs.bib).
- Integrity: [MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE-TEXT.md](LICENSE-TEXT.md) (CC0 1.0), [LICENSE-CODE.txt](LICENSE-CODE.txt) (MIT).

## Limits

The result concerns the printed gauge-fixed truncation and its stated normalisation and subtraction assumptions. It does not settle the existence or unitarity of a gravitational ultraviolet fixed point, reconstruct source-author software, or construct a gravity flow or physical amplitudes. The spacelike pole belongs to the truncated, subtracted inverse; it implies neither a physical graviton mass nor a vacuum instability of the exact theory. Roots and form-factor digits are numerical diagnostics; only the band enclosure is an exact certificate. PRW comparisons use preprint v1; the published journal version was not compared. No human peer review, independent reproduction or proof-assistant formalisation.
