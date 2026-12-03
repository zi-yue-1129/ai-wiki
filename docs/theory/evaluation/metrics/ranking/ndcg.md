---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - ranking
---

# NDCG

Normalised discounted cumulative gain (NDCG) scores a ranked list by summing the relevance of each item, discounted by how far down the list it appears, and dividing by the best possible score for the same items. It is between 0 and 1.

## Definition

For a list of predicted scores, the items are sorted by those scores. Each item contributes its true relevance divided by a logarithm of its position, so items lower down count for less. The discounted cumulative gain (DCG) is the sum of these contributions. NDCG divides DCG by the ideal DCG, which is the value obtained by sorting the items by their true relevance.

In scikit-learn, `ndcg_score` takes the true relevance and the predicted scores, and an optional cut-off $k$ that counts only the top $k$ items (see References).

## Interpretation

An NDCG of 1.0 means the ordering is ideal. Because each position is discounted, moving a highly relevant item from rank 1 to rank 5 costs more than moving it from rank 50 to rank 54. The score can use graded relevance, such as 0 to 10, which MAP cannot.

## When to use it

Use NDCG to compare rankings in search and recommendation, especially when relevance has several levels or when only the top results matter, in which case set a cut-off $k$ and report it.


## Visual walkthrough: ranking discounts and NDCG

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-position-discount-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-position-discount-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-position-discount-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="NDCG: model and ideal rankings side by side, with position-discounted gains revealed in order.">
</div>

*Original educational visual, CC BY-SA 4.0.* This original continuous animation uses the worked example's six graded relevance labels $(3,2,3,0,1,2)$. Blue bars reveal each model-ranked item's linear discounted contribution $\mathrm{rel}_i/\log_2(i+1)$; green bars show the ideal ordering $(3,3,2,2,1,0)$. The amber markers sweep down the ranks while contributions expand. The final reference totals are $\mathrm{DCG}=6.861$, $\mathrm{IDCG}=7.141$, and $\mathrm{NDCG}\approx0.961$. **Numbers printed in the footer are final totals**, not the running total at an intermediate animation instant. These are calculated teaching values, not measurements from a search system.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus this scrollable figure and use arrow keys to pan. GitHub directly displays the static preview. [GitHub-readable static SVG](../../../../assets/concept-animations/ndcg-position-discount-still.svg); [continuous SVG animation](../../../../assets/concept-animations/ndcg-position-discount-motion.svg).

## Visual walkthrough: cutoff-dependent ranking reversal

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-cutoff-reversal-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two rankers order identical graded items differently; a cutoff cursor selects NDCG values and reveals a reversal.">
</div>

*Original educational visual, CC BY-SA 4.0.* Two rankers order the same six items: A = (3, 0, 0, 0, 2, 2) and B = (2, 3, 2, 0, 0, 0). The ideal grades are (3, 2, 2, 0, 0, 0). Using linear gains, A wins at cutoff 1 (1.000 versus 0.667), but B wins at cutoff 2 (0.913 versus 0.704) and remains ahead through cutoff 6 (0.930 versus 0.853). The amber band grows across ranks 1 through the selected cutoff; the separate plot column and score markers advance together over integer cutoffs. Connecting lines are visual guides, not scores at fractional ranks. The vertical scale is 0.5 to 1 to expose the difference. Both DCG and ideal DCG use the same cutoff; report it when comparing models. These are calculated illustrative values, not measured model scores.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/ndcg-cutoff-reversal-still.svg); [full SVG animation](../../../../assets/concept-animations/ndcg-cutoff-reversal-motion.svg).

## Visual walkthrough: gain convention can reverse NDCG preferences

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-gain-convention-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-gain-convention-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-gain-convention-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Fixed graded rankings; grade gains and NDCG bars change together between linear and exponential gain.">
</div>

*Original educational visual, CC BY-SA 4.0.* Both rankers order the same four grades: A = (0, 3, 2, 1), B = (1, 2, 0, 3). Use all four ranks and the same logarithmic position discount. The orange gain bars share a fixed 0–7 scale. Linear gain gives NDCG 0.6979 for A and 0.7463 for B; exponential gain gives 0.6758 for A and 0.6289 for B. The animation blends the two gain functions continuously for teaching, recomputing the ideal DCG with the same gain at each sampled state; the normalized score bars share a 0–1 scale. The static preview is the exponential endpoint. Report the gain convention as well as the cutoff. The intermediate blend is illustrative, not a standard benchmark convention or model measurement.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/ndcg-gain-convention-still.svg); [full SVG animation](../../../../assets/concept-animations/ndcg-gain-convention-motion.svg).

## Visual walkthrough: Tied predictions straddling the cutoff

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-tied-cutoff-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Three tied items change order while the top-two cutoff and fourth item stay fixed; six NDCG values and their mean are compared.">
</div>

