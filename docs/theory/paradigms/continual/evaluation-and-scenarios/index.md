---
related:
- theory/paradigms/supervised/evaluation-and-validation/index.md
tags:
  - continual learning
  - benchmarks
  - evaluation
---

# Evaluation and Scenarios

Continual learning results depend heavily on the setting. A method can look strong in one scenario and fail in another, so the scenario and the metrics must be stated clearly. This subtopic covers the main scenarios, the metrics used to measure forgetting and intransigence, and the common benchmark practices.

## Overview

Three scenarios are common. In task-incremental learning, the task identity is known at test time. In domain-incremental learning, the task changes the input distribution but not the label set. In class-incremental learning, new classes arrive and the model must choose among all classes seen so far, which is the hardest setting.

### Domain-incremental learning: fixed labels do not imply a fixed decision rule

In domain-incremental learning the prediction space stays fixed and context identity is not supplied at test time.[^domain-shift] Consider a one-dimensional example with labels 0 and 1, and a classifier $\hat y=\mathbf{1}[x\ge h]$. Domain A contains features $(1,2,4,5)$ with labels $(0,0,1,1)$; domain B contains $(4,5,7,8)$ with the same respective labels.

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-domain-shift-still.svg" data-motion-src="../../../../assets/concept-animations/continual-domain-shift-motion.svg" data-still-src="../../../../assets/concept-animations/continual-domain-shift-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Domain B features translate three units while labels stay fixed. At threshold 3, A and B scores are 4/4 and 2/4; at threshold 6, they are 2/4 and 4/4.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-domain-shift-still.svg).*

The points in B move to illustrate the constructed distribution change; the motion is not a measured trajectory. Threshold 3 correctly classifies all four A examples but only two B examples. Threshold 6 reverses the scores. At features 4 and 5, the two domains actually have opposite labels, so no deterministic classifier of this scalar alone can be perfect on both; this is not a pure covariate-shift assumption with invariant conditional labels. A learner might exploit additional context cues, but an oracle domain identifier would change the evaluation protocol. Report both old- and new-domain accuracy under the same prediction rule.

## Metrics

- **Forgetting**: the drop in accuracy on an earlier task after later training.
- **Intransigence**: the inability to learn a new task well because of constraints from earlier ones.
- **Forward and backward transfer**: how learning one task affects performance on future and past tasks.
- **Average accuracy**: the mean accuracy over all tasks after the whole sequence, a single summary that hides the trade-off above.

### Forward transfer requires pre-task evaluation

Let $R_{i,j}$ denote task $j$ test accuracy after training task $i$, and $b_j$ its test accuracy at random initialization. GEM defines forward transfer as the mean of the entries immediately above the diagonal, after subtracting the corresponding initial scores:[^fwt]

$$
\mathrm{FWT}=\frac{1}{T-1}\sum_{j=2}^{T}(R_{j-1,j}-b_j),\qquad T>1.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" data-motion-src="../../../../assets/concept-animations/continual-forward-transfer-motion.svg" data-still-src="../../../../assets/concept-animations/continual-forward-transfer-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Task B scores 40% at initialization and 55% after A, before B training. Task C scores 50% at initialization and 45% after B, before C training. Forward transfer is plus 5 percentage points.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-forward-transfer-still.svg).*

In a three-task example, the evaluator records the initial scores for B and C. After A, it measures B before any B training (55% versus 40%); after B, it measures C before any C training (45% versus 50%). The differences are +15 and −5 percentage points, so FWT is +5 percentage points. The bars reveal discrete evaluations, then their differences; they do not interpolate training accuracy. Task A has no prior training task and is excluded. A positive average does not imply improvement for every future task. This definition requires an evaluable output space (and task descriptors where required) before training each task; future test labels must not be used for training or tuning. A lower-triangular matrix that omits future-task scores, such as the example on the [parent page](../index.md), cannot estimate this metric.

### Historical peak forgetting differs from backward transfer

