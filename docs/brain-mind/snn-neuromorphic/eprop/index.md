---
status: complete
last_reviewed: 2026-10-28
related:
- theory/models/rnn
tags:
- neuromorphic
- spiking neural networks
- learning rules
aliases:
  - e-prop
  - eligibility propagation
---

# Online learning with local updates: e-prop (Bellec et al., 2020)

Learning uses local eligibility traces and a learning signal, instead of backpropagation through time. This makes it possible to train recurrent spiking networks online, updating weights as the input arrives, with information that is available at each synapse.

This page is part of [Spiking Neural Networks & Neuromorphic Computing](../index.md). It covers one learning rule in detail.

## Overview

Training a recurrent network with backpropagation through time (BPTT) means storing the whole history of activity and then running the error backwards through it. That is practical on a computer, but it does not match what a synapse can know locally, and it is hard to run on energy-efficient neuromorphic hardware. e-prop is a learning rule that keeps only a short trace at each synapse and a learning signal at each neuron, and applies updates as it goes.

## Key concepts

- **Eligibility trace**: a per-synapse quantity that records, forward in time, how much a synapse's recent activity could have contributed to the neuron's output.
- **Learning signal**: a per-neuron error signal that reaches the neuron from outside the local circuit, such as a target or a reward.
- **Online learning**: updating the weights while the input is still arriving, rather than after a whole sequence.
- **Spiking neuron**: a neuron that communicates through discrete spikes, and whose state is typically a membrane potential.

## Problem

Backpropagation through time needs the whole history and is hard to reconcile with biology. Can recurrent spiking networks learn online with information that is available locally? The question is practical for neuromorphic hardware and also a model of how brains might learn.

## Core idea

Approximate the gradient with an eligibility trace for each synapse, which is computed forward in time. Combine it with a learning signal that reaches each neuron from outside. Updates can then happen at every time step. The authors show that this combination approximates the gradient that BPTT would compute, with some terms dropped.

## Equation or algorithm

Use a gradient-descent convention: learning signals have loss-derivative sign, so the sum is an approximate gradient, not the learning-rate-scaled weight update,

\[
\begin{aligned}
\widehat g_{ji} &= \sum_t L_j(t)\, e_{ji}(t), \\
\Delta W_{ji} &= -\eta\,\widehat g_{ji},\qquad \eta>0.
\end{aligned}
\]

where \(L_j(t)\) is the learning signal for neuron j and \(e_{ji}(t)\) is the eligibility trace of the synapse from neuron i to neuron j. The trace is updated at each time step from local quantities, so the rule needs no stored history.

## Animated walkthrough: local eligibility meets a learning signal

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/eprop-local-credit-still.svg" data-motion-src="../../../assets/concept-animations/eprop-local-credit-motion.svg" data-still-src="../../../assets/concept-animations/eprop-local-credit-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="A forward-growing eligibility trace combines with delayed positive and negative learning signals to produce local synaptic update contributions" width="640" height="360"></div></div>

Focus the figure with Tab and use Left/Right arrow keys to scroll; operate Play/Pause with Enter or Space.

[Static eligibility-and-learning-signal preview for GitHub and reduced-motion readers](../../../assets/concept-animations/eprop-local-credit-still.svg). In MkDocs, use **Play animation / Pause animation** (Tab, Enter or Space work). The blue curve represents a forward-computed synaptic trace; the orange and purple signals are supplied at the neuron, and their products create the green positive and purple negative gradient contributions. In a deliberately simplified **toy leaky trace** \(e_t=0.7e_{t-1}+x_t\), with \(e_0=0\), \(x_1=x_4=1\) and zero input otherwise, \(e_3=0.49\) and \(e_5=0.9401\). Taking \(L_3=+1.2\) and \(L_5=-0.4\) gives \(L_3e_3=+0.588\), \(L_5e_5=-0.37604\), and a signed sum of approximately \(+0.212\). This is an **illustration, not an experiment or the full e-prop eligibility recurrence**: actual e-prop traces depend on recurrent neuron dynamics and pseudoderivatives, and this page fixes gradient descent, so a positive sum gives a negative weight step. Ideal learning signals yield an eligibility-based gradient factorisation but include indirect future effects that are generally unavailable online; practical e-prop approximates those signals, not exact BPTT. See Bellec et al. (2020) below.

The polyline connects discrete-time samples only, not extra inputs between samples. Signals and gradient products appear only when the sweep reaches time 3 or 5. Each row uses one common scale for positive and negative bars.

*Original instructional motion and GitHub fallback: CC BY-SA 4.0.*

## Animated walkthrough: one learning signal, two synapses

