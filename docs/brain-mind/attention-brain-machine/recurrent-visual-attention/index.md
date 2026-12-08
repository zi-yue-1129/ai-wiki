---
status: complete
last_reviewed: 2026-10-28
related:
- theory/models/transformer
- brain-mind/attention-brain-machine
tags:
- attention
- vision
- reinforcement learning
aliases:
  - 循環視覺注意力
  - Recurrent Models of Visual Attention
  - RAM
---

# Recurrent models of visual attention (Mnih et al., 2014)

The recurrent attention model (RAM) is a network that looks at an image one glimpse at a time. At each step it chooses where to look next, accumulates what it sees in a recurrent memory, and decides what to output. The location choice is not differentiable, so the model is trained with reinforcement learning, which makes it an early example of learned, goal-directed visual attention.

This page is part of [Attention in Brain & Machine](../index.md). It covers one model in detail.

## Overview

Biological vision does not process a whole scene at once. The eyes move, and attention selects a few locations for detailed processing. Mnih et al. asked whether a network could learn this selection itself, given only a classification signal, instead of processing every pixel. The answer was a model that learns where to look for a task.

## Key concepts

- **Glimpse**: a small, high-resolution patch of the image, centred on a chosen location, with lower resolution further from the centre.
- **Location policy**: the part of the network that chooses where to look next.
- **Recurrent core**: a hidden state that accumulates information across glimpses, so the model can integrate what it has seen.
- **Reinforcement learning for location**: the location choice samples a stochastic action, so it is trained with a reward signal rather than backpropagation alone.

## Problem

Processing a full high-resolution image is expensive, and a model that sees everything at once does not choose what matters. Hard attention, which selects a discrete location, cannot be trained by ordinary gradient descent, because sampling a location blocks the gradient. The question was how to train a model that attends to a few locations and still learns the task.

## Core idea

At each step, the network takes a glimpse at its current location, updates a recurrent state, and outputs a location for the next glimpse together with a classification at the end. Location choices are sampled from a distribution, and the model is trained with the REINFORCE policy-gradient method, using the correctness of its final classification as the reward. Other parts of the network are trained with ordinary backpropagation.

## Method

1. Take a low-resolution, wide-field glimpse at the current location, and encode it.
2. Update a recurrent state from the glimpse and the previous state.
3. Sample the next location from a policy that depends on the state.
4. Repeat for a fixed number of glimpses, then output a classification.
5. Train the classifier with backpropagation and the location policy with REINFORCE, using a reward for the final decision.

### Sequential glimpses accumulate evidence

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-glimpse-memory-still.svg" data-motion-src="../../../assets/concept-animations/ram-glimpse-memory-motion.svg" data-still-src="../../../assets/concept-animations/ram-glimpse-memory-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A glimpse moves from a blue circle to an orange triangle; the memory retains the first feature while the second appears, then a decision is made.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). The scene and values are schematic, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/ram-glimpse-memory-still.svg).*

In this schematic, the green window selects the circle first and the triangle second. The dashed path connects the two sampled locations; the movement between them is only a visual transition, not another observation. The first feature remains represented in memory when the second arrives, and the decision follows the second update. Mnih et al. (2014) use a recurrent hidden state and multi-resolution glimpses; the two visible slots here stand for accumulated evidence, not literal storage cells, an actual learned scanpath, or the full multi-resolution sensor.

### Reward changes the sampled location probability

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-policy-credit-still.svg" data-motion-src="../../../assets/concept-animations/ram-policy-credit-motion.svg" data-still-src="../../../assets/concept-animations/ram-policy-credit-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two independent binary-policy updates start at probability 0.5. A reward of one increases the sampled location probability to 0.62; a reward of zero decreases it to 0.38.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). The scene and values are schematic, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/ram-policy-credit-still.svg).*

The location policy uses a score-function gradient rather than differentiating through the sampled image coordinates. To isolate the sign of the update, consider a toy binary policy with probability p = sigmoid(z) of choosing location A. For a sampled A, the derivative of log p with respect to z is 1 − p. With a baseline b = 0.5, initial z = 0, and gradient-ascent step size 2, the logit update is 2(R − b)(1 − p): reward 1 gives z = 0.5 and reward 0 gives z = −0.5. The new probabilities are approximately 0.6225 and 0.3775. Both rows start independently from the same policy. The moving bars interpolate between the initial and final probabilities, not successive training updates. A real RAM policy samples locations from a continuous distribution and learns a baseline; these binary probabilities and the fixed baseline are illustrative. A negative advantage need not identify which individual glimpse caused a wrong decision.

### Multi-resolution glimpse: equal-sized outputs, different fields of view

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-retina-scales-still.svg" data-motion-src="../../../assets/concept-animations/ram-retina-scales-motion.svg" data-still-src="../../../assets/concept-animations/ram-retina-scales-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A central two-by-two crop retains exact pixels; a wider four-by-four crop is reduced to four cells by averaging its quadrants in order.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). All values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/ram-retina-scales-still.svg).*