GEM compares the final score with the score just after learning a task. RWalk instead compares it with the best recorded earlier score.[^fwt][^peak] For an old task $j<T$, the signed contribution to BWT is $R_{T,j}-R_{j,j}$; historical-peak forgetting is

$$
f_j^T=\max_{1\le i<T} R_{i,j}-R_{T,j},\qquad F_T=\frac{1}{T-1}\sum_{j=1}^{T-1}f_j^T.
$$

The maximum uses earlier measured checkpoints (here every displayed checkpoint is available for task A). In the RWalk convention it excludes the current checkpoint and is not clipped to zero, so forgetting can be negative if the current score exceeds all earlier scores.

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" data-motion-src="../../../../assets/concept-animations/continual-peak-forgetting-motion.svg" data-still-src="../../../../assets/concept-animations/continual-peak-forgetting-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Task A accuracy after A, B, C and D is 70%, 90%, 80% and 75%. Final minus immediate post-A accuracy is plus 5 percentage points, but previous peak minus final is 15 percentage points.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-peak-forgetting-still.svg).*

For task A, the scores after A, B, C and D are 70%, 90%, 80% and 75%. Its BWT contribution is +5 percentage points, yet it has lost 15 percentage points from its earlier peak. These are per-task quantities, not averages across the three old tasks. The animation connects measured checkpoints for readability; intervening accuracies are unknown. Use comparable evaluation protocols and state the checkpoint frequency: more evaluations may reveal a higher peak.

### Intransigence uses a joint-training reference

RWalk measures new-task learning after task $k$ has been trained, against a reference trained on the union of training data through $k$. Both are evaluated on the same held-out examples from task $k$, using the same prediction protocol.[^intransigence]

$$
I_k=a_k^*-R_{k,k}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-intransigence-still.svg" data-motion-src="../../../../assets/concept-animations/continual-intransigence-motion.svg" data-still-src="../../../../assets/concept-animations/continual-intransigence-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Joint reference and incremental accuracy for task B are 80% and 60%, giving plus 20 percentage points. For C they are 75% and 80%, giving minus 5 percentage points.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-intransigence-still.svg).*

Task B has a positive gap of 20 percentage points; task C has a negative gap of 5 percentage points. Each comparison reveals the two scores before showing their signed difference. Lower intransigence means a smaller shortfall relative to the chosen reference. The reference is not a theoretical upper bound, and the gap alone does not identify its cause. Unlike forgetting, the metric compares two models on the current task rather than the same model across time. Unlike GEM forward transfer, it is measured after training the current task. Joint training may be costly or infeasible; document any approximation, and keep test labels out of training.

### Equal task weighting versus pooled accuracy

GEM's final average accuracy gives every task equal weight.[^fwt] If task $j$ has $n_j$ held-out samples and $c_j$ correct predictions at the final checkpoint, then the task mean and pooled sample accuracy are

$$
A_{\mathrm{task}}=\frac1T\sum_j\frac{c_j}{n_j},\qquad
A_{\mathrm{pool}}=\frac{\sum_j c_j}{\sum_j n_j}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-task-pooling-still.svg" data-motion-src="../../../../assets/concept-animations/continual-task-pooling-motion.svg" data-still-src="../../../../assets/concept-animations/continual-task-pooling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two models on tasks with 20 and 80 samples. A has 18 and 40 correct; B has 10 and 64 correct. Equal-task scores are A 70%, B 65%; pooled scores are A 58%, B 74%.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-task-pooling-still.svg).*

With 20 and 80 examples, model A achieves 90% and 50%, while model B achieves 50% and 80%. The equal-task mean ranks A above B (70% versus 65%), but pooling correct predictions ranks B above A (74% versus 58%). Each coloured segment represents a task's contribution to the weighted sum, not the number of examples by itself. The pale remainder represents weighted errors. The animation accumulates those contributions first with weights 0.5 and 0.5, then with weights 0.2 and 0.8. The predictions are unchanged: only the aggregation changes. These two scores coincide for equal task sizes; neither weighting is universally preferable. Report the intended unit of evaluation and use disjoint test partitions (or explicitly define how repeated samples are counted).