<div class="snn-motion-scroll" tabindex="0" role="region" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto"><div style="width:640px;min-width:640px"><img src="../../../assets/concept-animations/eprop-shared-learning-signal-still.svg" data-motion-src="../../../assets/concept-animations/eprop-shared-learning-signal-motion.svg" data-still-src="../../../assets/concept-animations/eprop-shared-learning-signal-still.svg" data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two local eligibility traces reach different values; a single neuron learning signal branches to both synapses and produces different positive weight steps" width="640" height="360"></div></div>

[Static preview for GitHub and reduced-motion readers](../../../assets/concept-animations/eprop-shared-learning-signal-still.svg). On MkDocs use **Play animation / Pause animation**. Focus the figure with Tab and scroll with Left/Right; operate the playback button with Enter or Space.

The learning signal is indexed by postsynaptic neuron j, whereas eligibility is indexed by both j and the presynaptic input i. To isolate the consequence, consider two incoming synapses A and B and the illustrative scalar recurrence e(t) = 0.5 e(t−1) + x(t), with e(−1) = 0. A receives unit input only at step 0; B receives unit input only at step 2. At step 2 their eligibilities are 0.25 and 1. A shared loss-derivative learning signal L = −0.8 then gives gradient contributions −0.20 and −0.80. With learning rate 0.1, the weight steps are +0.02 and +0.08. Moving markers follow the discrete samples (connecting lines are visual guides); the orange markers carry the same signal to both synapses and the output values appear on arrival. The signal is not a per-synapse gradient by itself. This is a schematic example, not measured data or the full e-prop recurrence; real eligibility depends on neuron dynamics and surrogate derivatives, and practical e-prop approximates the ideal learning signal. See Bellec et al. (2020), Eq. 1 and the synaptic plasticity rules below.

*Original instructional motion and GitHub fallback: CC BY-SA 4.0.*

## Results

The authors report that the online rule performs close to backpropagation through time on the tasks they test, which include the spiking-network tasks described in the paper. The comparison is against BPTT on the same networks, so it measures how much accuracy the approximation costs.

## Limitations

- **An approximation.** The rule drops some gradient terms, so it does not compute the exact gradient, and performance can fall below BPTT on tasks where the dropped terms matter.
- **Chosen tasks.** The reported results cover the tasks the authors chose, so generalisation to other tasks and architectures needs separate testing.
- **Learning signal source.** The rule assumes a learning signal reaches each neuron, and how such a signal is provided in a biological or hardware system is a separate question.

## Connections

- **Surrogate gradients**: a different route to training spiking networks, which uses backpropagation with a smooth stand-in for the spike function. See [Surrogate Gradients](../surrogate-gradients/index.md).
- **Recurrent networks**: the rule is an online alternative to BPTT for recurrent models. The standard recurrent architecture is covered in [Recurrent Neural Networks](../../../theory/models/rnn/index.md).
- **Parent topic**: [Spiking Neural Networks & Neuromorphic Computing](../index.md).

## Applications

- **Neuromorphic hardware**: local updates suit chips that store weights and traces next to the neurons, avoiding the need to store a full history.
- **Models of learning in the brain**: local rules are a candidate for how cortical circuits learn, to be tested against data.

## Open questions

- **How close is the approximation on harder tasks?** The gap to BPTT is shown on the tasks reported, and larger problems may widen it.
- **Where does the learning signal come from?** The rule needs a per-neuron signal, and the biological or hardware source of that signal is still an open design question.
- **Do biological synapses follow the rule?** Testing eligibility-trace learning against synaptic recordings is an open experimental question.

## References

### Seminal papers

- Bellec, G., et al. (2020). A solution to the learning dilemma for recurrent networks of spiking neurons. *Nature Communications*. https://doi.org/10.1038/s41467-020-17236-y — The e-prop learning rule, an online approximation to backpropagation through time for spiking networks.
- Neftci, E. O., Mostafa, H. & Zenke, F. (2019). Surrogate Gradient Learning in Spiking Neural Networks. *IEEE Signal Processing Magazine*. https://doi.org/10.1109/MSP.2019.2931595 — Introduces surrogate gradients, which let spiking networks be trained with backpropagation through time.

### Surveys and textbooks

- Eshraghian, J. K., et al. (2023). Training Spiking Neural Networks Using Lessons From Deep Learning. *Proceedings of the IEEE*. https://doi.org/10.1109/JPROC.2023.3308088 — A tutorial on training spiking networks with deep-learning tools, with the snnTorch examples.
- Roy, K., Jaiswal, A. & Panda, P. (2019). Towards spike-based machine intelligence with neuromorphic computing. *Nature*. https://doi.org/10.1038/s41586-019-1677-2 — A review of spike-based computation and neuromorphic hardware.
- Gerstner, W., Kistler, W. M., Naud, R. & Paninski, L. (2014). *Neuronal Dynamics*. Cambridge University Press. https://neuronaldynamics.epfl.ch/ — Free online textbook on spiking neuron models and networks.
