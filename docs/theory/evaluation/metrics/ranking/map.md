---
related:
  - engineering/evaluation
tags:
  - evaluation
  - metrics
  - ranking
---

# Mean Average Precision

Mean average precision (MAP) is the average, over queries, of the average precision of each ranked list. Average precision for one query is the mean of the precision values at each position where a relevant item appears. MAP summarises ranking quality with binary relevance labels.

## Definition

For one query with ranked list $1..N$, let $P(k)$ be the precision in the top $k$ results and $\text{rel}(k) = 1$ if item $k$ is relevant. Then

$$\text{AP} = \frac{1}{R} \sum_{k=1}^{N} P(k)\, \text{rel}(k)$$

where $R$ is the number of relevant items. MAP is the mean of AP over all queries. The Manning et al. chapter in References defines average precision in this way.

Note that scikit-learn's `average_precision_score` computes AP for one set of scores, the step-wise area under the precision-recall curve, which is the same idea for a single ranking (see References).

## Interpretation

MAP is high when relevant items are placed early and consistently. It rewards finding all relevant items, because a relevant item that is never retrieved contributes nothing to the sum.

## When to use it

Use MAP for information retrieval benchmarks where relevance is yes or no and every relevant item matters. Use [NDCG](ndcg.md) when relevance has several levels or only the top results count.


## Visual walkthrough: from per-query AP to MAP

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-precision-at-hits-still.svg" data-motion-src="../../../../assets/concept-animations/map-precision-at-hits-motion.svg" data-still-src="../../../../assets/concept-animations/map-precision-at-hits-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="MAP: two binary-relevance rankings, scanning the precision of relevant hits and accumulating AP per query.">
</div>

*Original educational visual, CC BY-SA 4.0.* This original continuous animation evaluates **two queries**, not just one AP. Query A has relevance $(1,0,1,0,0,1)$: precisions at relevant ranks 1, 3, and 6 are $1$, $2/3$, and $1/2$, giving $\mathrm{AP}_A=0.722$. Query B has relevance $(0,1,1,0,1,0)$: precisions at ranks 2, 3, and 5 are $1/2$, $2/3$, and $3/5$, giving $\mathrm{AP}_B=0.589$. Equal weighting yields $\mathrm{MAP}=(\mathrm{AP}_A+\mathrm{AP}_B)/2=0.656$. The amber cursor sweeps across ranks; only relevant hits contribute to the growing AP bar. **AP numbers next to the bars are final values**, not instantaneous partial scores. All ranks and values are explicitly constructed examples, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus this scrollable figure and use arrow keys to pan. GitHub directly displays the static preview. [GitHub-readable static SVG](../../../../assets/concept-animations/map-precision-at-hits-still.svg); [continuous SVG animation](../../../../assets/concept-animations/map-precision-at-hits-motion.svg).

## Visual walkthrough: unretrieved relevant items and the AP denominator

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-missed-relevance-still.svg" data-motion-src="../../../../assets/concept-animations/map-missed-relevance-motion.svg" data-still-src="../../../../assets/concept-animations/map-missed-relevance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Three of four relevant items appear in six retrieved ranks; fixed-denominator AP and the hit-only precision mean diverge as the cutoff advances.">
</div>

*Original educational visual, CC BY-SA 4.0.* A query has four known relevant items in total, but the six retrieved items have labels (1, 0, 1, 0, 1, 0). One relevant item is never returned. With the fixed-total convention, truncated AP divides the precision sum by R = 4 at every cutoff. At cutoff 1 it is 0.25; at cutoff 6 it is (1 + 2/3 + 3/5)/4 = 0.567. Dividing instead by the number of retrieved relevant hits gives 1.000 and 0.756 respectively; this hit-only mean is not AP under the stated convention. The amber band includes ranks 1 through the cutoff. Filled circles count relevant hits inside that prefix; hollow circles are not yet included, and the dashed circle represents the relevant item that is never returned. The two markers advance over integer cutoffs; connecting lines are only visual guides. Other AP@k conventions exist and should be named explicitly. MAP averages per-query AP, not the hit-only means. All labels and scores are illustrative calculations, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/map-missed-relevance-still.svg); [full SVG animation](../../../../assets/concept-animations/map-missed-relevance-motion.svg).

## Visual walkthrough: query weighting can reverse aggregate preferences

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-query-weighting-still.svg" data-motion-src="../../../../assets/concept-animations/map-query-weighting-motion.svg" data-still-src="../../../../assets/concept-animations/map-query-weighting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two fixed per-query AP scores per ranker; changing query weights reverses the aggregate preference.">
</div>

*Original educational visual, CC BY-SA 4.0.* Two queries have one and four relevant items, respectively. With the fixed-total AP convention, ranker A retrieves the sole relevant item at rank 1 for Q1 and only one relevant item at rank 1 for Q2. Ranker B retrieves the Q1 hit at rank 2 and only two Q2 hits at ranks 1 and 2. Their per-query AP values are A = (1, 0.25) and B = (0.5, 0.5). Standard MAP gives equal query weights: A = 0.625, B = 0.5. Moving the weights to (0.2, 0.8), proportional to the number of relevant items, yields A = 0.4 and B = 0.5. The top orange and slate segments show query weights, the fixed middle bars show per-query AP, and the bottom bars show the aggregate. The static preview is the relevance-count-weighted endpoint. This weighted mean is not standard MAP and is not pooled AP computed by merging prediction scores across queries. All values are illustrative, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/map-query-weighting-still.svg); [full SVG animation](../../../../assets/concept-animations/map-query-weighting-motion.svg).