### Online prequential evaluation: predict before updating

For a supervised stream with immediately available feedback after prediction, prequential (predictive sequential) evaluation scores each incoming sample with the model state before that sample's update.[^prequential-order] With $\theta_{t-1}$ the state before sample $t$, the cumulative accuracy is

$$
A_n=\frac1n\sum_{t=1}^n\mathbf{1}[f_{\theta_{t-1}}(x_t)=y_t].
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-prequential-order-still.svg" data-motion-src="../../../../assets/concept-animations/continual-prequential-order-motion.svg" data-still-src="../../../../assets/concept-animations/continual-prequential-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Four unseen identifiers predict 0 before updating. True labels 1, 0, 1, 0 are revealed one by one and then memorized. Prequential accuracy is 2/4; post-update accuracy on the same examples is 4/4.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-prequential-order-still.svg).*

A deliberately simple lookup learner predicts 0 for unseen identifiers and memorizes each label after scoring. For four distinct identifiers with labels 1, 0, 1, 0, the pre-update prediction is always 0. The animation reveals the prediction first, then the label and correctness, then the post-update prediction. The valid prequential score is 2/4; evaluating the same examples after their labels have been stored gives 4/4, an in-sample score rather than evidence of prospective prediction quality. This is a constructed counterexample, not a benchmark result. Delayed labels require preserving the original prediction until feedback arrives. A cumulative score describes the whole stream; sliding-window or fading estimates answer different questions about recent performance.

### Delayed feedback: preserve the prediction made at arrival

With verification latency, a sample's label may arrive after other updates. For one-shot prediction evaluation, store the sample ID and the prediction made at arrival, then score that prediction when its label arrives. Continuous re-evaluation of revised predictions is a distinct protocol, which should report the permitted prediction times and latency.[^delayed-feedback]

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-delayed-feedback-still.svg" data-motion-src="../../../../assets/concept-animations/continual-delayed-feedback-motion.svg" data-still-src="../../../../assets/concept-animations/continual-delayed-feedback-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="At t1 A is predicted 0 and its label is pending. At t2 B has label 1 and updates the constant predictor to 1. At t3 A has label 1; its stored prediction 0 is wrong, even though the current model predicts 1.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-delayed-feedback-still.svg).*

A toy predictor emits the most recently observed label, initially 0. At time 1, A arrives and the predictor emits 0. At time 2, B arrives, predicts 0, receives label 1, is scored and updates the model to 1. At time 3, A's label 1 arrives. The stored prediction is still 0 and is incorrect; re-running the current model would give 1. The moving blue token represents a saved prediction record, not an updating model output. Score A before updating on A; do not replace the record with the later prediction. In a real stream, unmatched or missing labels require an explicit policy and reporting of the evaluated subset.

### Cumulative versus recent-window accuracy

Let $z_t\in\{0,1\}$ be the correctness of the original pre-update prediction at step $t$, with immediate feedback here. The cumulative and sliding-window estimates are

$$
A_t=\frac{\sum_{i=1}^{t}z_i}{t},\qquad
W_t=\frac{\sum_{i=\max(1,t-w+1)}^t z_i}{\min(w,t)}.
$$

A window emphasizes recent observations; fading factors instead use decreasing weights for older scores.[^prequential-order]

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-window-accuracy-still.svg" data-motion-src="../../../../assets/concept-animations/continual-window-accuracy-motion.svg" data-still-src="../../../../assets/concept-animations/continual-window-accuracy-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Eight pre-update correctness values are 1,1,1,1,0,0,0,0. A window of three moves along the observed scores while cumulative accuracy uses all observed scores. At step 8 the scores are 50% and 0%.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-window-accuracy-still.svg).*

