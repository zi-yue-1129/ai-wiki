---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/visual-perception
tags:
- neuroscience
- methods
aliases:
  - Logothetis 2001
  - Simultaneous fMRI and electrophysiology
  - Basis of the fMRI signal
---

# Simultaneous fMRI and Electrophysiology (Logothetis et al. 2001)

Logothetis et al. (2001) recorded electrical activity in monkey cortex while measuring fMRI in the same animal, so that the BOLD signal and the neural signal could be compared directly. The paper asked which neural measure the BOLD response follows, spiking output or the synaptic input that drives it. Its central finding, from the summary used here, is that the BOLD signal relates more closely to local field potentials, which mainly reflect synaptic activity, than to the spiking of individual neurons.

This page is part of [Neuroimaging and Recording Methods](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

fMRI is widely used, but its interpretation depends on which neural signal it reflects. If the BOLD response followed spiking, an fMRI map would show where the output of neurons changed. If it followed synaptic input, the map would show where incoming signals and local processing changed, which is a different quantity. The question was which one it is.

## The approach

The authors combined fMRI with electrode recordings in the same monkeys, during visual stimulation. They recorded the BOLD response alongside local field potentials and the spiking of neurons near each electrode, and then compared how well each neural measure predicted the BOLD signal.

The steps were:

1. Present visual stimuli to anaesthetised monkeys while recording fMRI.
2. Record local field potentials and single-unit spiking at the same sites.
3. Relate the BOLD response to each neural measure, and compare which predicts it better.
4. Test the relation across stimulus strengths, to check that it holds beyond one condition.

Step 3 is the key comparison. The answer depends on the fact that local field potentials and spiking can diverge, so the two measures give different predictions.

### Visual intuition: comparing BOLD predictors

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/fmri-predictor-residual-still.svg" data-motion-src="../../../assets/concept-animations/fmri-predictor-residual-motion.svg" data-still-src="../../../assets/concept-animations/fmri-predictor-residual-still.svg" alt="Two fixed schematic prediction curves are compared with the same synthetic BOLD observations; successive residuals contribute squared errors of 0.12 and 2.16 in total." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* The study compared neural measures as predictors of the haemodynamic response using linear systems analysis (Logothetis et al., 2001). This schematic example isolates the evaluation step after the predictors have been fixed. At five equally spaced sample times, the synthetic BOLD observations are (0, 1, 2, 1, 0), the illustrative LFP-based predictions are (0, 0.8, 1.8, 1.2, 0), and the spike-based predictions are (0, 1.6, 0.8, 0.4, 0). The vertical residual segments join each prediction to the same observation; their squared lengths in signal units are accumulated in the bars below on a common scale. The final sums of squared errors are 0.12 and 2.16 respectively. These are chosen synthetic predictions, not measured signals or results from the paper. A fair real comparison requires matched observations and a separate evaluation set; the example neither fits a response kernel nor establishes a universal advantage for LFPs. The paper reports that neurovascular impulse responses depend on the recording site and animal.

On MkDocs, use Play/Pause (Enter or Space on the control); focus the diagram region to scroll with arrow keys or swipe horizontally on a narrow screen. The [static GitHub preview](../../../assets/concept-animations/fmri-predictor-residual-still.svg) shows the completed example without motion.

## Results

The summary reports that the BOLD signal tracks local field potentials more closely than spiking, which suggests the fMRI response reflects the input and local processing around a site. These results are qualitative in the summary used for this page. Check the full paper before quoting specific values.

## Limitations

- The recordings come from anaesthetised monkeys, so the generality to awake humans needs separate evidence.
- The local field potential and spiking are measured near each electrode, which is a small sample of the region fMRI covers.
- The relation may differ across brain areas, tasks and levels of activity.

## Connections

- **The BOLD method**: the underlying measurement of blood oxygenation is on [BOLD fMRI](../bold-fmri/index.md), which relies on the link this paper tests.
- **Visual cortex**: the single-neuron recording tradition behind the spiking measure is summarised on [Perception and the Visual System](../../visual-perception/index.md).
- **Language**: the same question about what fMRI reflects arises in sentence studies, where ECoG offers a faster comparison, on [Language in the Brain](../../language-in-brain/index.md).
- **Neuroscience background**: the difference between spikes and synaptic activity is covered on [Neuroscience Basics](../../neuroscience/index.md).

## Open questions

- **Does the coupling hold in humans and in awake animals?** The result comes from anaesthetised monkeys, and the coupling may change with state.
- **How does the coupling vary across regions?** Different areas may have different ratios of synaptic input to output, which would change how fMRI maps should be read.

## References

### Seminal papers

- Logothetis, N. K., Pauls, J., Augath, M., Trinath, T. & Oeltermann, A. (2001). Neurophysiological investigation of the basis of the fMRI signal. *Nature*. https://doi.org/10.1038/35084005 — Relates the BOLD signal to local field potentials and spiking recorded in the same animals.
- Ogawa, S., Lee, T.-M., Kay, A. R. & Tank, D. W. (1990). Brain magnetic resonance imaging with contrast dependent on blood oxygenation. *Proceedings of the National Academy of Sciences*. https://doi.org/10.1073/pnas.87.24.9868 — The blood-oxygenation contrast that the BOLD signal measures.
- Hubel, D. H. & Wiesel, T. N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *The Journal of Physiology*. https://doi.org/10.1113/jphysiol.1962.sp006837 — The single-neuron recording tradition on which the spiking measure rests.

### Articles and primary research

- Fedorenko, E., Hsieh, P.-J., Nieto-Castañón, A., Whitfield-Gabrieli, S. & Kanwisher, N. (2010). New method for fMRI investigations of language: defining ROIs functionally in individual subjects. *Journal of Neurophysiology*. https://doi.org/10.1152/jn.00032.2010 — A fMRI method whose interpretation depends on the coupling this paper tests.
- Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., et al. (2022). Shared computational principles for language processing in humans and deep language models. *Nature Neuroscience*. https://doi.org/10.1038/s41593-022-01026-4 — Uses electrocorticography, a direct electrical measure, to compare with the slower blood-based signal.
