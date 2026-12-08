---
status: complete
last_reviewed: 2026-11-04
tags:
- neuroscience
- memory
- sleep
aliases:
  - Sharp-Wave Ripples
  - SWR
  - SWRs
  - Hippocampal Ripples
  - 尖波漣波
  - 海馬迴漣波
---

# Sharp-wave ripples (Buzsáki et al., 1992)

Sharp-wave ripples are brief, highly synchronous events in the hippocampus. A sharp wave is a large negative deflection of the local field potential lasting tens of milliseconds, and the ripple is a fast oscillation that rides on it. The oscillation was described near 200 Hz in CA1 (Buzsáki et al., 1992). These events carry hippocampal replay to distributed circuits.

This page is part of [Sleep, Replay and Memory Consolidation](../index.md). The sequences these events carry are covered on [Hippocampal replay](../hippocampal-replay/index.md).

## Overview

A replay of a route needs many neurons to fire together in a short, ordered burst. Something in the circuit has to package that burst into one event, and the event has to be recognisable to the rest of the brain. Sharp-wave ripples are the best-studied candidate. They are visible as a distinct signal in the local field potential, which makes them practical to record and to detect, including in real time. For background on the hippocampus and memory, see [Memory & Learning in the Brain](../../memory-learning/index.md).

## Problem

Replay is observed as sequences of spikes, but which circuit event organises those spikes, and whether that event is needed for memory, were open questions. Recordings of the hippocampus during rest had shown rhythmic activity, but the link between that activity and memory had to be tested directly.

## Core idea

Ripples arise in the CA3 region, whose recurrent excitatory connections produce a burst of activity, the sharp wave. That burst drives a fast oscillation in CA1, the ripple. During each ripple, the spikes of CA1 neurons are coordinated so that they replay fragments of waking sequences in a compressed time frame. The ripple is thought to pass this representation to cortical and subcortical circuits, supporting consolidation. Buzsáki (2015) also argues that replay during ripples can combine recent and existing information, which may support decisions and planning.

## Equation or algorithm

Ripple detection follows a common procedure:

1. Filter the local field potential in the ripple band, for example 100 to 250 Hz.
2. Compute the envelope of the filtered signal and mark periods where it exceeds a threshold, often set in standard deviations above the background power.
3. Keep events that last a minimum time, and check that they coincide with the sharp wave in the broader signal.
4. Use the detected events to trigger analyses of spiking, such as replay decoding, or to trigger stimulation in closed-loop experiments.

Thresholds and band limits vary between labs, so results from different studies are not always directly comparable.

### Slow sharp wave and fast ripple

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/swr-signal-components-still.svg" data-motion-src="../../../assets/concept-animations/swr-signal-components-motion.svg" data-still-src="../../../assets/concept-animations/swr-signal-components-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Three synchronized traces reveal a schematic broadband signal, a slow negative deflection, and a tapered 200 Hz ripple on the same 100 ms axis.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). All waveforms, magnitudes and timing are schematic, not measured data. [GitHub-readable still](../../../assets/concept-animations/swr-signal-components-still.svg).*

The upper trace is constructed by adding the two lower traces relative to their respective baselines. Downward deflection represents negative voltage here; actual sharp-wave polarity depends on recording location. A 200 Hz sinusoid has a five-millisecond period, and the illustrative burst occupies 25–75 ms with a tapered amplitude. Buzsáki et al. (1992) reported transient CA1 oscillations near 200 Hz. The lower curves are the known components used to construct the signal, not outputs of a tested bandpass filter. Actual filtering can distort transients, and oscillatory power alone does not establish replay (Liu et al., 2022).

### Amplitude and minimum-duration gates

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/swr-duration-gate-still.svg" data-motion-src="../../../assets/concept-animations/swr-duration-gate-motion.svg" data-still-src="../../../assets/concept-animations/swr-duration-gate-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two equal-height envelope peaks remain above the threshold for 10 and 40 ms. The first is rejected and the second retained by a 25 ms minimum-duration rule.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). All waveforms, magnitudes and timing are schematic, not measured data. [GitHub-readable still](../../../assets/concept-animations/swr-duration-gate-still.svg).*

The detector follows the envelope from left to right. The first interval above threshold lasts from 20 to 30 ms (10 ms), and the second from 60 to 100 ms (40 ms). Both have the same peak amplitude, but only the second meets this illustrative 25 ms minimum duration; the labels appear when each interval ends. This is one stage of candidate selection, not a definitive physiological classification. The envelope is synthetic and independent of the previous signal example. Liu et al. (2022) explain that frequency, amplitude and duration choices influence detection rates and that artifacts can mimic ripples. Report detection parameters and check the broadband signal and recording context before interpreting retained events.