The eight constructed correctness values are $(1,1,1,1,0,0,0,0)$. The dashed box keeps the latest three observations (or all available observations before step 3). At steps 5, 6, 7 and 8 the cumulative scores are $4/5,4/6,4/7,4/8$, whereas the recent scores are $2/3,1/3,0/3,0/3$. The plot changes only at score arrivals; horizontal segments hold the previous estimate, not interpolated measurements. A short window reacts quickly but may be noisy; a cumulative score has longer memory. A performance drop alone does not identify concept drift. Report the window length, early-window convention, and (for delayed labels) whether the window is indexed by prediction time or feedback time.

### Fading factors retain decaying evidence

A normalized fading-factor estimate gives earlier correctness observations geometrically decreasing weight. This is the accuracy counterpart of a fading prequential error estimator.[^prequential-order] For $0<\lambda\le 1$, initialize $S_0=Z_0=0$, and update

$$
S_t=\lambda S_{t-1}+z_t,\quad Z_t=\lambda Z_{t-1}+1,\quad
A_t^{(\lambda)}=\frac{S_t}{Z_t}
=\frac{\sum_{i=1}^t \lambda^{t-i}z_i}{\sum_{i=1}^t \lambda^{t-i}}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-fading-accuracy-still.svg" data-motion-src="../../../../assets/concept-animations/continual-fading-accuracy-motion.svg" data-still-src="../../../../assets/concept-animations/continual-fading-accuracy-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Five correctness observations 1, 1, 1, 0, 0. Each new observation halves all preceding weights and adds unit weight. Final cumulative accuracy is 60%, normalized fading accuracy is 7/31 (22.6%).">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-fading-accuracy-still.svg).*

The bar above each observation represents its unnormalized weight, not its accuracy; blue and orange encode correct (1) and incorrect (0). At step 5 with $\lambda=0.5$, the weights are $1/16,1/8,1/4,1/2,1$, so $S_5=7/16$ and $Z_5=31/16$. The fading estimate is $7/31$ (about 22.6%), versus cumulative accuracy $3/5$ (60%). Unlike the sliding window, no previous observation receives exactly zero mathematical weight for $\lambda>0$. Two scalar accumulators suffice, and $\lambda=1$ recovers the cumulative mean. Normalization by $Z_t$ matters during startup; dividing by a steady-state denominator instead would bias early estimates. A smaller factor emphasizes recent feedback but does not establish why performance changed. Here time is indexed by scored observations, not wall-clock time.

### Incomplete label coverage changes the evaluation denominator

For a fixed cohort of $N>0$ one-shot predictions, suppose $m$ distinct predictions have matched labels by the evaluation cutoff and $c$ of these are correct. The observed accuracy is $c/m$ when $m>0$, and label coverage is $m/N$. Without assumptions about the missing labels, the actual finite-cohort accuracy lies within

$$
\frac{c}{N}\le A_{\mathrm{all}}\le\frac{c+N-m}{N}.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-label-coverage-still.svg" data-motion-src="../../../../assets/concept-animations/continual-label-coverage-motion.svg" data-still-src="../../../../assets/concept-animations/continual-label-coverage-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Six predictions are fixed; labels arrive for x1, x2, x5, x3, yielding correctness 1, 1, 1, 0. Coverage is 4/6 and observed accuracy 3/4. The full accuracy is bounded by 3/6 and 5/6; in the constructed example it is 3/6.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-label-coverage-still.svg).*

The boxes show correctness only after each matched label arrives, not the class labels themselves. When four of six predictions have labels and three are correct, the conditional observed score is 75%, but coverage is only 66.7%; the two pending labels allow an overall accuracy between 50% and 83.3%. In this constructed example both pending predictions are wrong, so the hidden full-cohort score is 50%. It is not observable at the cutoff and is shown only to illustrate the risk of selective feedback. The interval is a deterministic identification bound, not a confidence interval or a guarantee about future predictions. Reporting coverage and a common cutoff makes comparisons clearer; if feedback arrival depends on prediction difficulty, the observed subset need not be representative. Delayed verification protocols must specify which prediction is being evaluated.[^delayed-feedback]

