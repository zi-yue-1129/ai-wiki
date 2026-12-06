---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/neuroai
tags:
- neuroscience
- attention
- computer-vision
aliases:
  - Itti et al. 1998
  - Saliency map
  - Saliency-based visual attention
---

# Saliency-Based Visual Attention (Itti, Koch & Niebur 1998)

Itti, Koch and Niebur (1998) built a model of bottom-up attention that selects locations in a scene from feature contrast alone. Colour, intensity and orientation are computed at several scales, centre-surround differences highlight regions that stand out, and the results are combined into a single saliency map. A winner-take-all stage picks the most salient location, and inhibition of return prevents the model from getting stuck on it. The model became the reference implementation for saliency-based attention in computer vision.

This page is part of [Attention in Brains and Machines](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Human observers move their eyes to a few locations in a scene, and those locations are often not chance. Some regions attract attention because they differ from their surroundings, even when the observer is not searching for them. The question was whether a simple, bottom-up computation could predict where attention goes in a natural image.

## The approach

The model is a bottom-up pipeline of image operations, with no learning from eye-movement data. It takes an image, computes feature maps, and combines them into a map of salience. It then selects locations in order of salience, suppressing each one after it has been attended.

The steps were:

1. Decompose the image into colour, intensity and orientation channels at several spatial scales.
2. Compute centre-surround differences within each channel, so that regions that differ from their surroundings give strong responses.
3. Normalise and combine the feature maps into a single saliency map.
4. Select the most salient location with a winner-take-all stage, then apply inhibition of return so that attention moves on.

Step 4 is what turns a static map into a sequence of fixations. Without inhibition of return, the model would keep returning to the same location.

### Low-pass filtering before pyramid decimation

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-pyramid-decimation-still.svg" data-motion-src="../../../assets/concept-animations/saliency-pyramid-decimation-motion.svg" data-still-src="../../../assets/concept-animations/saliency-pyramid-decimation-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Eight alternating zero and one samples are smoothed to 0.5 using a circular binomial kernel. Direct even-index subsampling yields four zeros; subsampling the filtered row yields four values of 0.5.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/saliency-pyramid-decimation-still.svg).*

Itti et al. (1998), section 2, construct a dyadic Gaussian pyramid by smoothing before reducing spatial resolution. This one-dimensional teaching example uses the circular three-tap binomial kernel (1/4, 1/2, 1/4), a simple Gaussian-like low-pass approximation, on eight alternating samples (0, 1, 0, 1, 0, 1, 0, 1). The orange outline illustrates one interior kernel placement: 1/4 × 1 + 1/2 × 0 + 1/4 × 1 = 0.5. With periodic boundary handling, every filtered sample equals 0.5. Keeping zero-based even indices without filtering yields (0, 0, 0, 0); keeping the same indices after filtering yields (0.5, 0.5, 0.5, 0.5). Blue and green outlines identify the sampled positions as each output appears. Direct decimation aliases the alternating high-frequency signal to a constant zero, whereas smoothing preserves its mean in this special case while removing the alternation. This is not the paper's exact two-dimensional kernel or boundary rule, and smoothing does not guarantee complete alias suppression for arbitrary inputs. The reveal order is illustrative, not a serial implementation requirement.

### Cross-scale intensity contrast

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg" data-motion-src="../../../assets/concept-animations/saliency-cross-scale-contrast-motion.svg" data-still-src="../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Six aligned fine and coarse intensity samples are compared in order; only locations 3 and 4 have nonzero absolute differences of 0.3.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/saliency-cross-scale-contrast-still.svg).*

The intensity feature in Itti et al. (1998), section 2.1, equation (1), is the absolute difference between a fine-scale intensity map and a coarse map interpolated onto the fine grid. In this invented one-dimensional example, the fine samples are (0.8, 0.8, 0.2, 0.8, 0.2, 0.2) and the already-aligned coarse samples are (0.8, 0.8, 0.5, 0.5, 0.2, 0.2). The orange outline visits each pair and reveals its absolute difference. Equal samples cancel even at high intensity. The dark and bright deviations at locations 3 and 4 have opposite signed differences but both yield 0.3 after rectification. The coarse samples are supplied, not computed by the animation: this is neither the original Gaussian pyramid nor a simulation of sequential inference.

### Map normalization by competing peaks

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-peak-normalization-still.svg" data-motion-src="../../../assets/concept-animations/saliency-peak-normalization-motion.svg" data-still-src="../../../assets/concept-animations/saliency-peak-normalization-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two maps with the same maximum of 1 have other local maxima of 0.2 and 0.2 or 0.8 and 0.8. All peaks in each map shrink by their common gain of 0.64 or 0.04; dashed outlines retain their original heights.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/saliency-peak-normalization-still.svg).*