*Original educational visual, CC BY-SA 4.0.* Three items have identical prediction scores 0.8 and grades 3, 1, 0; a fourth item has score 0.2 and grade 2. At cutoff 2 with linear gain, the ideal grades are 3 and 2. The amber band counts the first two positions; the outlined bar selects one of the six equally probable permutations (the three digits below each bar denote the tied grades). The blue bars show NDCG on a fixed 0–1 axis. The dashed green line is their mean, about 0.510. Equivalently, each of the first two positions has expected grade 4/3 and ideal DCG stays fixed. Scikit-learn's `ndcg_score` averages ties by default; `ignore_ties=True` assumes no ties (see References). A deterministic secondary sort defines a different convention. Only tie order changes at discrete times, not prediction scores. All values are illustrative calculations, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/ndcg-tied-cutoff-still.svg); [full SVG animation](../../../../assets/concept-animations/ndcg-tied-cutoff-motion.svg).

## Visual walkthrough: Ideal-pool normalization versus candidate-only NDCG

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/ndcg-candidate-pool-still.svg" data-motion-src="../../../../assets/concept-animations/ndcg-candidate-pool-motion.svg" data-still-src="../../../../assets/concept-animations/ndcg-candidate-pool-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="The returned top two grades stay fixed while two missing judged items enter the ideal pool, increasing IDCG and reducing NDCG.">
</div>

*Original educational visual, CC BY-SA 4.0.* The returned top two grades stay (1, 1). With linear gain and cutoff 2, expanding the reference pool from (1, 1) to (1, 1, 2) and then (1, 1, 2, 3) changes the ideal top two from (1, 1) to (2, 1) and (3, 2). The numerator DCG remains 1.631; IDCG rises from 1.631 to 2.631 and 4.262, so NDCG falls from 1.000 to 0.620 and 0.383. DCG and IDCG bars use a common 0–5 scale; NDCG uses 0–1. This varies the evaluation reference pool, not the model's returned ranking. Candidate-only normalization can assess reranking quality while hiding missed relevant items; end-to-end retrieval evaluation should use a common judged reference pool and state its scope. The static frame shows the full-pool case. All values are illustrative calculations, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/ndcg-candidate-pool-still.svg); [full SVG animation](../../../../assets/concept-animations/ndcg-candidate-pool-motion.svg).

## Worked example

Take six items whose graded relevance, in the order the model ranks them, is $(3, 2, 3, 0, 1, 2)$. The discounted cumulative gain is $\mathrm{DCG} = \sum_{i=1}^{6} \mathrm{rel}_i / \log_2(i + 1) \approx 6.86$. The ideal order $(3, 3, 2, 2, 1, 0)$ gives $\mathrm{IDCG} \approx 7.14$, so NDCG is $6.86 / 7.14 \approx 0.96$.

## Properties and variants

- **Gain and discount.** The gain is the relevance, and the discount $1 / \log_2(i + 1)$ falls with rank $i$. Järvelin and Kekäläinen (2002) introduced this family of discounted cumulated gains. Scikit-learn uses linear gain. Web search often uses exponential gain, $2^{\mathrm{rel}} - 1$, which weights high grades more heavily.
- **Normalisation.** Dividing by the ideal DCG gives 1 for the best possible order of the same items, so scores are comparable across queries with different numbers of relevant items.
- **Cut-off variant.** NDCG@$k$ computes both DCG and the ideal DCG over the top $k$ positions, so it measures only the top of the list.
- **Limit.** The discount base and the gain function are conventions. Two papers reporting "NDCG" may use different ones, so the formula must be stated.

## Pitfalls

- **Normalisation per query.** NDCG is computed for each query and then averaged. A query with no relevant items needs a stated convention.
- **Cut-off.** Results at $k = 10$ and at $k = $ all items answer different questions. Report the cut-off with the score.

## Related metrics

[MAP](map.md) uses binary relevance and averages precision over relevant items. The family overview is [Ranking Metrics](index.md).

## References

### Articles and documentation

- scikit-learn contributors. *ndcg_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ndcg_score.html — API reference giving the definition, the top-$k$ option and a worked example.
- Manning, C. D., Raghavan, P. & Schütze, H. *Evaluation of ranked retrieval results*, online edition of *Introduction to Information Retrieval*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html — Describes ranked retrieval evaluation, the setting in which discounted gain measures were developed.

### Additional sources

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of the scorers for classification, regression and ranking, and when each is appropriate.
- scikit-learn contributors. *average_precision_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html — API reference for average precision computed from prediction scores, with its step-wise formula.
- Wang, Y., Wang, L., Li, Y., He, D., Chen, W. & Liu, T.-Y. (2013). A theoretical analysis of NDCG type ranking measures. arXiv:1304.6480. https://arxiv.org/abs/1304.6480 — Theoretical analysis of NDCG-type ranking measures and the position discounts they use.
