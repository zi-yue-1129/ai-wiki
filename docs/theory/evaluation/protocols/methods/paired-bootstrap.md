---
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - statistics
---

# Paired Bootstrap

The paired bootstrap estimates how uncertain a difference between two methods is, by resampling the examples on which both methods were tested together. Because the two methods share each example, the resampling keeps that pairing and accounts for covariance between the scores; the interval can be narrower or wider than one based on independent resampling (Efron, 1992).

## Procedure

For a test set of n examples, record the score of each method on every example. Draw n examples with replacement, compute the difference in the mean score on the resample, and repeat many times, commonly 1,000 or more. The middle 95 per cent of these differences gives an interval. If the interval excludes zero, the difference is unlikely to be explained by which examples happened to be in the test set.

### Visual walkthrough

<div tabindex="0" role="region" aria-label="Horizontally scrollable paired-bootstrap teaching diagram" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-resampling-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Paired bootstrap: the original five A-minus-B differences are resampled in matched pairs, with example 4 appearing twice in one draw.">
</div>

*Original continuous teaching diagram, CC BY-SA 4.0. On the website use Play/Pause (or Enter/Space on the button). The two colours travel **together as one paired observation** into each destination. One illustrative draw selects original example indices (4, 2, 4, 1, 5), giving the differences (+0.5, −0.1, +0.5, +0.3, −0.2) and a mean difference of +0.20, compared with +0.14 for all five original observations. The duplicate index demonstrates replacement. **These are constructed numbers, not benchmark/model measurements.** One draw is *not* a confidence interval: an interval requires many resamples and an explicit interval rule. A cluster-aware analysis would resample independent clusters instead. [GitHub-readable still](../../../../assets/concept-animations/paired-bootstrap-resampling-still.svg).*

## When it applies

The unit of resampling must match how the data depends on itself. Several turns in one conversation, or several questions about one document, are not independent, so they should be resampled together. SciPy's bootstrap implementation provides the general resampling machinery (SciPy contributors).

### Cluster resampling: preserving dependence

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two clusters of paired differences, with row and cluster bootstrap distributions and their standard deviations.">
</div>

Two equally sized independent clusters each have two paired differences: A contains (+1, +1), B contains (−1, −1). Four row draws can break clusters; two whole-cluster draws preserve both differences per draw (e.g., A twice). The bars show exact resampling distributions, not a histogram of a single draw: x is the mean difference and P is its probability. Row draws give five probabilities (1, 4, 6, 4, 1)/16; cluster draws give probabilities (1, 2, 1)/4 at −1, 0, 1. Their standard deviations are 0.500 and approximately 0.707. **Constructed values, not measured model results or a reliable confidence interval.** Two clusters are far too few for reliable inference; unequal cluster sizes require explicit estimand and weighting choices. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/paired-bootstrap-cluster-spread-still.svg) · [Full animated SVG](../../../../assets/concept-animations/paired-bootstrap-cluster-spread-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

### Pairing and covariance: identical marginals, different uncertainty

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg" data-motion-src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-motion.svg" data-still-src="../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Aligned and opposite pairings have the same marginal scores; their exact bootstrap distributions differ.">
</div>

Both constructed datasets contain scores (0, 1) for each model and the same mean difference of zero. In the aligned dataset, the paired differences are (0, 0); in the opposite dataset they are (−1, +1). The four equally likely ordered bootstrap draws of two matched observations are 11, 12, 21 and 22. The right-hand histogram accumulates their counts, giving (1, 2, 1) at mean differences −1, 0, +1, or probabilities (1/4, 1/2, 1/4). The left histogram has all four draws at zero. The exact bootstrap standard deviations are 0 and √(1/2) ≈ 0.707. In general, Var(A−B) = Var(A) + Var(B) − 2 Cov(A,B); positive covariance can reduce uncertainty relative to independent resampling, while negative covariance can increase it. These are two hypothetical datasets, not permission to shuffle real paired outcomes, and two observations are insufficient for reliable inference. The numbers are schematic, not measured benchmark results. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/paired-bootstrap-pairing-variance-still.svg) · [Full animated SVG](../../../../assets/concept-animations/paired-bootstrap-pairing-variance-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

## Reporting

State the number of resamples, the resampling unit, the confidence level and the method for the interval, such as percentile or bias-corrected. Report the difference alongside the interval, not only the two scores.

## Limitations

- **Test-set variance only.** The bootstrap captures variation from which examples were tested, not from training runs. Repeat training with several seeds when the claim depends on it.
- **Small sets.** With very few examples, the interval is itself unreliable.
- **Dependence.** Ignoring a grouping in the data gives intervals that are too narrow.

## Related

- [Protocols overview](../index.md) explains why uncertainty must be reported.
- [Cross-validation](cross-validation.md) gives repeated estimates from different splits.

## References

### Seminal papers

- Efron, B. (1992). *Bootstrap Methods: Another Look at the Jackknife*. In *Breakthroughs in Statistics*, Vol. 1. Springer. https://doi.org/10.1007/978-1-4612-4380-9_41 — Introduces the bootstrap as a general method for estimating uncertainty, as a reprint of the 1979 paper.

### Articles and documentation

- SciPy contributors. *scipy.stats.bootstrap*. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html — Describes bootstrap confidence intervals and the resampling options for matched observations.
- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — Shows that a re-collected test set can reveal fit to the original collection.

### Additional sources

- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — Evaluates models across scenarios and metrics, so differences need intervals.
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — Examines construct validity and the limits of broad claims from benchmarks.