Both crops share the same center. The blue outline selects the central 2 × 2 pixels; the teal outline covers the 4 × 4 scene. The orange dashed box visits each non-overlapping 2 × 2 block of the larger crop, and its average is written to the corresponding coarse output cell. With dark pixels encoded as 1 and white pixels as 0, the fine output has rows (1, 0) and (0, 1); the coarse output has rows (0.25, 0.75) and (0.75, 0.25). Each output contains four values, so wider context is encoded at lower spatial resolution. The two outputs can be concatenated into eight values. This is an invented grayscale example using block averaging, not the paper's exact resize implementation or experimental data. Mnih et al. (2014), section 4, describe centered square patches of increasing width resized to a common size and concatenated. The sequential block reveal explains the arithmetic, not the timing of actual inference.

### An action-independent baseline changes variance, not the mean

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/ram-baseline-variance-still.svg" data-motion-src="../../../assets/concept-animations/ram-baseline-variance-motion.svg" data-still-src="../../../assets/concept-animations/ram-baseline-variance-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two equally probable gradient samples move from 0.5 and 0 to the same value 0.25 as the baseline rises from 0 to 0.5; the variance bar shrinks to zero while the mean stays fixed.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). All values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/ram-baseline-variance-still.svg).*

Consider an independent one-step toy problem with binary actions A and B, probability 0.5 for each, and deterministic rewards 1 and 0 respectively. The policy is parameterized by a single logit z, with probability sigmoid(z) for A. At z = 0 the score derivatives for A and B are +0.5 and −0.5. For a shared action-independent baseline b, the gradient samples are 0.5(1 − b) and 0.5b. Their mean is 0.25 for every b; their population variance is (0.25 − 0.5b) squared. Thus at b = 0 the samples are 0.5 and 0 with variance 0.0625; at b = 0.5 they are both 0.25 with variance zero. Hollow circles mark the initial samples; solid circles move as b increases, and the dashed vertical line marks the unchanged mean. The loop resets the comparison, not a training step.

An action-independent baseline has zero expected contribution to the score-function gradient under the same policy (holding the baseline fixed during the policy-gradient calculation). Variance need not decrease for every baseline; zero variance here is a special consequence of the chosen symmetric, deterministic example. This is not a RAM training trajectory or a claim that a learned baseline eliminates real trajectory variance. See the variance-reduction discussion in Mnih et al. (2014), section 3.2.

## Results

The paper reports that the model learns to attend to the relevant part of an image and classifies accurately on the tasks it tests, including a translated-MNIST task and a dynamic-control task. Its efficiency comes from processing a few glimpses instead of the whole image. The paper's numbers should be read from the paper itself; this page does not quote them.

## Limitations

- **High-variance training.** Reinforcement-learning gradients for the location policy are noisy, so training is slower and less stable than standard supervised learning.
- **Simple tasks.** The main experiments use small, controlled datasets, so the transfer to natural images is limited.
- **Fixed number of glimpses.** The model takes a set number of looks, which does not match the flexible, stopping-based attention seen in people.

## Connections

- **Biased competition and saliency**: the biological and bottom-up accounts of selection are on [Biased Competition](../biased-competition/index.md) and [Saliency Map](../saliency-map/index.md).
- **Transformer attention**: soft attention, which weights all inputs rather than choosing a location, is the mechanism of the [Transformer](../../../theory/models/transformer/index.md).
- **Reinforcement learning**: the location policy is trained with the same policy-gradient family covered in [Reinforcement Learning](../../../theory/paradigms/reinforcement-learning/index.md).
- **Parent topic**: [Attention in Brain & Machine](../index.md).

## Applications

- **Efficient vision**: learning where to look can reduce the computation needed for large images.
- **Robotics and active vision**: choosing where to look is central to robots that move their sensors to gather information.

## Open questions

- **Can hard attention scale?** Training stability is the main obstacle to using location choices in large models.
- **How do learned looks compare with human eye movements?** The match to human scanpaths is a research question rather than a result of the original paper.

## References

### Seminal papers

- Mnih, V., Heess, N., Graves, A. & Kavukcuoglu, K. (2014). Recurrent Models of Visual Attention. *Advances in Neural Information Processing Systems 27*. https://arxiv.org/abs/1406.6247 — Introduces the recurrent attention model, which chooses glimpse locations with a learned, reinforcement-trained policy.
- Ba, J., Mnih, V. & Kavukcuoglu, K. (2015). Multiple Object Recognition with Visual Attention. *International Conference on Learning Representations*. https://arxiv.org/abs/1412.7755 — Extends glimpse-based attention to recognising several objects in one image.
- Vaswani, A., et al. (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems 30*. https://arxiv.org/abs/1706.03762 — Introduces soft attention in the transformer, the differentiable alternative to choosing locations.

### Surveys and reviews

- Desimone, R. & Duncan, J. (1995). Neural mechanisms of selective visual attention. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.ne.18.030195.001205 — Reviews how attention selects among competing stimuli in the visual system, the biological side of the question this model addresses.
- Hassabis, D., Kumaran, D., Summerfield, C. & Botvinick, M. (2017). Neuroscience-Inspired Artificial Intelligence. *Neuron*. https://doi.org/10.1016/j.neuron.2017.06.011 — A review of how neuroscience has inspired AI, including attention and selective processing.
- Itti, L., Koch, C. & Niebur, E. (1998). A model of saliency-based visual attention for rapid scene analysis. *IEEE Transactions on Pattern Analysis and Machine Intelligence*. https://doi.org/10.1109/34.730558 — The bottom-up saliency model, which selects locations from feature contrast rather than from a learned policy.