## Results

- Buzsáki et al. (1992) reported transient CA1 network oscillations, near 200 Hz, during behavioural immobility, consummatory behaviour and slow-wave sleep.
- Girardeau et al. (2009) reported that selectively suppressing hippocampal ripples impairs spatial memory.
- Ego-Stengel and Wilson (2009) reported that disrupting ripple-associated hippocampal activity during rest impairs spatial learning in rats.
- Buzsáki (2015), a review, summarises that ripples occur during offline states linked to consummatory behaviour and non-REM sleep, and that disrupting them interferes with memory.

## Limitations

- **Suppression is not perfectly specific.** Methods that detect and disrupt ripples can also affect other activity. Conclusions depend on the controls used to rule this out.
- **Not every ripple is a replay event.** Replay is usually identified by decoding the spiking within each ripple, so the claim depends on that analysis.
- **The function is debated.** Consolidation, planning and creative thought are all proposed roles for ripple-linked replay, and the evidence for each is at different strengths.
- **Mostly rodent data.** Most detailed recordings come from rats and mice during spatial tasks and sleep.

## Connections

- **Replay.** Ripples carry the sequences described on [Hippocampal replay](../hippocampal-replay/index.md), so the two pages should be read together.
- **Complementary learning systems.** Ripple-linked transfer to the cortex is one candidate for the interleaved replay that [Complementary Learning Systems](../../memory-learning/complementary-learning-systems/index.md) describes.
- **Sleep.** Ripples occur in non-REM sleep (Buzsáki, 2015). The stage-level evidence is on the [chapter overview](../index.md).
- **Neuromodulation.** Buzsáki (2015) notes that neurotransmitters and neuromodulators influence ripple occurrence, which links ripples to the broader modulatory systems described on [Decision Making, Dopamine & Reward](../../decision-reward/index.md).

## Applications

- **Closed-loop neuroscience.** Systems that detect ripples in real time and switch them off or change them are used to test whether ripples are needed for memory. These are research tools, not clinical treatments.
- **Biomarkers.** Buzsáki (2015) proposes ripple activity as a cognitive biomarker for episodic memory and planning. This is a research proposal, not a clinical test.

## Open questions

- **Are ripples needed for consolidation, planning or both?** Suppression studies support a role in memory, and the proposed roles in planning and decisions are less directly tested.
- **What decides which content is replayed in a ripple?** Models of prioritisation are candidates, but the rules are not established.
- **How do ripples relate to other sleep rhythms?** The timing of ripples relative to spindles and slow oscillations is still being mapped.
- **Do the same ripple mechanisms operate across mammals, including humans?** Comparative evidence is incomplete.

## References

### Seminal papers

- Buzsáki, G. et al. (1992). High-frequency network oscillation in the hippocampus. *Science* 256, 1025–1027. https://doi.org/10.1126/science.1589772 — Describes the roughly 200 Hz CA1 oscillations during immobility, consummatory behaviour and slow-wave sleep, the events later identified as sharp-wave ripples.
- Girardeau, G., Benchenane, K., Wiener, S. I., Buzsáki, G. & Zugaro, M. B. (2009). Selective suppression of hippocampal ripples impairs spatial memory. *Nature Neuroscience* 12, 1222–1223. https://doi.org/10.1038/nn.2384 — Reports that suppressing ripples selectively impairs spatial memory, a key test of their function.
- Ego-Stengel, V. & Wilson, M. A. (2009). Disruption of ripple-associated hippocampal activity during rest impairs spatial learning in the rat. *Hippocampus* 20, 1–10. https://doi.org/10.1002/hipo.20707 — Reports that disrupting ripple-associated activity during rest impairs spatial learning in rats.
- Diba, K. & Buzsáki, G. (2007). Forward and reverse hippocampal place-cell sequences during ripples. *Nature Neuroscience* 10, 1241–1242. https://doi.org/10.1038/nn1961 — Reports that place-cell sequences run both forward and in reverse during sharp-wave ripples.

### Surveys and textbooks

- Buzsáki, G. (2015). Hippocampal sharp wave-ripple: A cognitive biomarker for episodic memory and planning. *Hippocampus* 25, 1073–1188. https://doi.org/10.1002/hipo.22488 — Long review of sharp-wave ripples, their circuit origin, and their roles in replay, memory consolidation and planning.
- Liu, A. A., Henin, S., Abbaspoor, S. et al. (2022). A consensus statement on detection of hippocampal sharp wave ripples and differentiation from other fast oscillations. *Nature Communications* 13, 6000. https://doi.org/10.1038/s41467-022-33536-x — Discusses recording and detection criteria, false positives, and how parameter choices affect reported ripple rates.
