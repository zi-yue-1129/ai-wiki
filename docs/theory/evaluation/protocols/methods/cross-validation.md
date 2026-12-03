---
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - statistics
---

# Cross-Validation

Cross-validation estimates how well a model generalises by training and testing it on several different splits of the same data, then averaging the results. It makes better use of small datasets than one train-test split, and it was introduced as a way to choose and assess predictive models without spending all the data on a single test set (Stone, 1974).

## Procedure

In k-fold cross-validation, the data is divided into k folds. Each fold is held out once as the test set while the model trains on the others, and the k scores are averaged. Stratified folds keep the class proportions the same in every fold, which matters when classes are imbalanced. Group folds keep all examples from one unit, such as one patient, in the same fold.

## Animated five-fold walkthrough

<div role="region" tabindex="0" aria-label="Scrollable teaching figure" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-fold-rotation-still.svg" data-motion-src="../../../../assets/concept-animations/cv-fold-rotation-motion.svg" data-still-src="../../../../assets/concept-animations/cv-fold-rotation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Five-fold cross-validation matrix with one green held-out fold per fit, blue training folds and progressively revealed example scores.">
</div>

[View original continuously animated SVG](../../../../assets/concept-animations/cv-fold-rotation-motion.svg)

Columns F1–F5 represent disjoint data partitions and **each row is a freshly fitted model**: the teal cell is its held-out validation fold, while the four blue cells supply training data. The scan marker moves through five separate fits; it does **not** mean one model trains incrementally across the rows. Illustrative fold scores $0.82, 0.85, 0.79, 0.88, 0.84$ average to $0.836$; they are **not measured scores**. When cross-validation is used for hyperparameter selection, use a separate outer evaluation loop (nested CV) rather than reporting the selection score as unbiased test performance. Play/Pause works with keyboard controls on MkDocs; the 640-pixel figure can be scrolled on narrow screens.

[Open GitHub-readable static fallback](../../../../assets/concept-animations/cv-fold-rotation-still.svg). *Original instructional figure, CC BY-SA 4.0.*

## Choosing hyperparameters

Cross-validation is also used to choose settings. When that is done, the outer loop must be separate from the inner loop that selects settings, or the reported score will be optimistic. A nested design uses an inner loop for selection and an outer loop for the final estimate.

### Nested cross-validation: selection versus evaluation

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-nested-selection-still.svg" data-motion-src="../../../../assets/concept-animations/cv-nested-selection-motion.svg" data-still-src="../../../../assets/concept-animations/cv-nested-selection-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Fold C is held out during two inner fits per candidate; h2 is selected, refitted, then tested on C.">
</div>

This figure shows one outer split only. Fold C stays held out during selection. Each candidate h1 and h2 is freshly fitted on each of the two inner splits of A and B. Their validation scores (0.60, 0.80) and (0.90, 0.70) average to 0.70 and 0.80, respectively. Select h2, refit it on A+B, then evaluate on C to obtain 0.65. The best inner score is not the outer test score. Full nested CV rotates the outer held-out fold, repeats selection and refitting independently, and aggregates the outer scores. Fit preprocessing within each respective training split too. **These are constructed scores, not model measurements.** On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/cv-nested-selection-still.svg) · [Full animated SVG](../../../../assets/concept-animations/cv-nested-selection-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

### Group-aware splitting: preventing shared-identity leakage

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/cv-group-leakage-still.svg" data-motion-src="../../../../assets/concept-animations/cv-group-leakage-motion.svg" data-still-src="../../../../assets/concept-animations/cv-group-leakage-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Row split shares two patient identities; group reassignment eliminates them.">
</div>

Two observations per patient, A and B. On the left, row-level splitting puts both patients into training and testing; orange outlines mark the shared identities. On the right, reassign the samples of A to training, then the samples of B to testing: the number of shared identities falls from two to one to zero. The intermediate assignment illustrates construction, not a valid evaluation split. Repeat group-wise splits as appropriate; disjoint patient IDs do not guarantee that every other source of leakage is eliminated. This is a constructed example, not measured model performance. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/cv-group-leakage-still.svg) · [Full animated SVG](../../../../assets/concept-animations/cv-group-leakage-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

## Reporting

State the number of folds, whether the folds are stratified or grouped, whether the folds are shuffled, and the spread of the fold scores as well as their mean. Each fold has its own variance, so the mean alone does not show how stable the result is.

## Limitations

- **Dependence between folds.** Duplicate or related examples split across folds inflate the estimate.
- **Time order.** Shuffled folds are invalid for forecasting, where only earlier data may train a model that predicts later data.
- **Overlap with training.** Folds reused across many comparisons can favour whichever method was tuned on them.

## Related

- [Protocols overview](../index.md) describes the splits in more detail.
- [Paired bootstrap](paired-bootstrap.md) estimates uncertainty for the difference between two methods.

## References

### Seminal papers

- Stone, M. (1974). *Cross-Validatory Choice and Assessment of Statistical Predictions*. Journal of the Royal Statistical Society: Series B. https://doi.org/10.1111/j.2517-6161.1974.tb00994.x — Introduces cross-validation as a method for choosing and assessing predictive models.

### Articles and documentation

- scikit-learn contributors. *Cross-validation: evaluating estimator performance*. https://scikit-learn.org/stable/modules/cross_validation.html — Explains k-fold, stratified, group and time-aware splitting.
- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — Evaluates models across scenarios and metrics, so a single split can hide trade-offs.

### Additional sources

- Recht, B. et al. (2019). *Do ImageNet Classifiers Generalize to ImageNet?* arXiv. https://arxiv.org/abs/1902.10811 — Shows that a re-collected test set can reveal fit to the original collection.
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — Examines construct validity and the limits of broad claims from benchmarks.
- Chollet, F. (2019). *On the Measure of Intelligence*. arXiv. https://arxiv.org/abs/1911.01547 — Argues that skill on a fixed task is a weak measure of intelligence.
