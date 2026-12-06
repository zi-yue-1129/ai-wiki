---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/cognitive-science
- brain-mind/psychology
tags:
- decision making
aliases:
  - 擴散決策模型
  - Diffusion Decision Model
  - DDM
---

# Diffusion Decision Model

The diffusion decision model (DDM) describes a two-choice decision as noisy evidence accumulating toward one of two boundaries. It explains both the choices people make and how long they take to make them, which is why it is the standard model for response-time data in psychology and neuroscience. It is a method for turning behaviour into mechanism: each parameter corresponds to a distinct cognitive process.

This page is part of [Decision Making, Dopamine & Reward](../index.md). The parent page gives the overview; this page covers the model itself.

## Overview

Two-choice tasks produce two kinds of data: the proportion of correct answers and the distribution of response times. A model that only predicts accuracy cannot tell apart a person who is careful from one who has good information. The DDM fits both, and separates the causes of a change in behaviour into parts that can be tested.

## Key concepts

- **Drift rate**: the average rate at which evidence accumulates toward the correct option. A clearer stimulus gives a larger drift rate.
- **Boundary separation**: the distance between the two decision boundaries. Wider boundaries mean more evidence is needed before responding, which is slower and more accurate.
- **Starting point**: where accumulation begins between the boundaries. A starting point closer to one boundary is a bias toward that option.
- **Non-decision time**: the time taken by processes outside the decision itself, such as perceiving the stimulus and moving the hand.
- **Noise**: random fluctuation in the evidence, which makes the same stimulus lead to different decision times and occasional errors.

## Problem

Standard choice models predict which option a person picks but say little about timing. Two people with the same accuracy can differ in speed for very different reasons: one may be more cautious, another may be processing the stimulus more slowly. Ratcliff and McKoon (2008) present the diffusion model as a theory that predicts both accuracy and the full distribution of response times for two-choice tasks, and that ties each part of the data to a separate parameter.

## How it works

Let evidence x start at a point z between boundaries at 0 and a. In standard notation, x changes as

dx = v dt + s dW

where v is the drift rate, s the scale of the noise, and dW a small increment of a Wiener process. The decision is made when x first reaches 0 or a. The response time is the time to reach a boundary plus the non-decision time. Choice and response time together then determine the predicted data, and fitting the parameters to the observed distribution of response times is what separates the components.

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" role="region" tabindex="0" aria-label="Scrollable teaching illustration">
<div style="width:640px;min-width:640px"><img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" width="640" height="360" src="../../../assets/concept-animations/ddm-first-passage-still.svg" data-motion-src="../../../assets/concept-animations/ddm-first-passage-motion.svg" data-still-src="../../../assets/concept-animations/ddm-first-passage-still.svg" alt="Illustrative evidence path: narrow thresholds are reached at step seven, wide thresholds at step fifteen." loading="lazy">
</div></div>

