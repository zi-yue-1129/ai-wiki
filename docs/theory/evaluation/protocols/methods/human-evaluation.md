---
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - human-evaluation
---

# Human Evaluation

Human evaluation asks people to judge system outputs directly, for example on fluency, correctness or preference. It is the reference against which automatic metrics and model judges are checked, but it is only useful when the raters, the instructions and the agreement between raters are reported (Gehrmann et al., 2022).

## Procedure

Raters receive instructions and a rating scale, usually with worked examples, and each item is rated by several people. Pairwise preference, where raters choose between two outputs, is often more reliable than an absolute scale. The sample of items should be drawn to represent the use case, not chosen to favour one system.

## Agreement

Inter-rater agreement shows whether the judgements are consistent enough to mean something. Common statistics include Cohen's kappa for two raters and Krippendorff's alpha for several, and they should be reported with the number of items and raters. Low agreement suggests the rubric is unclear, not that the raters are careless.

## Animated chance-adjusted agreement

<div role="region" tabindex="0" aria-label="Scrollable teaching figure" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/human-kappa-marginals-still.svg" data-motion-src="../../../../assets/concept-animations/human-kappa-marginals-motion.svg" data-still-src="../../../../assets/concept-animations/human-kappa-marginals-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Three two-rater count tables retain eight agreements out of ten while the expected agreement increases and kappa falls.">
</div>

The three illustrative count tables have diagonal counts (4, 4), (6, 2) and (8, 0); both off-diagonal counts stay at one. Observed agreement stays at 0.80. Both raters' positive marginal proportions change from 0.50 to 0.70 to 0.90. Cohen's kappa uses $p_e=p^2+(1-p)^2$ for these equal marginals and $\kappa=(p_o-p_e)/(1-p_e)$ (Cohen, 1960). Expected agreement is 0.50, 0.58 and 0.82, so kappa is approximately 0.60, 0.52 and −0.11. Here expected agreement means independent ratings with the observed marginal proportions, not a measured random guessing process. The negative result is possible even with high observed agreement. Report the count table, raw agreement and kappa together; none alone establishes validity. These are constructed counts, not empirical ratings.

On the website, use the keyboard-accessible Play/Pause button; narrow screens can scroll horizontally. Reduced-motion preference retains the still. [Full animated SVG](../../../../assets/concept-animations/human-kappa-marginals-motion.svg) · [GitHub-readable static fallback](../../../../assets/concept-animations/human-kappa-marginals-still.svg). *Original instructional figure, CC BY-SA 4.0.*

## Reporting

Report who the raters were and how they were recruited, what they were paid or instructed, the scale and the instructions, the number of items and ratings, the agreement statistic and how disagreements were resolved. Without these, the result cannot be repeated.

## Limitations

- **Cost.** Human ratings are slow and expensive, so samples are small and intervals are wide.
- **Rater effects.** Expertise, fatigue and the order of items can change the judgements.
- **Validity.** A rating scale captures what it asks for, and a fluent answer can still be wrong.

## Related

- [LLM as judge](llm-as-judge.md) is checked against human ratings like these.
- [Elo rating and arenas](elo-rating.md) aggregates human pairwise preferences.

## References

### Seminal papers

- Cohen, J. (1960). *A Coefficient of Agreement for Nominal Scales*. Educational and Psychological Measurement, 20(1), 37–46. https://doi.org/10.1177/001316446002000104 — Defines chance-adjusted agreement for two raters using nominal categories.
- Gehrmann, S. et al. (2022). *Repairing the Cracked Foundation: A Survey of Obstacles in Evaluation Practices for Generated Text*. arXiv. https://arxiv.org/abs/2202.06935 — Surveys evaluation practice for generated text, including the reporting problems of human evaluation.

### Articles and documentation

- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — Evaluates models across scenarios and metrics, with human judgements alongside automatic ones.
- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. arXiv. https://arxiv.org/abs/2306.05685 — Compares model-based judges with human preferences.

### Additional sources

- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — Examines construct validity and the limits of broad claims from benchmarks.
- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — Shows that a re-collected test set can reveal fit to the original collection.
