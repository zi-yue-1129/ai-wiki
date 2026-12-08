---
status: complete
last_reviewed: 2026-11-04
tags:
- neuroscience
- memory
- sleep
aliases:
  - Hippocampal Replay
  - Reverse Replay
  - 海馬迴重播
  - 反向重播
  - 序列重播
---

# Hippocampal replay (Foster & Wilson, 2006)

Hippocampal replay is the reactivation of neuron firing sequences that were recorded during an experience, seen again later while an animal rests or sleeps. Foster and Wilson (2006) showed that awake rats replay these sequences in reverse order during rest after running.

This page is part of [Sleep, Replay and Memory Consolidation](../index.md). The network event that carries replay is covered on [Sharp-wave ripples](../sharp-wave-ripples/index.md).

## Overview

Place cells are hippocampal neurons that fire when an animal is in a particular location. As an animal runs a route, place cells fire in a fixed order, so their sequence traces the path. Replay means that the same order appears again later, outside the experience itself and often at a faster speed. Replay therefore carries information about the past in a compressed form. This is useful if the brain has to store or evaluate that past without running it again.

## Problem

The hippocampus is needed to form new episodic memories, as patient H.M. showed (see [Memory & Learning in the Brain](../../memory-learning/index.md)). The open question was how information leaves the hippocampus. Replay offered one answer: if the hippocampus repeats recent sequences, the neocortex can learn from them. That answer depends on whether replay happens at all, and whether it happens while the animal is awake as well as asleep.

## Core idea

Wilson and McNaughton (1994) recorded many place cells at once in rats. Cells that fired together during spatial behaviour fired together more often in later sleep. Skaggs and McNaughton (1996) reported replay of firing sequences during sleep after spatial experience. Foster and Wilson (2006) then recorded awake rats. During rest after running, the sequences of place cells replayed in the reverse order of the run. Diba and Buzsáki (2007) found that sequences run both forward and in reverse during the ripple events described on the [sharp-wave ripples](../sharp-wave-ripples/index.md) page.

Reverse order matters because it links an outcome back to the states and actions that led to it. Mattar and Daw (2018) describe reverse replay in this way, as connecting an experienced outcome with the actions that preceded it.

## Equation or algorithm

Replay has no single equation. The measure is a procedure for detecting it:

1. Record the spiking of many place cells during a run, and estimate for each cell the location where it fires most.
2. In a later rest or sleep period, find bursts of population activity.
3. For each burst, decode the location each active cell represents, and order the cells by when they fire.
4. Compare that order with the order of the run. A close forward or reverse match is evidence of replay, and it is judged against shuffled controls that break the sequence.

### Sequence direction and temporal compression

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-replay-direction-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-replay-direction-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-replay-direction-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Three timelines reveal four cell identities: A B C D during running and forward replay, and D C B A during reverse replay. The illustrative intervals are four seconds and 0.2 seconds.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values and timing are schematic, not measured data. [GitHub-readable still](../../../assets/concept-animations/hippocampal-replay-direction-still.svg).*

The rows use independently scaled time axes: the four-second run and 0.2-second replay examples are illustrative, not estimates from recordings. Each letter identifies a cell, and its position on a row is its activation order, not an animal's physical location. The shared animation progress compares normalized event order, not simultaneous biological time. Diba and Buzsáki (2007) reported forward sequences before runs and reverse sequences after runs; Foster and Wilson (2006) observed reverse sequences during awake rest. The reverse ordering of cell activity does not imply that the animal moves backward during rest, or that every replay event has a particular behavioural function.

### Exact shuffle control for sequence order

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg" data-motion-src="../../../assets/concept-animations/hippocampal-replay-shuffle-motion.svg" data-still-src="../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A four-cell order changes as all 24 permutations are enumerated. One dot is added at each permutation's rank correlation; only the two extreme orders attain absolute correlation one.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Values and timing are schematic, not measured data. [GitHub-readable still](../../../assets/concept-animations/hippocampal-replay-shuffle-still.svg).*

Suppose the reference order is A–B–C–D and each of the four cells fires once with no tied times. The Spearman rank correlation compares the event order with the reference: the forward order has correlation +1, the reverse order −1, and B–D–A–C has correlation 0. Under a toy null in which all 24 permutations are equally likely, the animation enumerates every permutation and adds one dot at its correlation. For the pre-specified two-sided statistic, only two permutations are at least as extreme as an observed absolute correlation of 1, giving an exact p-value of 2/24 (about 0.0833). Even a perfect match is not significant at 0.05 in this tiny example. Diba and Buzsáki (2007) compared rank-order correlations to shuffled surrogate events. The exhaustive four-cell example is a teaching calculation, not a reproduction of their statistical procedure or data. Real analyses must choose surrogates appropriate to the recording structure, account for repeated spikes and ties, and address multiple comparisons where applicable.

### Gain and need can select different memories

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/replay-gain-need-still.svg" data-motion-src="../../../assets/concept-animations/replay-gain-need-motion.svg" data-still-src="../../../assets/concept-animations/replay-gain-need-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Three candidate backups have fixed gains and changing need. The largest gain-times-need product switches from candidate C to B; candidate A has zero gain throughout.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). All values are illustrative, not measured data. [GitHub-readable still](../../../assets/concept-animations/replay-gain-need-still.svg).*

