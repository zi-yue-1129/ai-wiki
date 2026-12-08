---
status: complete
last_reviewed: 2026-11-04
tags:
- neuroscience
- neural oscillations
- synchrony
aliases:
  - 透過相干性的通訊
  - Communication through Coherence
  - CTC
  - Neuronal coherence
---

# Communication through coherence (Fries, 2005)

Communication through coherence is a hypothesis proposed by Pascal Fries in 2005. It holds that the effectiveness of signals sent from one group of neurons to another depends on whether their rhythmic activity is coherent, meaning that the phase relation between the two rhythms is stable over time. It is one of the main proposals linking neural oscillations to cognition. It is part of [Neural Oscillations and Synchrony](../index.md).

## Problem

Two brain areas can be densely connected, yet a receiving area is driven by many inputs at once. What decides which signals get through and which are ignored? Anatomical wiring is fixed on the timescale of learning, but selection has to change from moment to moment. The question is what dynamic mechanism can switch the effect of an existing connection on and off.

## Core idea

Fries (2005) proposed that neuronal communication is carried by neuronal coherence, so that a flexible pattern of coherence defines a flexible communication structure. The later review by the same author (Fries, 2015) describes gamma-band synchronisation as shaping how the signal from one group reaches the next, and how attention acts on it. Because the phase relation can change, the same anatomical connection can carry different signals at different times.

### Visual intuition: phase alignment and a toy communication gate

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/coherence-phase-gating-still.svg" data-motion-src="../../../assets/concept-animations/coherence-phase-gating-motion.svg" data-still-src="../../../assets/concept-animations/coherence-phase-gating-still.svg" alt="Sender and receiver rhythmic signals shift from aligned to opposite phase and back, while a separate illustrative gain bar decreases and recovers." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* The fixed sender rhythm and moving receiver rhythm illustrate a phase offset \(\Delta\phi\) swept from 0 to \(\pi\) and back. The turquoise bar uses the **toy**, bounded proxy \(g_{demo}=[1+\cos(\Delta\phi)]/2\): alignment raises the proxy and antiphase suppresses it. The formula is **not a physiological transfer function, measured coherence, or experimental effect size**. Actual coherence depends on consistent relative phase across time or trials; demonstrating causal communication requires more than this phase shift. MkDocs provides Play/Pause (Enter or Space); the [static GitHub preview](../../../assets/concept-animations/coherence-phase-gating-still.svg) is also readable. Narrow screens can scroll horizontally.

Focus the diagram region and use the left/right arrow keys, or swipe horizontally on a narrow screen. A stable antiphase relation can also have high coherence magnitude: zero toy gain does not imply zero coherence or demonstrated suppression of neuronal communication. Receiver amplitude stays constant as phase shifts.

## Equation or algorithm

The method is a measurement procedure rather than a single equation:

1. Record two signals, such as local field potentials from two sites or two electrodes.
2. Band-pass filter both signals to the frequency band of interest, and extract the phase of each at each time point.
3. Estimate spectral coherence from the squared magnitude of the cross-spectrum divided by the product of the two power spectra. To isolate the consistency of phase differences, separately compute phase-locking value (PLV); these are distinct measures.
4. Compare coherence between conditions, such as an attended and an unattended stimulus, to test whether the coupling changes with the task.

### Visual intuition: phase consistency and phase-locking value

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg" data-motion-src="../../../assets/concept-animations/coherence-phase-locking-vectors-motion.svg" data-still-src="../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg" alt="Four constant 180-degree phase differences produce a vector sum of length four; four equally spaced phase differences form a closed square and a zero resultant." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

On MkDocs, use Play/Pause (Enter or Space when focused); focus the region for horizontal arrow-key scrolling or swipe on narrow screens. Reduced motion retains the still preview. [GitHub static preview](../../../assets/concept-animations/coherence-phase-locking-vectors-still.svg). Original teaching animation, CC BY-SA 4.0.

Compare two synthetic sets of four trials at a fixed frequency and trial latency. Represent each phase difference by a unit complex vector and add the vectors head to tail. Four differences of 180 degrees give a resultant of length four; differences of 0, 90, 180 and 270 degrees give a zero resultant. Phase-locking value (PLV) is the resultant length divided by the number of trials, giving 1 and 0, respectively (Lachaux et al., 1999). Stable antiphase can therefore have maximal PLV. PLV does not measure the mean phase direction, amplitude, spectral coherence or causal influence. The path represents vector addition, not spatial neural trajectories; continuous drawing merely reveals the operation. These phase differences are synthetic, not recordings. Finite-sample PLV can be biased upward; empirical analysis requires appropriate statistical controls.

