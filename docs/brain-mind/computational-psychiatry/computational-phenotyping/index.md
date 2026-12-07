---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/decision-reward
- theory/paradigms/reinforcement-learning
tags:
- computational psychiatry
- reinforcement learning
- Bayesian inference
aliases:
  - 計算表型分析
  - 階層式貝氏強化學習模型
  - hBayesDM
  - Computational phenotyping
  - Hierarchical Bayesian reinforcement learning
---

# Computational phenotyping with hierarchical Bayesian RL models (Ahn, Haines & Zhang, 2017)

Computational phenotyping fits a computational model to each person's choices in a task, then uses the fitted parameters as numerical summaries of how that person learns or decides. Hierarchical Bayesian fitting estimates those parameters for all people at once. This page covers the method as packaged in hBayesDM (Ahn et al., 2017).

This page is part of [Computational Psychiatry](../index.md). It is a research method. The parameters it produces are not diagnoses.

## Overview

A behavioural task gives each person a sequence of choices and outcomes. Standard summaries, such as overall accuracy or average choice rate, mix together several processes. Two people with the same accuracy may differ in how fast they learn from outcomes, how much they explore, or how strongly losses change their choices. A model with a few parameters tries to separate these processes, and the fitted values become candidate measures of individual differences.

## Problem

Fitting a model to one person at a time is simple, but it works poorly when each person contributes few trials. The estimates are noisy and can take implausible values. Psychiatric samples are often small. 

## Core idea

Each person's choices are described by a model with a few free parameters, such as a learning rate and a choice-sensitivity parameter. Hierarchical Bayesian fitting assumes that individual parameters come from a shared group distribution. It estimates the individual parameters and the group distribution together, so each person's estimate is informed by everyone else's data. People with little data are pulled toward the group, and the group distribution itself is learned from the sample. Ahn et al. (2017) describe hBayesDM, an R package that applies hierarchical Bayesian modelling to a set of decision-making tasks, so that researchers do not have to write the fitting code themselves.

## Equation or algorithm

A common example is a delta-rule reinforcement learning model for a two-choice task. The value of the chosen option is updated by the prediction error:

\(\delta_t = r_t - Q_t(a)\), and \(Q_{t+1}(a) = Q_t(a) + \alpha\,\delta_t\)

Choices are made with a softmax rule, where \(\beta\) controls how strongly the higher-value option is preferred:

\(P(a_t = a) = \dfrac{\exp(\beta\,Q_t(a))}{\sum_b \exp(\beta\,Q_t(b))}\)

The procedure for fitting such a model hierarchically is:

1. Choose a task and one or more candidate models from theory.
2. Write the likelihood, the probability of each observed choice given the model and its parameters.
3. Place each person's parameters on a transformed scale, for example \(\alpha_i = \Phi(\mu_\alpha + \sigma_\alpha z_i)\) with \(z_i \sim \mathcal{N}(0,1)\), where \(\Phi\) is the standard normal distribution function, and give the group-level parameters \(\mu\) and \(\sigma\) their own priors.
4. Estimate the individual and group parameters together with Bayesian sampling.
5. Compare candidate models, and report the parameter estimates with their uncertainty.

Step 3 is a general form, not a formula from one paper. Empirical priors, which are set from data, are one way to choose the group-level priors (Gershman, 2016).


### Teaching animation: Partial pooling

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="Teaching animation: Partial pooling">
<img data-source-asset-urls src="../../../assets/concept-animations/phenotyping-partial-pooling-still.svg" data-motion-src="../../../assets/concept-animations/phenotyping-partial-pooling-motion.svg" data-still-src="../../../assets/concept-animations/phenotyping-partial-pooling-still.svg" width="640" alt="Two likelihoods share mean two but differ in standard error; the group prior moves their means to 0.4 and 1.6.">
</div>

[Static preview](../../../assets/concept-animations/phenotyping-partial-pooling-still.svg)

Consider a conjugate Gaussian example on an unbounded parameter scale, conditional on a fixed group prior with mean 0 and variance 1. Both individual likelihoods have mean 2, with standard errors 2 and 0.5. Grey dashed intervals show likelihood centres plus or minus one standard deviation. As prior precision is introduced, the coloured intervals and centres move toward the conditional posterior: the final means are 2/(1 + SE²), or 0.4 and 1.6, and the standard deviations are SE/sqrt(1 + SE²), approximately 0.894 and 0.447. The animation interpolates between calculated stages; final coloured intervals show one posterior standard deviation on either side of the mean, not 95% intervals. The less precise likelihood is pulled further toward the group mean. This illustrates partial pooling in the hierarchical models described by Ahn et al. (2017), not a fitted hBayesDM model; group hyperparameters are not estimated here.

On the MkDocs site, use **Play/Pause** (Enter or Space when focused); reduced-motion preferences keep the still image. Focus the diagram region to scroll horizontally on narrow screens. GitHub readers can open the static preview above. Original illustration licensed **CC BY-SA 4.0**.

### Teaching animation: Learning rate and choice sensitivity

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="Teaching animation: Learning rate and choice sensitivity">
<img data-source-asset-urls src="../../../assets/concept-animations/phenotyping-alpha-beta-tradeoff-still.svg" data-motion-src="../../../assets/concept-animations/phenotyping-alpha-beta-tradeoff-motion.svg" data-still-src="../../../assets/concept-animations/phenotyping-alpha-beta-tradeoff-still.svg" width="640" alt="Different learning rates give distinct values but compensating inverse temperatures give the same next-choice probability after one reward.">
</div>