Mattar and Daw (2018, equations 4–6) rank candidate individual backups by expected value of backup, the product of gain and need. Gain measures improved expected return from the policy change when visiting the target state, not simply the magnitude of a prediction error. Need is expected discounted future occupancy of that state, not a normalized probability over candidates. The schematic gains A, B, C are 0, 0.8, 0.4; initially their needs are 1, 0.2, 0.8, giving priorities 0, 0.16, 0.32. As the needs change to 1, 0.8, 0.2, the products become 0, 0.64, 0.08. The outline marks the largest product; the intermediate bar lengths interpolate the needs and their products while numeric labels show endpoints. A has zero gain, so high need alone is insufficient. This example isolates need with gain fixed; it does not estimate either quantity from a real policy, model joint multi-step backups, or assert that biological replay follows the proposed rule.

## Results

- Replay of waking place-cell patterns has been observed during sleep (Wilson & McNaughton, 1994; Skaggs & McNaughton, 1996).
- Awake replay after running has been observed, and in the Foster and Wilson (2006) study the sequences ran in reverse order.
- Sequences run forward and in reverse during sharp-wave ripples (Diba & Buzsáki, 2007).
- Mattar and Daw (2018) built a normative model in which each candidate memory is ranked by its utility, the increase in future reward from accessing it. Utility is the product of a gain term, which favours states behind the agent after an unexpected outcome, and a need term, which favours states the agent is about to visit. The model reproduces both forward replay, which helps plan ahead, and reverse replay, which links outcomes back to earlier actions.

## Limitations

- **Observation is not causation.** Replay shows that a sequence is reactivated, but not that the reactivation is what makes the memory last. Causal tests include disrupting the ripples that carry replay (see [Sharp-wave ripples](../sharp-wave-ripples/index.md)).
- **Decoding depends on choices.** Reconstructing the order of cells depends on how place fields are estimated and on the statistical controls used. Conclusions depend on these choices.
- **Evidence is mostly from rodents in spatial tasks.** Replay in other species and tasks is less well characterised.
- **The function of replay is debated.** The common view assigns planning to forward replay and learning to reverse replay, while Mattar and Daw argue that one prioritised process can produce both. Which account is right is still debated.

## Connections

- **Brain.** Replay is carried by [sharp-wave ripples](../sharp-wave-ripples/index.md). The idea that replay trains the neocortex is the core of [Complementary Learning Systems](../../memory-learning/complementary-learning-systems/index.md), and the broader memory picture is on [Memory & Learning in the Brain](../../memory-learning/index.md).
- **Reward and value.** The evaluation idea links replay to the prediction-error signal in [Dopamine Reward Prediction Error](../../neuroscience/dopamine-reward-prediction-error/index.md).
- **Planning.** If replay simulates future routes or outcomes, it is related to the model-based control described on [Model-Based vs Model-Free Control](../../decision-reward/model-based-vs-model-free/index.md).
- **AI.** The machine counterpart is [experience replay](../experience-replay/index.md). Both reuse stored experience in a different order from the one in which it happened.

## Applications

- **Neuroscience research.** Replay is read out from recordings of place cells during rest and sleep, and used as a measure of memory processing in experiments that change sleep or rest. These are research tools.

## Open questions

- **Which events are replayed, and why?** Mattar and Daw's utility account is one candidate.
- **Do sleep and waking replay have the same function?** Their roles in consolidation and planning may differ.
- **How does replay change cortex?** The route from hippocampal replay to lasting cortical change is still under study.
- **Does replay in humans look like replay in rodents?** Evidence is growing, but it is harder to obtain.

## References

### Seminal papers

- Foster, D. J. & Wilson, M. A. (2006). Reverse replay of behavioural sequences in hippocampal place cells during the awake state. *Nature* 440, 680–683. https://doi.org/10.1038/nature04587 — Shows that place-cell sequences replay in reverse order during waking rest after running in rats.
- Wilson, M. A. & McNaughton, B. L. (1994). Reactivation of hippocampal ensemble memories during sleep. *Science* 265, 676–679. https://doi.org/10.1126/science.8036517 — Reports that patterns of hippocampal place-cell activity from waking experience reactivate during sleep.
- Skaggs, W. E. & McNaughton, B. L. (1996). Replay of neuronal firing sequences in rat hippocampus during sleep following spatial experience. *Science* 271, 1870–1873. https://doi.org/10.1126/science.271.5257.1870 — Reports replay of place-cell firing sequences during sleep after spatial experience.
- Diba, K. & Buzsáki, G. (2007). Forward and reverse hippocampal place-cell sequences during ripples. *Nature Neuroscience* 10, 1241–1242. https://doi.org/10.1038/nn1961 — Reports that place-cell sequences run both forward and in reverse during sharp-wave ripples.
- Mattar, M. G. & Daw, N. D. (2018). Prioritized memory access explains planning and hippocampal replay. *Nature Neuroscience* 21, 1609–1617. https://doi.org/10.1038/s41593-018-0232-z — Proposes that replay is ranked by utility, explaining forward planning and reverse replay in simulated navigation.

### Surveys and textbooks

- Davidson, T. J., Kloosterman, F. & Wilson, M. A. (2009). Hippocampal replay of extended experience. *Neuron* 63, 497–507. https://doi.org/10.1016/j.neuron.2009.07.027 — Reports that replay of long runs through a large environment is decoded with high fidelity, in forward and reverse order.
- Wittkuhn, L. et al. (2021). Replay in minds and machines. *Neuroscience & Biobehavioral Reviews* 129, 367–388. https://doi.org/10.1016/j.neubiorev.2021.08.002 — Reviews replay in brains and in machine learning, comparing the two fields.