### Prediction-time and feedback-time windows can disagree

With delayed verification, the order in which predictions are made need not match the order in which they are scored. Sliding-window estimators and delayed-label protocols therefore require an explicit ordering rule.[^prequential-order][^delayed-feedback] Consider four fixed predictions A, B, C and D with eventual correctness $(1,1,0,0)$. Feedback arrives in order B, D, A, C.

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-feedback-window-order-still.svg" data-motion-src="../../../../assets/concept-animations/continual-feedback-window-order-motion.svg" data-still-src="../../../../assets/concept-animations/continual-feedback-window-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A, B, C, D are predicted in that order. Feedback arrives B, D, A, C. The last two predictions C and D are both wrong; the last two feedback arrivals A and C yield one correct prediction out of two.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-feedback-window-order-still.svg).*

At a cutoff where all four labels have arrived, the last two predictions by prediction time are C and D, giving $0/2=0\%$. The last two scored feedback arrivals are A and C, giving $1/2=50\%$. Both calculations use the same original predictions; only the ordering differs. Moving markers depict the arrival and matching of feedback, and the outlined windows select the last two positions in each ordering. This is an event-order example, not elapsed-time measurement. Before all labels arrive, a prediction-time window may contain unscored entries: specify coverage, the denominator, and whether late labels revise earlier estimates. A feedback-time window instead answers a question about recently received evidence, which may describe older predictions.

### Pair model comparisons on common scored examples

When models have missing predictions, unmatched records, or different evaluation availability, their separately reported accuracies may describe different subsets. For a fixed cutoff, let $S_A$ and $S_B$ denote the IDs with valid scores for each model under the same evaluation protocol, and let $z_{M,i}$ denote correctness. On the shared subset $S=S_A\cap S_B$, the paired accuracy difference is

$$
\Delta_{B-A}=\frac{1}{|S|}\sum_{i\in S}(z_{B,i}-z_{A,i}),\qquad |S|>0.
$$

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../../assets/concept-animations/continual-paired-cohort-still.svg" data-motion-src="../../../../assets/concept-animations/continual-paired-cohort-motion.svg" data-still-src="../../../../assets/concept-animations/continual-paired-cohort-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Model A scores 1,1,1,0 on x1 to x4; B scores 1,1,0 on x3 to x5. Separate scores are 75% and 66.7%. Common IDs x3 and x4 give A 50% and B 100%.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../../assets/concept-animations/continual-paired-cohort-still.svg).*

The dashed columns lack a score for at least one model; a dash inside a cell means unavailable, not incorrect. A's own score is $3/4=75\%$ and B's is $2/3\approx66.7\%$. On the two common IDs, A scores $1/2$ and B scores $2/2$, so the paired difference is +50 percentage points. The ranking reverses without changing any prediction. This is a constructed comparison, not a significance test or an estimate for the full five-example cohort. Report both original coverage rates and the common subset size; intersection-based comparison may itself be biased when availability is selective. If $S$ is empty the paired score is undefined. If abstentions are part of the task, score them according to the declared protocol rather than silently dropping them.

## Practical issues

Benchmarks often use permuted or split versions of standard datasets, and small differences in the protocol can change the ranking of methods. Good practice reports the scenario, the memory budget and the number of tasks, and it compares against simple baselines such as fine-tuning with a replay buffer.

## Connections

The metrics follow the standards of [supervised evaluation](../../supervised/evaluation-and-validation/index.md), extended to sequences of tasks. Scenarios that change the input distribution are the continual version of [domain adaptation](../../transfer/domain-adaptation/index.md).

## Applications

Comparing continual learning methods before deployment, choosing a memory budget for a production system, and designing a benchmark for a new domain such as medical imaging or robotics.