[Static preview](../../../assets/concept-animations/phenotyping-alpha-beta-tradeoff-still.svg)

Start both action values at zero and condition on observing action A and reward 1 three times, with B remaining at zero. The solid blue curve uses learning rate 0.2 and inverse temperature 5; the dashed teal curve uses learning rate 0.5 and inverse temperature 2. After one reward their A values differ (0.2 and 0.5), but softmax logits relative to B both equal 1, giving a next-choice probability of approximately 0.731. After two rewards the values are 0.36 and 0.75, logits 1.8 and 1.5, and probabilities approximately 0.858 and 0.818. Curves connect discrete updates for readability; the reveal does not represent continuous learning between trials. This shows ambiguity of one conditional choice probability, not global non-identifiability. Longer informative histories may help distinguish parameters but do not guarantee recovery. Wilson and Collins (2019) recommend simulating and fitting synthetic data to check parameter recovery. All numbers in both examples are constructed, not observed behaviour or clinical measurements.

On the MkDocs site, use **Play/Pause** (Enter or Space when focused); reduced-motion preferences keep the still image. Focus the diagram region to scroll horizontally on narrow screens. GitHub readers can open the static preview above. Original illustration licensed **CC BY-SA 4.0**.

## Results

Ahn et al. (2017) present hBayesDM as a tool for fitting these models across decision-making tasks. This page does not quote benchmark results from the paper, because the claims it makes concern the package's usability rather than a measured effect.

## Limitations

- **Model dependence.** A parameter means what the model says it means. A different model of the same behaviour can give different parameter values. Wilson and Collins (2019) emphasise that models must be used with care if they are to yield meaningful insights.
- **Shrinkage.** Pulling individual estimates toward the group mean stabilises them when data are sparse, but it can also blur real differences between people. The degree of shrinkage depends on the prior, so the choice of prior matters.
- **Task specificity.** Parameters are measured within a task. A parameter may capture a strategy that is specific to that task rather than a stable trait.
- **Validity.** Showing that a model fits behaviour does not show that its parameters are the mechanisms behind symptoms.

## Connections

- **Reinforcement learning**: the delta rule and softmax choice rule are the standard models in [Reinforcement Learning](../../../theory/paradigms/reinforcement-learning/index.md). The prediction error in the update is the same quantity as in the dopamine account of [Dopamine Reward Prediction Error](../../neuroscience/dopamine-reward-prediction-error/index.md).
- **Controllers**: when a task separates habitual and planned choice, phenotyping can estimate how much each controller is used. See [Model-Based vs Model-Free Control](../../decision-reward/model-based-vs-model-free/index.md) and [Decision Making, Dopamine & Reward](../../decision-reward/index.md).
- **Bayesian inference**: hierarchical fitting applies the probabilistic methods covered in [Probabilistic Methods](../../../theory/paradigms/probabilistic/index.md) to the model's parameters.
- **Neuroimaging**: trial-by-trial latent variables are used as regressors in model-based fMRI. See [Neuroimaging & Recording Methods](../../neuroimaging-methods/index.md).

## Applications

- **Group comparison**: researchers compare learning and decision parameters between clinical and comparison samples to test whether they differ.
- **Model-based imaging**: prediction errors estimated from the fitted model are correlated with brain activity on each trial.

## Open questions

- **Stability.** Do fitted parameters stay consistent across sessions, and do they predict symptoms or treatment response?
- **Model choice.** Which candidate model is right for a given condition, and how far do conclusions depend on that choice?
- **Small samples.** How much do conclusions change with the choice of group-level priors when data are limited?

## References

### Seminal papers

- Ahn, W.-Y., Haines, N. & Zhang, L. (2017). Revealing Neurocomputational Mechanisms of Reinforcement Learning and Decision-Making With the hBayesDM Package. *Computational Psychiatry*, 1, 24. https://doi.org/10.1162/cpsy_a_00002 — Introduces hBayesDM, an R package for hierarchical Bayesian modelling of decision-making tasks.
- Gershman, S. J. (2016). Empirical priors for reinforcement learning models. *Journal of Mathematical Psychology*, 71, 1–6. https://doi.org/10.1016/j.jmp.2016.01.006 — Introduces empirical priors for reinforcement learning models, which are set from data.

### Surveys and textbooks

- Wilson, R. C. & Collins, A. G. (2019). Ten simple rules for the computational modeling of behavioral data. *eLife*, 8, e49547. https://doi.org/10.7554/eLife.49547 — A beginner-friendly guide to relating computational models to behavioural data, set out as ten rules for meaningful conclusions.
- Maia, T. V. & Frank, M. J. (2011). From reinforcement learning models to psychiatric and neurological disorders. *Nature Neuroscience*, 14(2), 154–162. https://doi.org/10.1038/nn.2723 — Reviews how reinforcement learning models describe behaviour in psychiatric and neurological disorders.
- Huys, Q. J. M., Maia, T. V. & Frank, M. J. (2016). Computational psychiatry as a bridge from neuroscience to clinical applications. *Nature Neuroscience*, 19(3), 404–413. https://doi.org/10.1038/nn.4238 — Separates data-driven from theory-driven approaches to computational psychiatry and reviews their clinical applications.
