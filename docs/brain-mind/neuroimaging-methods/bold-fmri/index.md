---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/language-in-brain
tags:
- neuroscience
- methods
aliases:
  - Ogawa 1990
  - BOLD fMRI
  - Blood-oxygen-level-dependent contrast
---

# BOLD fMRI (Ogawa et al. 1990)

Ogawa et al. (1990) showed that magnetic resonance contrast depends on blood oxygenation. Deoxygenated haemoglobin changes the local magnetic signal, so an image can reflect the oxygen state of the blood in a region. Because active neurons draw on local blood supply, these changes track neural activity, and this is the basis of the blood-oxygen-level-dependent (BOLD) signal used in functional MRI.

This page is part of [Neuroimaging and Recording Methods](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Before this work, magnetic resonance could image the brain's structure but not its activity. Researchers wanted a non-invasive signal that changed with neural activity, and that could be measured in a living person without injected agents.

## The approach

The paper used magnetic resonance imaging to measure how the contrast changed with blood oxygenation, under controlled conditions in animals. It showed that the signal depends on the oxygen content of the blood, which gave a route to imaging local changes in activity.

The steps of the method, as later used in functional MRI, are:

1. Acquire repeated magnetic resonance images of the brain while a person performs a task or receives a stimulus.
2. Measure the BOLD contrast in each voxel over time.
3. Model the signal as a delayed, smoothed response to the task, because the blood response lags neural activity by a few seconds.
4. Compare the response across conditions to find regions that change with the task.

Step 3 is where interpretation matters. The delay and shape of the blood response mean the signal is an indirect, slow measure of neural activity.

### Visual intuition: overlapping haemodynamic responses

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bold-hrf-superposition-still.svg" data-motion-src="../../../assets/concept-animations/bold-hrf-superposition-motion.svg" data-still-src="../../../assets/concept-animations/bold-hrf-superposition-still.svg" alt="Two brief events at times 1 and 3 produce shifted response curves that overlap; a running time cursor reveals the sum, which reaches 1.50 at time 5." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* Under a linear time-invariant approximation, the predicted response is the convolution of the neural input with a haemodynamic response kernel (Boynton et al., 1996). Here the two unit events occur at times 1 and 3. The illustrative kernel at successive integer lags 0–6 is (0, 0.25, 0.75, 1, 0.75, 0.25, 0), with straight lines interpolating between samples and zero outside this range. At time 5 each shifted kernel contributes 0.75, giving the sum 1.50. Two distinct input events can therefore yield a single broad peak. The amplitudes and time units are schematic, not measured BOLD signals or a canonical physiological HRF; the example omits noise, undershoot, sampling and possible nonlinear vascular effects.

On MkDocs, use Play/Pause (Enter or Space on the control); focus the diagram region to scroll with arrow keys or swipe horizontally on a narrow screen. The [static GitHub preview](../../../assets/concept-animations/bold-hrf-superposition-still.svg) shows the completed example without motion.

### Temporal sampling versus haemodynamic smoothing

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/bold-temporal-sampling-still.svg" data-motion-src="../../../assets/concept-animations/bold-temporal-sampling-motion.svg" data-still-src="../../../assets/concept-animations/bold-temporal-sampling-still.svg" alt="The same response curve peaks at time 3 with amplitude 1.0. A moving time cursor reveals dense samples at each integer time and sparse samples at 0, 2, 4 and 6, whose maximum is 0.6." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* The linear-transform approximation tested by Boynton et al. (1996) concerns the formation of the haemodynamic response. Sampling that response is a different operation. Here both panels use the same piecewise-linear toy curve with values (0, 0.2, 0.6, 1, 0.6, 0.2, 0) at times 0 through 6. Dense samples include time 3 and yield a sampled maximum of 1; sparse samples at 0, 2, 4 and 6 yield 0.6. The orange cursor reveals each sample as it is acquired. Changing the sampling interval can alter the observed maximum without changing the underlying response. The example assumes instantaneous noiseless samples and a fixed sampling phase, not measured BOLD data, a physiological HRF or a complete MRI acquisition model. Faster acquisition alone does not reverse haemodynamic smoothing.

On MkDocs, use Play/Pause (Enter or Space on the control); reduced-motion preferences keep the still image. Focus the diagram region to scroll with arrow keys or swipe horizontally on a narrow screen. The [static GitHub preview](../../../assets/concept-animations/bold-temporal-sampling-still.svg) shows the completed example without motion.

## Results

The 1990 paper reports that magnetic resonance contrast changes with blood oxygenation, with the effect shown in images under controlled conditions. The results are qualitative in the summary used for this page. Check the full text before quoting figures.

## Limitations

- The BOLD signal is indirect. It reflects changes in blood oxygen, which depend on metabolism, blood flow and vascular response, not on spikes alone.
- The response is slow, with a lag of seconds, so fast neural events are blurred.
- Vascular differences between people and between regions can change the signal without a change in neural activity.

## Connections

- **Coupling to neurons**: whether the BOLD signal follows spiking or synaptic activity is tested on [Logothetis et al. 2001](../fmri-electrophysiology/index.md).
- **Language**: fMRI localisation of language regions, including individual-level methods, is in [Fedorenko et al. 2010](https://doi.org/10.1152/jn.00032.2010), and the language studies that use it are on [Language in the Brain](../../language-in-brain/index.md).
- **Neuroscience background**: the blood supply and neural cells behind the signal are in [Neuroscience Basics](../../neuroscience/index.md).

## Open questions

- **How strongly does the BOLD signal relate to neural spiking?** The coupling depends on the region and the task, and the relation is still being mapped.
- **Can blood-based signals reach finer timing?** The lag of the haemodynamic response limits fMRI, and faster imaging approaches are under study.

## References

### Seminal papers

- Ogawa, S., Lee, T.-M., Kay, A. R. & Tank, D. W. (1990). Brain magnetic resonance imaging with contrast dependent on blood oxygenation. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.87.24.9868 — Shows that magnetic resonance contrast depends on blood oxygenation, the basis of BOLD fMRI.
- Logothetis, N. K., Pauls, J., Augath, M., Trinath, T. & Oeltermann, A. (2001). Neurophysiological investigation of the basis of the fMRI signal. *Nature*. https://doi.org/10.1038/35084005 — Relates the BOLD signal to electrical activity and spiking.
- Fedorenko, E., Hsieh, P.-J., Nieto-Castañón, A., Whitfield-Gabrieli, S. & Kanwisher, N. (2010). New method for fMRI investigations of language: defining ROIs functionally in individual subjects. *Journal of Neurophysiology*. https://doi.org/10.1152/jn.00032.2010 — An individual-level fMRI localiser that uses the BOLD signal.

- Boynton, G. M., Engel, S. A., Glover, G. H. & Heeger, D. J. (1996). Linear systems analysis of functional magnetic resonance imaging in human V1. *Journal of Neuroscience*, 16(13), 4207–4221. https://doi.org/10.1523/JNEUROSCI.16-13-04207.1996 — Tests the linear transform approximation in human V1 and estimates the temporal impulse response from fMRI data.

### Articles and primary research

- Schrimpf, M., Blank, I. A., Tuckute, G., Kauf, C., Hosseini, E. A., Kanwisher, N., Tenenbaum, J. B. & Fedorenko, E. (2021). The neural architecture of language: Integrative modeling converges on predictive processing. *PNAS*. https://doi.org/10.1073/pnas.2105646118 — Uses fMRI responses to sentences as one of its two neural datasets.
- Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., et al. (2022). Shared computational principles for language processing in humans and deep language models. *Nature Neuroscience*. https://doi.org/10.1038/s41593-022-01026-4 — Compares a faster electrical method, electrocorticography, with the slower blood-based signal.