## Open questions

Standard benchmarks may not reflect the streams of data found in practice, where tasks are unlabelled and their boundaries are unknown. Metrics for plasticity, the ability to keep learning, are less developed than those for forgetting.

## References

### Seminal papers

- Van de Ven & Tolias (2019), "Three scenarios for continual learning", [arXiv:1904.07734](https://arxiv.org/abs/1904.07734) — Defines the task-, domain- and class-incremental scenarios and compares methods within each.
- Kemker, McClure, Abitino, Hayes & Kanan (2018), "Measuring catastrophic forgetting in neural networks", AAAI, [arXiv:1708.02072](https://arxiv.org/abs/1708.02072) — Proposes systematic measurements of forgetting across architectures and methods.
- Chaudhry, Dokania, Ajanthan & Torr (2018), "Riemannian walk for incremental learning: understanding forgetting and intransigence", ECCV, [arXiv:1801.10112](https://arxiv.org/abs/1801.10112) — Defines forgetting and intransigence as separate measures and studies their trade-off.
- Lopez-Paz & Ranzato (2017), "Gradient episodic memory for continual learning", NeurIPS, [arXiv:1706.08840](https://arxiv.org/abs/1706.08840) — Introduces backward and forward transfer metrics for sequences of tasks.

- Van de Ven, Tuytelaars & Tolias (2022). Three types of incremental learning. *Nature Machine Intelligence*. https://www.nature.com/articles/s42256-022-00568-3 — Formalizes the prediction mappings and context identity assumptions for incremental learning.
- Gama, Sebastião & Rodrigues (2013). On evaluating stream learning algorithms. *Machine Learning*. https://link.springer.com/article/10.1007/s10994-012-5320-9 — Develops prequential evaluation and time-sensitive error estimation for evolving predictive models.

- Grzenda, Gomes & Bifet (2020). Delayed labelling evaluation for data streams. *Data Mining and Knowledge Discovery*. https://link.springer.com/article/10.1007/s10618-019-00654-y — Examines verification latency and distinguishes continuous re-evaluation from initial predictions.

### Surveys and textbooks

- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — Survey that proposes a common evaluation protocol for continual classification.

### Lectures and videos

No further entries for this page.

### Articles and documentation

No further entries for this page.

## Further reading

- Hsu, Liu, Ramasamy & Kira (2018), "Re-evaluating continual learning scenarios: a categorization and case for strong baselines", NeurIPS continual learning workshop. https://arxiv.org/abs/1810.12488 — Categorises continual learning scenarios and argues for simple baselines that are hard to beat.

[^fwt]: Lopez-Paz & Ranzato (2017), [Gradient Episodic Memory for Continual Learning](https://arxiv.org/abs/1706.08840), equations 2–4. — Defines transfer using the accuracy matrix and random initialization baseline.
[^peak]: Chaudhry et al. (2018), [Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112), equation 3. — Defines historical peak forgetting separately from diagonal based backward transfer.
[^intransigence]: Chaudhry et al. (2018), [Riemannian Walk for Incremental Learning](https://arxiv.org/abs/1801.10112), equation 4. — Defines the new-task shortfall relative to a joint-training reference.

[^domain-shift]: Van de Ven, Tuytelaars & Tolias (2022), [Three types of incremental learning](https://www.nature.com/articles/s42256-022-00568-3), Table 1. — Distinguishes prediction mappings and context identity at evaluation time.
[^prequential-order]: Gama, Sebastião & Rodrigues (2013), [On evaluating stream learning algorithms](https://link.springer.com/article/10.1007/s10994-012-5320-9). — Discusses predictive sequential evaluation and forgetting mechanisms for stream error estimation.

[^delayed-feedback]: Grzenda, Gomes & Bifet (2020), [Delayed labelling evaluation for data streams](https://link.springer.com/article/10.1007/s10618-019-00654-y). — Defines evaluation protocols for streams with delayed verification.