## Results

Womelsdorf et al. (2007) report neuronal recordings that test the account directly, examining whether interactions between neuronal groups depend on the synchronisation of their rhythmic activity. The title states the claim: interactions are modulated through neuronal synchronisation. The full results are in the paper, and this page does not quote its figures.

Bosman et al. (2012) examine the attention side of the account in monkey visual cortex, testing selective synchronisation between visual areas. The title states the claim: attentional stimulus selection through selective synchronisation between monkey visual areas. This page does not quote the paper's numerical results.

The evidence is largely correlational, which supports the hypothesis without establishing it fully.

## Limitations

- **Correlation is not causation.** Two groups can become coherent because they share a common input, without either one influencing the other. Showing that coherence changes communication requires manipulating the rhythm itself.
- **Analysis choices matter.** Coherence depends on the frequency band, the window length and the choice of reference signal. Reported effects can depend on these decisions, so comparisons between studies need care.
- **Which band?** The hypothesis is a framework, not a claim about one fixed frequency. Whether gamma is the right band for inter-area communication, and whether it differs between areas and tasks, is still debated.

## Connections

- **Theta–gamma coupling.** [Theta–gamma coupling](../theta-gamma-coupling/index.md) is the other rhythm-based method in this chapter. The two differ in scope: coherence concerns communication between groups, while theta–gamma coupling concerns how one circuit organises its own items.
- **Attention.** Coherence was proposed as a mechanism for selective attention (Fries, 2015). The topic is covered on the wiki's [Attention in Brains & Machines](../../attention-brain-machine/index.md) page.
- **Recording.** Coherence is computed from the local field potential, ECoG and EEG signals described on [Neuroimaging & Recording Methods](../../neuroimaging-methods/index.md).
- **Artificial networks.** Standard artificial networks have no phase, so the idea has no direct counterpart. The nearest analogy is gating in attention mechanisms, which select information by learned weights rather than by timing. That is a loose conceptual link, not evidence that the two work the same way.

## Applications

- **Research on neural communication.** The framework gives a testable prediction: changing the phase relation between two areas should change their interaction. This makes it a research tool for studies of attention and perception, using the signals listed above.

## Open questions

- Is phase alignment the mechanism of communication, or a readout of it that appears alongside communication?
- Which frequency bands carry communication between which areas, and how does this change with the task?
- Can coherence be estimated reliably from noisy human recordings, and how much do the estimates depend on analysis choices?

## References

### Seminal papers

- Fries, P. (2005). A mechanism for cognitive dynamics: neuronal communication through neuronal coherence. *Trends in Cognitive Sciences*, 9(10), 474–480. https://doi.org/10.1016/j.tics.2005.08.011 — The original proposal, which names neuronal coherence as the mechanism of communication between neuronal groups.
- Womelsdorf, T., Schoffelen, J.-M., Oostenveld, R., Singer, W., et al. (2007). Modulation of neuronal interactions through neuronal synchronization. *Science*, 316(5831), 1609–1612. https://doi.org/10.1126/science.1139597 — Neuronal recordings testing whether interactions between groups depend on the synchronisation of their rhythms.
- Bosman, C., Schoffelen, J.-M., Brunet, N., Oostenveld, R., et al. (2012). Attentional stimulus selection through selective synchronization between monkey visual areas. *Neuron*, 75(5), 875–888. https://doi.org/10.1016/j.neuron.2012.06.037 — Monkey recordings testing selective synchronisation between visual areas as a mechanism of attentional stimulus selection.

- Lachaux, J.-P., Rodriguez, E., Martinerie, J. & Varela, F. J. (1999). Measuring phase synchrony in brain signals. *Human Brain Mapping*, 8(4), 194–208. https://pmc.ncbi.nlm.nih.gov/articles/PMC6873296/ — Defines intertrial phase-locking value, distinguishes phase synchrony from spectral coherence, and discusses surrogate-based significance testing.

### Surveys and textbooks

- Fries, P. (2015). Rhythms for cognition: communication through coherence. *Neuron*, 88(1), 220–235. https://doi.org/10.1016/j.neuron.2015.09.034 — Review by the author of the hypothesis, on how gamma-band synchronisation shapes communication between groups and how attention acts on it.
- Fries, P. (2009). Neuronal gamma-band synchronization as a fundamental process in cortical computation. *Annual Review of Neuroscience*, 32, 209–224. https://doi.org/10.1146/annurev.neuro.051508.135603 — Review arguing that gamma-band synchronisation is a basic operation of cortical computation.