*Original continuous teaching animation (CC BY-SA 4.0).* The same **constructed** evidence trace is revealed against two symmetric boundary pairs, ±0.40 (teal) and ±0.78 (purple). Its first sampled upper crossing occurs at steps 7 and 15, respectively. The timeline uses **arbitrary sample steps**, not seconds; it is **not a sampled Wiener-process simulation, a fitted participant trajectory, or a prediction of aggregate accuracy**. A single path illustrates first passage, not the statistical speed–accuracy trade-off; that requires a distribution of noisy paths. On the MkDocs site use **Play/Pause animation** (Tab then Enter or Space); a static fallback is available for GitHub and reduced-motion settings. The model and its link to response-time distributions are reviewed by [Ratcliff and McKoon (2008)](https://doi.org/10.1162/neco.2008.12-06-420).

The curve is an unstopped counterfactual reference shared by the two boundary settings: each actual decision process would stop at its own first passage, not continue after deciding. The line segments only join constructed samples. “Sample 7” and “sample 15” mean first sampled exceedances; interpolating the drawn segments gives earlier continuous crossings and is not an exact Wiener first-passage calculation. Symmetric bounds here are the centered-coordinate counterpart of the 0 and a convention above. Non-decision time is omitted; it would be added to decision time. The loop resets the demonstration. [GitHub static preview](../../../assets/concept-animations/ddm-first-passage-still.svg).

The model's form is a continuous version of sequential sampling, in which evidence is gathered one sample at a time until a threshold is reached. Its continuous form makes the predicted distributions of response times analytical, which is why it can be fitted to large datasets.

### Drift and absorbing probability mass

<div class="concept-motion-scroll" tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Scrollable probability mass illustration">
  <img data-source-asset-urls src="../../../assets/concept-animations/ddm-drift-absorption-still.svg" data-motion-src="../../../assets/concept-animations/ddm-drift-absorption-motion.svg" data-still-src="../../../assets/concept-animations/ddm-drift-absorption-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two absorbing random walks: with upward-step probability 0.5 both boundary-hit probabilities coincide; with 0.75 upper hits accumulate more rapidly and undecided mass declines.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on MkDocs (Tab, then Enter or Space); reduced motion and GitHub use the [static preview](../../../assets/concept-animations/ddm-drift-absorption-still.svg).*

Unlike the single constructed trajectory above, this example follows the **exact probability mass of a toy discrete random walk**. Start at zero with absorbing boundaries at −2 and +2. Each independent step is +1 with probability p and −1 otherwise. In every pair of steps, a still-undecided path hits the upper bound with probability p², hits the lower bound with probability (1−p)², or returns to zero with probability q = 2p(1−p). After k pairs the surviving mass is qᵏ, while the cumulative upper and lower hit masses are p²(1−qᵏ)/(1−q) and (1−p)²(1−qᵏ)/(1−q). They sum with the surviving mass to one.

After eight steps, p = 0.5 gives upper/lower/undecided masses 0.46875 / 0.46875 / 0.0625; the two boundary curves coincide (the dashed orange curve lies on the teal curve). With p = 0.75 they are approximately 0.8822 / 0.0980 / 0.0198. If the upper bound is designated correct, a positive step bias favours correct choices in this particular example. Only the markers at even steps are exact; the connecting lines and reveal are visual interpolation, not extra probability updates. This discrete model changes both step mean and variance as p changes, so it is **not an isolated constant-noise DDM drift manipulation**, a Wiener-process simulation, or measured participant data. Ratcliff and McKoon (2008), already in References, discuss drift and the distribution of decision times.

### Fixed nondecision time shifts response times

<div class="concept-motion-scroll" tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Scrollable response-time shift illustration">
  <img data-source-asset-urls src="../../../assets/concept-animations/ddm-nondecision-shift-still.svg" data-motion-src="../../../assets/concept-animations/ddm-nondecision-shift-motion.svg" data-still-src="../../../assets/concept-animations/ddm-nondecision-shift-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A constructed decision-time probability mass distribution at times one through five shifts two units right without changing bar heights; the dashed decision-time distribution remains as a reference.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on MkDocs (Tab, then Enter or Space); reduced motion and GitHub use the [static preview](../../../assets/concept-animations/ddm-nondecision-shift-still.svg).*

The supplied decision-time probability masses at times 1 through 5 are 0.10, 0.35, 0.30, 0.15 and 0.10. Add a fixed nondecision time of two arbitrary units to every trial: the response-time masses occur at times 3 through 7 with exactly the same heights. Mean time shifts from 2.8 to 4.8; variance and choices do not change. The dashed outlines retain the unshifted distribution, and moving teal bars show the translation. The intermediate positions merely illustrate applying a delay, not a time-evolving distribution within a trial. These are fabricated masses, not measured reaction times or a fitted DDM distribution. In a full DDM, nondecision time may vary across trials, in which case its distribution also affects the shape of response times (Ratcliff and McKoon, 2008).

## Evidence and what the parameters explain

Ratcliff and McKoon (2008) review the model's theory and the data it was fitted to. The central point is that each experimental manipulation maps onto a parameter, so the model can say *what* changed:

- **Stimulus difficulty** is best described as a change in drift rate: harder stimuli give less information per unit time.
- **Speed-accuracy instructions** are best described as a change in boundary separation: asking for speed narrows the boundaries, which shortens responses and raises errors without changing the quality of information.
- **Response bias**, such as unequal frequencies of the two options, is best described as a shift in the starting point or the drift.

Because the model makes precise predictions for the whole response-time distribution, not just the mean, it can be rejected by data. This is what separates it from descriptive accounts of response times.

## Results

The model is evaluated by fitting it to two-choice data and comparing its predicted accuracy and response-time distributions with those observed. The sources cited here support the qualitative pattern above: parameters move in the directions described when difficulty, instructions or bias change. This page does not quote numerical fits, since none are given in the sources read for it.

## Neural correspondence

The model describes behaviour, and its parameters are not directly neural quantities. Accumulation-to-bound ideas were motivated in large part by recordings from parietal cortex in monkeys performing motion discrimination, where firing rates rise toward a level before a choice. Gold and Shadlen (2007) review this line of work, which is the main reason the model is considered a candidate neural mechanism. Whether the fitted parameters map onto specific neurons is still an open research question.

## Limitations

- **Two options.** The basic model is built for two-choice tasks. Extensions to many options exist, but they are not the same model.
- **Fixed boundaries.** The basic model assumes the boundaries do not move during a trial. Some tasks suggest the boundary changes over time or with reward, which the basic model does not capture.
- **Parameters are summaries.** Fitted parameters are useful summaries of behaviour, but the step from them to specific neural populations has not been established.

## Connections

- **Decision making and reward**: the diffusion model covers evidence; learned values are a separate input. The parent page [Decision Making, Dopamine & Reward](../index.md) discusses how value can bias the starting point.
- **Model-based and model-free control**: a different question, about which controller chooses. See [Model-Based vs Model-Free Control](../model-based-vs-model-free/index.md).
- **Psychology**: the model is used in clinical and developmental research to compare groups by parameter rather than by accuracy alone. See [Psychology & AI](../../psychology/index.md).
- **Predictive coding**: accumulating evidence is one way a system could reach a decision from prediction errors. See [Predictive Coding & Free Energy](../../predictive-coding/index.md).

## Applications

- **Clinical and cognitive research**: comparing parameters between groups, such as older and younger adults, can separate slower processing from more cautious decision thresholds.
- **Human-AI interaction**: a possible use is modelling how quickly and accurately people respond to AI suggestions, to inform interfaces that avoid over-reliance. This is a proposed use, not a result from the sources cited here.

## Open questions

- **Are the parameters neural?** The fitted parameters are useful summaries, but their link to specific cortical populations is not settled.
- **How general is the model?** It was developed for two-choice tasks; extending it to many options and to value-based choice is an active area.
- **Is the boundary fixed?** Some tasks suggest the boundary changes over time or with reward, which the basic model does not capture.

## References

### Seminal papers

- Ratcliff, R. & McKoon, G. (2008). The Diffusion Decision Model: Theory and Data for Two-Choice Decision Tasks. *Neural Computation*. https://doi.org/10.1162/neco.2008.12-06-420 — Reviews the diffusion model's theory and the data it is fitted to, and explains how its parameters separate the effects of difficulty, speed-accuracy instructions and bias.
- Ratcliff, R. (1978). A theory of memory retrieval. *Psychological Review*. https://doi.org/10.1037/0033-295X.85.2.59 — An early diffusion-style account of memory retrieval, from which the decision model was later developed.
- Ratcliff, R. & Smith, P. L. (2004). A comparison of sequential sampling models for two-choice reaction time. *Psychological Review*. https://doi.org/10.1037/0033-295X.111.2.333 — Compares sequential-sampling models of two-choice reaction time, the family that includes the diffusion model.

### Surveys and reviews

- Gold, J. I. & Shadlen, M. N. (2007). The neural basis of decision making. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.neuro.29.051605.113038 — A review of how neurons accumulate evidence toward a decision, the neural background to the diffusion models.
- Dayan, P. & Daw, N. D. (2008). Decision theory, reinforcement learning, and the brain. *Cognitive, Affective, & Behavioral Neuroscience*. https://doi.org/10.3758/CABN.8.4.429 — Reviews how decision theory and reinforcement learning models relate to choice in the brain.