The normalization operator in Itti et al. (1998), section 2.2, first places feature maps in a common range. It then uses the gap between the global maximum M and the mean of the other local maxima m, multiplying every map value by (M − m) squared. Here both toy maps are already normalized to [0, 1]; only their three isolated peak values are drawn. With other maxima 0.2 and 0.2, the gain is 0.64; with 0.8 and 0.8, it is 0.04. The strongest peaks therefore become 0.64 and 0.04 respectively, a sixteenfold difference despite identical initial maxima. Smaller peaks become 0.128 or 0.032 respectively. The dashed outlines show initial values; the solid bars scale together within each map and the final labels appear after the visual transition. Relative ordering within each map is unchanged by its positive common gain. The animation interpolates from input to output for teaching, not the temporal dynamics of the original model. It does not implement local-maximum detection, scale alignment, or the later fusion of all feature maps.

### Fusion of conspicuity maps

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg" data-motion-src="../../../assets/concept-animations/saliency-conspicuity-fusion-motion.svg" data-still-src="../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Aligned intensity, color and orientation maps contribute one third of each value to the stacked bars for A, B and C. Their final scores are 0.6, 0.7 and 0.4, so B wins although it is not the maximum in any single map.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values are illustrative, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/saliency-conspicuity-fusion-still.svg).*

In equation (8) of Itti et al. (1998), the final input to the saliency map is the equal-weight mean of the separately normalized intensity, color and orientation conspicuity maps, aligned at a common spatial scale. Here the supplied post-normalization samples at A, B and C are (0.9, 0.7, 0.1), (0.1, 0.7, 0.9) and (0.8, 0.7, 0.2), respectively. Each colored segment adds one third of its channel value, giving final scores (0.6, 0.7, 0.4). B wins by agreement across channels despite not being the maximum of any individual channel. The samples are invented post-normalization values, not outputs computed by the preceding normalization animation; the sequential stacking only exposes the arithmetic. The original neural winner-selection dynamics and inhibition of return occur after this fusion, rather than being simulated by the bars.

### Winner selection and inhibition of return

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/saliency-inhibition-return-still.svg" data-motion-src="../../../assets/concept-animations/saliency-inhibition-return-motion.svg" data-still-src="../../../assets/concept-animations/saliency-inhibition-return-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Three locations have original salience scores 10, 7 and 4. An arrow selects A, then B and C as the selected bars shrink; dashed outlines retain the original scores.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values are schematic, not measured data. [GitHub-readable still preview](../../../assets/concept-animations/saliency-inhibition-return-still.svg).*

The three locations begin with arbitrary salience scores of 10, 7 and 4. The orange arrow marks the location selected at the beginning of each step, and its blue bar then shrinks to zero. The next choice is made only after that illustrative suppression ends: A, then B, then C. Dashed outlines retain the original scores. Without suppression and with fixed scores, each new maximum would be A again. The empty final state resets at the next loop. This is a discrete-selection toy example of Itti, Koch and Niebur (1998), not the paper's dynamical neural network or measured fixation sequence; real inhibition is local and transient rather than permanent masking.

## Results

The paper reports that the model's selections on synthetic and natural images qualitatively follow the regions that stand out, and that the sequence of selections resembles the order in which people look at such scenes. These results are qualitative in the summary used for this page. Check the full paper before quoting figures.

## Limitations

- The model is bottom-up only. It has no task goals, so it cannot explain search for a specific target.
- Salience is not the same as relevance. A salient region may be irrelevant to what the observer is doing.
- The features are hand-designed and the model does not learn them from data.

## Connections

- **Top-down account**: the goal-driven counterpart, in which selection is biased by task demands, is on [Biased Competition](../biased-competition/index.md).
- **Visual features**: the orientation and colour channels relate to the receptive-field work on [Perception and the Visual System](../../visual-perception/index.md).
- **Neuroscience background**: the cortical areas that compute contrast are summarised in [Neuroscience Basics](../../neuroscience/index.md).

## Open questions

- **Does salience capture human attention in complex scenes?** Simple feature models predict some fixations but not all, and the gap is studied with more detailed scene models.
- **How should bottom-up and top-down signals be combined?** The model keeps them separate, and a combined account is still an open problem.

## References

### Seminal papers

- Itti, L., Koch, C. & Niebur, E. (1998). A model of saliency-based visual attention for rapid scene analysis. *IEEE Transactions on Pattern Analysis and Machine Intelligence*. https://doi.org/10.1109/34.730558 — A saliency-map model of bottom-up attention built from centre-surround feature contrasts.
- Desimone, R. & Duncan, J. (1995). Neural mechanisms of selective visual attention. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.ne.18.030195.001205 — The top-down biased-competition account that the saliency model complements.
- Mnih, V., Heess, N., Graves, A. & Kavukcuoglu, K. (2014). Recurrent Models of Visual Attention. *NeurIPS*. https://arxiv.org/abs/1406.6247 — A learned glimpse-selection model, a machine version of goal-directed selection.
- Bahdanau, D., Cho, K. & Bengio, Y. (2014). Neural Machine Translation by Jointly Learning to Align and Translate. arXiv preprint. https://arxiv.org/abs/1409.0473 — Introduces learned alignment, an early form of attention in neural networks.

### Surveys and reviews

- Corbetta, M. & Shulman, G. L. (2002). Control of goal-directed and stimulus-driven attention in the brain. *Nature Reviews Neuroscience*. https://doi.org/10.1038/nrn755 — The ventral network for stimulus-driven attention, which the saliency account models.