## Visual walkthrough: Tie-averaged rank AP versus threshold AP

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-tied-threshold-still.svg" data-motion-src="../../../../assets/concept-animations/map-tied-threshold-motion.svg" data-still-src="../../../../assets/concept-animations/map-tied-threshold-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="A relevant item moves through three tied positions; rank AP values are compared with their mean and threshold-grouped AP.">
</div>

*Original educational visual, CC BY-SA 4.0.* Four judged items have labels (1, 0, 0, 1) and scores (0.8, 0.8, 0.8, 0.2). Both relevant items are retrieved. A uniform random tie break places the first relevant item at ranks 1, 2 or 3 with equal probability; the other stays at rank 4. The orange outline selects the current order. Rank AP is respectively 0.750, 0.500 or 0.417, so its uniform mean is 5/9 (green dashed line). The score-threshold convention used by `average_precision_score` includes all three tied items together: precision is 1/3 at recall 1/2 and 1/2 at recall 1. Weighting by recall increments gives 5/12 (orange dotted line), not 5/9. The three digits below the bars encode the tied block's binary relevance order. Neither convention changes the underlying prediction scores; report the tie policy (see References). These are illustrative calculations, not model measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/map-tied-threshold-still.svg); [full SVG animation](../../../../assets/concept-animations/map-tied-threshold-motion.svg).

## Visual walkthrough: Query-specific score shifts change pooled AP

<div role="region" tabindex="0" aria-label="Horizontally scrollable ranking metric illustration" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/map-pooled-score-shift-still.svg" data-motion-src="../../../../assets/concept-animations/map-pooled-score-shift-motion.svg" data-still-src="../../../../assets/concept-animations/map-pooled-score-shift-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Both queries retain a positive before a negative, but shifting query B scores changes the combined ranking and pooled AP while MAP stays one.">
</div>

*Original educational visual, CC BY-SA 4.0.* Each of two queries has one relevant (+) and one non-relevant (−) item. Query A scores stay (0.80, 0.70); query B scores start at (0.50, 0.40) and receive offsets 0.25 and 0.45 in the next two states. Within each query the relevant item always ranks first, so both AP values and equal-query MAP remain 1. The pooled order, obtained by sorting all four scores together, changes from A+, A−, B+, B− to A+, B+, A−, B− and then B+, B−, A+, A−. Pooled AP is respectively 5/6, 1 and 5/6. The four score dots share a 0–1 scale, the colored cards show the pooled order, and the bars share a 0–1 scale. There are no ties in the three illustrated states. Pooled AP assumes scores can be compared across queries; MAP does not require that comparability. The static preview shows the middle state. All values are constructed examples, not measurements.

On the website, use the Play/Pause button (keyboard Enter/Space). Reduced-motion preference defaults to the static fallback. On narrow screens, focus the figure and use arrow keys to pan. [GitHub-readable static SVG](../../../../assets/concept-animations/map-pooled-score-shift-still.svg); [full SVG animation](../../../../assets/concept-animations/map-pooled-score-shift-motion.svg).

## Worked example

Take one query whose ranked list has binary labels $(1, 0, 1, 0, 0, 1)$, where 1 means relevant. Precision at the three relevant positions is $1/1$, $2/3$ and $3/6$. Average precision is $(1 + 2/3 + 1/2) / 3 \approx 0.72$. MAP over several queries is the mean of such values.

## Properties and variants

- **Binary relevance and recall.** AP divides by $R$, the total number of relevant items, not by the number retrieved. Relevant items that are never retrieved therefore lower the score, which makes MAP sensitive to recall.
- **Truncated variant.** MAP@$k$ counts only relevant items in the top $k$. The denominator may be the total number of relevant items or $k$, depending on the convention, which must be stated.
- **Geometric mean.** GMAP takes the geometric mean of per-query AP, which penalises queries that score near zero more strongly.
- **Limit.** MAP assumes the judgements are complete. Unjudged relevant items count as non-relevant, which biases the score downward.

## Pitfalls

- **Query weighting.** MAP gives every query equal weight, so a few queries with many relevant items do not dominate. Report the number of queries.
- **Incomplete judgments.** If some relevant items are not labelled, MAP is underestimated. This is a property of the test collection, not of the ranking.

## Related metrics

[NDCG](ndcg.md) uses graded relevance and discounts by position. The family overview is [Ranking Metrics](index.md).

## References

### Articles and documentation

- Manning, C. D., Raghavan, P. & Schütze, H. *Evaluation of ranked retrieval results*, online edition of *Introduction to Information Retrieval*. https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html — Defines average precision for a single ranked list, which MAP averages over queries.
- scikit-learn contributors. *average_precision_score*. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html — API reference for average precision from scores, and its step-wise formula.

### Additional sources

- scikit-learn contributors. *Metrics and scoring: quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html — Overview of the scorers for classification, regression and ranking, and when each is appropriate.
- Robertson, S. (2008). A new interpretation of average precision. In *Proceedings of SIGIR 2008*. https://doi.org/10.1145/1390334.1390453 — Offers a new interpretation of average precision as a single-number retrieval measure.
- Järvelin, K. & Kekäläinen, J. (2002). Cumulated gain-based evaluation of IR techniques. *ACM Transactions on Information Systems*. https://doi.org/10.1145/582415.582418 — Introduces discounted cumulated gain, the basis of NDCG.
