---
status: complete
last_reviewed: 2026-10-28
related:
  - society/ethics
tags:
  - fairness
  - causal inference
  - counterfactuals
aliases:
  - 反事實公平
  - Counterfactual fairness
---

# Counterfactual fairness

!!! info "Part of Fairness definitions"
    This method page belongs to [Fairness definitions and impossibility results](fairness-definitions.md). It explains the criterion in detail; the parent page compares it with the others.

Counterfactual fairness asks whether a decision would be the same in a world where the individual had belonged to a different demographic group. It uses causal reasoning, so it requires a model of how the protected attribute influences the other variables. Kusner, Loftus, Russell and Silva (2017) introduced it using tools from causal inference.

## Problem

Group criteria compare statistics, and they do not say which features carry the influence of group membership. Simply removing the protected attribute from the inputs does not solve this, because other features can act as proxies for it. The problem is to define fairness for an individual decision, and to separate the effect of the protected attribute from the other causes of the outcome.

## Core idea

Build a causal model that describes how the protected attribute affects other variables. A predictor is counterfactually fair if, given the individual's observed data, its distribution of predictions is the same whether the attribute keeps its actual value or is set to a different value in the causal model. A key lemma of the paper is that a predictor is counterfactually fair if it depends only on variables that are not descendants of the protected attribute in the causal graph. The criterion therefore depends on the causal model as well as on the data.

## Equation

With protected attribute \(A\), the predictor \(\hat{Y}\) is counterfactually fair if, for the actual value \(a\) and a counterfactual value \(a'\),

\[
\Pr\bigl[\hat{Y}_{A \leftarrow a}(U) = y \mid X = x, A = a\bigr] = \Pr\bigl[\hat{Y}_{A \leftarrow a'}(U) = y \mid X = x, A = a\bigr],
\]

where \(U\) denotes the unobserved background variables of the causal model, and \(\hat{Y}_{A \leftarrow a}\) is the prediction in the world where \(A\) is set to \(a\).

### Visual walkthrough

<div role="region" tabindex="0" aria-label="Scrollable concept animation" style="overflow-x:auto;max-width:100%"><div style="width:640px;min-width:640px"><img data-source-asset-urls src="../../assets/concept-animations/counterfactual-fairness-proxy-intervention-still.svg" data-motion-src="../../assets/concept-animations/counterfactual-fairness-proxy-intervention-motion.svg" data-still-src="../../assets/concept-animations/counterfactual-fairness-proxy-intervention-still.svg" width="640" height="360" style="display:block;width:640px;min-width:640px;max-width:none;height:auto" alt="A causal graph holds U at 1 and intervenes on A from 0 to 1. X equals U plus A; its proxy prediction changes from 1 to 2, while the U-only prediction remains 1."></div></div>

Focus the figure area with Tab, then use the Left and Right arrow keys to scroll. MkDocs provides Play/Pause and a reduced-motion fallback.

*Original continuous teaching animation, CC BY-SA 4.0.* Consider a deterministic synthetic structural causal model with protected attribute $A$, background variable $U$, and descendant $X=U+A$. Fix the individual's background value at $U=1$. In the factual world $A=0$, so $X=1$. Intervene to set $A=1$, hold the same $U$ fixed, and recompute $X=2$. The orange signal follows this recomputation into a proxy-only predictor $f(X)=X$, whose output changes from 1 to 2 even though it does not directly use $A$. In contrast, a predictor $g(U)=U$ is unchanged at 1 under either intervention. Intermediate frames show computation order, not additional counterfactual worlds. The numbers are illustrative, not measured model outputs; the U-only predictor is invariant in this assumed causal model, but real background variables may be latent and the graph may be misspecified. The example does not certify fairness under other definitions. [GitHub-readable static overview](../../assets/concept-animations/counterfactual-fairness-proxy-intervention-still.svg).

## Results

Kusner et al. (2017) fit law-school success predictors on a survey by the Law School Admission Council covering 163 schools and 21,790 students, with LSAT, GPA and first-year average as variables. The root-mean-square error of the models is:

| Model | RMSE |
|---|---|
| Full (uses race, sex and all other variables) | 0.873 |
| Unaware (drops the protected attributes) | 0.894 |
| Fair K (counterfactually fair, Level 2) | 0.929 |
| Fair Add (counterfactually fair, Level 3) | 0.918 |

The authors write that "we must sacrifice a small amount of accuracy to ensuring counterfactually fair prediction." The full model is counterfactually unfair for every protected attribute except sex, and the paper attributes the sex result to a very weak causal link between sex and GPA and LSAT, not to the method. The paper also gives three levels of causal assumption: Level 1 uses only observable non-descendants of the attribute, Level 2 posits latent background variables, and Level 3 posits a deterministic model with additive error terms.

## Limitations

- **Causal model.** The criterion needs a causal graph as input. The authors say that counterfactual claims "always require strong assumptions", and that such assumptions are in general unfalsifiable even with interventional data.
- **Unobserved variables.** Counterfactual predictions depend on background variables that are not observed, so they must be inferred from the model.
- **Synthetic evaluation.** The experiments assume that the true model matches the assumed model, so they do not test robustness to misspecification.
- **Level 1 is often impractical.** Few observed variables are typically non-descendants of a protected attribute.
- **Individual, not average, criterion.** A zero average effect can hide opposing individual effects, and it does not guarantee counterfactual fairness.

## References

### Seminal papers

- Kusner, M. J., Loftus, J., Russell, C. & Silva, R. (2017). Counterfactual Fairness. *Advances in Neural Information Processing Systems 30*. https://arxiv.org/abs/1703.06856 — Defines counterfactual fairness and presents it as a framework based on causal inference, with a law-school case study.
- Dwork, C., Hardt, M., Pitassi, T., Reingold, O. & Zemel, R. (2012). Fairness through awareness. *Proceedings of ITCS 2012*, 214–226. https://doi.org/10.1145/2090236.2090255 — The individual-level criterion that counterfactual fairness is often compared with.
- Hardt, M., Price, E. & Srebro, N. (2016). Equality of Opportunity in Supervised Learning. *Advances in Neural Information Processing Systems 29*. https://arxiv.org/abs/1610.02413 — Group-based criteria, against which the causal approach is contrasted.

### Surveys and textbooks

- Mehrabi, N., Morstatter, F., Saxena, N., Lerman, K. & Galstyan, A. (2021). A Survey on Bias and Fairness in Machine Learning. *ACM Computing Surveys*, 54(6), 1–35. https://doi.org/10.1145/3457607 — A survey of sources of bias and of the fairness definitions used to measure it.
- Barocas, S., Hardt, M. & Narayanan, A. (2023). *Fairness and Machine Learning: Limitations and Opportunities*. MIT Press. https://fairmlbook.org/ — Free online textbook covering fairness definitions and their assumptions.
