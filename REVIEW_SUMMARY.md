# Review summary (internal, AI-assisted)

A finite-energy consistency test for the Lorentzian graviton propagator - version 0.1.0-candidate, DOI 10.5281/zenodo.24767903.

This file summarises the internal review behind this candidate. It is not external peer review. The reviews were carried out by AI systems on 2-3 December 2026 and checked against the manuscript and the cited sources. The original review files are kept private; their objections, the responses and the remaining limits are recorded here.

## What was done

1. A five-role review of the original manuscript (editor, two domain reviewers, methods, devil's advocate), run by Codex (model gpt-6-astra) in one context, followed by a source reading of the load-bearing papers. Five roles in one context are a structured single review, not five independent assessments.
2. One revision round, with two bounded extensions: Proposition 2 (the sharp least-change formula for fixed finite total weight, including degenerate cases and the absence of a contact term) and an exact rational certificate for the decisive finite-band integral.
3. A focused delta audit of the revision, then a scoped source resolution: Berg's author manuscript supplies the reciprocal-representation results, and every PRW equation reference is restricted to preprint arXiv:2507.22169v1.
4. A cross-model proof audit of the frozen revision by Claude (Opus 5.5), recorded as AI-assisted adversarial review. Each audit action was verified and incorporated; the checks were rerun.
5. A clean release replay of all checks in ordinary and optimized Python from a fresh copy, with the negative controls (see `REPLAY_RECEIPT.md`).

No reviewer found an error in the main results (Propositions 1-2, the ALR kernel and its normalisation, the finite-band certificate, the pole decomposition and the Weyl coefficient). Every finding below was actioned before freezing.

## Main objections and how they were resolved

- **Same renormalisation scale.** The signed-tail comparison applied a fixed-cutoff asymptotic formula at zero cutoff. The common-scale premise now precedes the application, and the result is stated conditionally; no exchange-of-limits theorem is asserted. The main ALR result does not depend on this appendix.
- **Source dictionary and versions.** The reviewers asked for exact source versions and an equation dictionary for the inverse, regulator, field normalisation, pole, measure, subtraction and scale. These were recorded and audited; the paper cites ALR arXiv:2606.19321v1, PRW arXiv:2507.22169v1 and the Bernland-Luger-Gustafsson 2010 report version that was read. The paper's Limitations paragraph states that the published PRW journal version was not compared.
- **Checks that vanish under optimisation.** Twenty-three `assert` statements were replaced by explicit failures, and a runner now executes every check in ordinary and `-O` mode, with a deliberately false certificate that must fail in both.
- **Floating-point evidence for the decisive inequality.** The [1,3] band cost is now enclosed by integer and rational arithmetic (`CERTIFICATE.md`): between 1.558342274 and 1.558648699, against a pole capacity of 1. Roots and form-factor digits remain labelled as numerical diagnostics with declared tolerances.
- **Theorem completeness.** Proposition 1 and the new Proposition 2 state finite `0 < R <= M`, measurability and weighted integrability, the equality and zero-budget cases, and the absent contact term; no attainment is claimed for infinite total weight.
- **PRW normalisation (cross-model audit, blocking).** An earlier appendix read the printed PRW pole-input kernel literally and reported a continuum sign change. The audit found that the literal reading gives an infrared continuum magnitude of 17/20 (in Newton-constant units), whereas the preprint states 61/30, and that the preprint prints two regulator-line normalisations differing by a factor of two (its Eqs. (27b) and (C10)). The appendix was replaced by a normalisation note: only the doubled graviton term reproduces 61/30, and its kernel `(5+56r-64r^2)/3` is at least 5/3, so there is no sign change. No claim is made about which convention the authors' numerical implementation used, or about the converged iteration.
- **Direction of a cited reciprocal characterisation (audit).** The paper now derives in one sentence the reciprocal direction it uses, citing Berg's Theorems 3.2 and 4.10 for exactly what they supply.
- **Positive-cutoff application (audit).** At positive cutoff the lowest pole sits at `k^2`; Appendix A now applies the bound to the shifted function with same-cutoff weights.
- **Scope of the spacelike pole (audit).** The paper states that the pole belongs to the truncated, subtracted inverse and implies neither a physical graviton mass nor a vacuum instability of the exact theory.
- **Smaller points (audit).** The ALR identification now cites the two printed relations that support it (their Eq. (31) and Sec. VI.C.1); the Weyl reference-scale convention and the size of the alternative shift are explicit; the running-coupling conclusion keeps the "not almost everywhere zero" hypothesis; the abstract defines massless residue, total weight and absorption; an unchecked equation-number pointer was removed.
- **Prior work and priority.** The reciprocal representation and weighted sum rules are credited as classical, and an explicit electroweak precedent for subtracting a tachyonic pole (Bettinelli and van der Bij) is cited. The contribution is the source-specific finite-band evaluation and the resulting analytic comparison; no broad priority claim is made.

## Remaining limits

- No human specialist or editorial peer review; no independent reproduction; no proof-assistant formalisation.
- The result concerns the printed gauge-fixed truncation and its stated assumptions; it does not settle the existence or unitarity of a gravitational ultraviolet fixed point or construct a gravity flow.
- The paper reconstructs consequences of printed source equations; it does not identify what any source-author software did.
- The edited bytes after the cross-model audit were checked by the reviser and by replay, not by a second fresh cross-model audit.
