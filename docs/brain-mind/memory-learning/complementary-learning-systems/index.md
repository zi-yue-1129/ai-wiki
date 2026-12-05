---
status: complete
last_reviewed: 2026-10-28
---

# Complementary learning systems (McClelland, McNaughton & O'Reilly, 1995)

The brain learns with two systems that complement each other: a fast hippocampal store for individual episodes and a slow neocortical learner that builds general knowledge, linked by replay.

## Overview

A learning system faces a dilemma. To remember a new experience, it must change its connections quickly. To learn general knowledge from many experiences, it must change them slowly, so that each new item does not overwrite what is already known. The brain seems to solve this with two structures. The hippocampus learns new episodes quickly. The neocortex learns slowly and gradually absorbs what the hippocampus has stored. McClelland, McNaughton and O'Reilly (1995) argued that this division is not an accident: it is the only arrangement that avoids catastrophic interference while still allowing rapid learning.

The theory has become a standard reference point in memory research, and it is also the source of the idea of replay in machine learning. It is one of the main accounts of how memory is organised over time, and it complements the evidence from patients and from long-term potentiation.

## Key concepts

- **Hippocampus**: a brain region that learns rapidly and stores episodes. In the theory it uses sparse, pattern-separated codes, so that similar experiences are represented by distinct patterns.
- **Neocortex**: the outer layer of the cerebral cortex. In the theory it learns slowly, with distributed, overlapping codes, and extracts shared structure across episodes.
- **Catastrophic interference**: the loss of earlier learning when a network is trained on new items without mixing in the old ones.
- **Interleaved learning**: training on a mixture of old and new items, rather than on new items alone.
- **Replay**: the reactivation of stored activity patterns, which in the hippocampus allows the neocortex to be trained on past experiences.

## Problem

Why does the brain need both a hippocampus and a neocortex? If a single network learned new items quickly, why would it erase what it had learned before? Connectionist models trained with standard learning methods showed this problem clearly: when a network learned new material in sequence, it forgot the old material. The 1995 paper asked what structure a learning system needs to avoid this while still being able to learn new things fast.

## Core idea

The complementary learning systems (CLS) framework proposes two learning systems with opposite properties. The hippocampus stores each new item quickly, with sparse codes that keep items apart so they do not interfere. The neocortex learns slowly. Its codes are distributed and overlapping, which lets it find structure shared across many items, but it changes too much if it learns new items in isolation.

Replay links the two. The hippocampus reactivates recently stored patterns, and these reactivations are used to train the neocortex together with other, older material. Each reactivation changes the cortical connections only a little, so the neocortex can absorb new information without overwriting its structured knowledge. Over time, memories become less dependent on the hippocampus. O'Reilly et al. (2014) summarise the framework as the hippocampus being a sparse, pattern-separated system for rapid learning of episodic memories, and the neocortex being a distributed, overlapping system that gradually integrates across episodes to extract latent semantic structure.

## Equation or algorithm

The 1995 paper uses connectionist simulations rather than a single equation. The procedure can be written as steps:

1. Encode each new episode quickly in the hippocampal store, using sparse codes that keep it separate from other episodes.
2. During rest and sleep, reactivate stored hippocampal patterns, so that they can be replayed to the neocortex.
3. Train the neocortical network on a mixture of replayed old items and new items, rather than on new items alone.
4. Use a slow learning rate in the neocortex, so that each update changes its weights only a little.
5. As consolidation proceeds, rely less on the hippocampus for recall of the items the neocortex has absorbed.

A generic way to write the neocortical update is $w \leftarrow w - \eta_{\text{ctx}} \nabla_w L(\mathcal{B})$, where $\eta_{\text{ctx}}$ is small and the batch $\mathcal{B}$ mixes old and new items. This is a gradient-descent notation used to illustrate the idea, not an equation copied from the paper.

### Fast storage versus slow integration

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/cls-fast-slow-replay-still.svg" data-motion-src="../../../assets/concept-animations/cls-fast-slow-replay-motion.svg" data-still-src="../../../assets/concept-animations/cls-fast-slow-replay-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="The store receives 2, 4, and 6 as distinct records. Each replay moves the shared weight toward the recorded target, producing 0, 0.5, 1.375, and 2.53125.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not measured model results. [GitHub-readable still](../../../assets/concept-animations/cls-fast-slow-replay-still.svg).*

Consider a toy learner with a separate exact record for each arriving scalar and a single shared parameter. Start at 0 and replay targets 2, 4, 6 once each, using the update w ← 0.75w + 0.25y (gradient descent on half squared error with learning rate 0.25). Each record becomes available immediately; the shared parameter changes only after replay, from 0 to 0.5, 1.375 and 2.53125. The moving marker represents data transfer, and the chart connects discrete updates for readability. The shared weight is neither a copy of every episode nor the arithmetic mean after one pass. This deliberately restricted artificial example illustrates separate storage and integration timescales, not a quantitative model of hippocampal or cortical activity. The updated CLS theory also permits rapid integration when new information agrees with existing structure (Kumaran et al., 2016, in References).

### Replay order at finite learning rates

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/cls-replay-order-still.svg" data-motion-src="../../../assets/concept-animations/cls-replay-order-motion.svg" data-still-src="../../../assets/concept-animations/cls-replay-order-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two sequences use A=0 and B=1 twice each. Starting at 0.5, blocked AABB ends at 0.78125, interleaved ABAB ends at 0.65625. The dashed line is the equal-task optimum 0.5.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not measured model results. [GitHub-readable still](../../../assets/concept-animations/cls-replay-order-still.svg).*

Take two targets A = 0 and B = 1, with a shared scalar initially 0.5 and step size 0.5 for half squared error. Each sample update is w ← (w + y)/2. Both sequences visit the same multiset of samples, but AABB produces 0.5 → 0.25 → 0.125 → 0.5625 → 0.78125; ABAB produces 0.5 → 0.25 → 0.625 → 0.3125 → 0.65625. The dashed line marks 0.5, the minimizer of the equal-weight average of the two losses. The interleaved sequence ends closer to that optimum in this example; it does not eliminate order effects. The sample outline indicates the active update, and the path interpolates between discrete parameter values. This is a finite-step optimization illustration of interleaving, not a biological measurement or a general guarantee about replay. See the original CLS simulations and the 2016 update in References.

### Pattern separation: overlap and associative interference

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/cls-key-overlap-still.svg" data-motion-src="../../../assets/concept-animations/cls-key-overlap-motion.svg" data-still-src="../../../assets/concept-animations/cls-key-overlap-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="The query and key A stay at (1,0). Key B moves from (0,1) to (1,1), raising its dot product with the query from zero to one. The retrieved value changes from A to A plus B.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not measured model results. [GitHub-readable still](../../../assets/concept-animations/cls-key-overlap-still.svg).*

A simple linear associative memory illustrates why reducing overlap between stored codes can reduce interference. Let the keys be kA = (1, 0) and kB = (r, 1), with 0 ≤ r ≤ 1, and let vA and vB be independent unit value vectors. Store the sum of their outer products, M = vA kAᵀ + vB kBᵀ. Query with q = kA. The readout is Mq = vA + r vB: the correct association has coefficient 1, while the other contributes r. The animation sweeps r continuously; the dashed marker shows the orthogonal starting key, and the still shows r = 1. These are unnormalized keys, so r is a dot product, not cosine similarity or a probability. The example isolates cross-talk in a linear memory; it does not implement dentate gyrus coding, establish a universal interference bound, or describe measured neural activity. See O'Reilly et al. (2014) and Kumaran et al. (2016, Box 3) in References for the pattern separation hypothesis.

### Pattern completion: recall from a partial cue

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/cls-partial-cue-still.svg" data-motion-src="../../../assets/concept-animations/cls-partial-cue-motion.svg" data-still-src="../../../assets/concept-animations/cls-partial-cue-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Stored patterns A=1100 and B=1011 initially match the single observed bit equally. When bit three is revealed as zero, A matches both observed bits and B matches one. Recalled A fills the unobserved bits, marked by dashed outlines.">
</div>

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not measured model results. [GitHub-readable still](../../../assets/concept-animations/cls-partial-cue-still.svg).*

Consider two stored binary patterns, A = 1100 and B = 1011. A cue of 1??? has one matching observed bit for each candidate, so this toy decoder waits rather than breaking a tie arbitrarily. When the third bit is observed to be zero (1?0?), A has two matches and B one. Select the unique maximum and copy A to fill the missing second and fourth bits. The solid blue cells are observations; dashed cells are inferred from the selected memory. A question mark is missing evidence, not a zero. Counting matches only at observed positions is equivalent to minimizing Hamming distance restricted to those positions. A wrong or ambiguous cue can still retrieve the wrong memory or no unique memory. This is a deterministic nearest-template analogy, not a recurrent CA3 attractor simulation. Kumaran et al. (2016, Box 3, in References) discuss pattern separation and completion as complementary computations in the hippocampus.

## Results

The 1995 paper reports simulations of sequential and interleaved training. When a network learned new facts in sequence, without mixing in old material, it acquired the new facts quickly, but its performance on existing knowledge deteriorated sharply. This is catastrophic interference. When the new facts were added to the full training set, so that they were mixed with ongoing examples, the network learned them more slowly, caused little interference, and integrated them with its existing structured knowledge. The paper also compares its network with human learners on a paradigm in which two lists are learned in sequence. The network lost the first list almost entirely, while people retained much of it.

Support for the replay part of the account comes from neural recordings. Wilson and McNaughton (1994) recorded large ensembles of hippocampal place cells in three rats during spatial tasks and during subsequent slow-wave sleep. Cells that fired together during behaviour fired together more often in the sleep that followed, and this effect declined gradually over each sleep session. The authors suggest that this reflects synaptic change during waking experience, and that information acquired during behaviour is re-expressed in the hippocampus during sleep.

O'Reilly et al. (2014) review the framework's fate over the following decades and conclude that empirical data over about fifteen years have generally confirmed its key principles.

## Limitations

CLS is a conceptual framework supported mostly by simulations and by a limited set of experimental results. The networks in the simulations are much simpler than the cortex, and the division of labour between the two systems is a hypothesis about how the brain is organised, not a fact that has been measured directly. The framework says little about how replay is chosen, which items should be replayed, and how sleep and waking experience contribute.

The theory has also been revised. O'Reilly et al. (2014) discuss how the hippocampus contributes to both encoding and recall, and how the two systems interact. Kumaran, Hassabis and McClelland (2016) revisit the framework in the light of modern learning systems, and their title asks which learning systems intelligent agents need. Their revision shows that the 1995 account is a starting point rather than a finished theory.

Finally, the framework emphasises retention of learned knowledge, while other work argues that forgetting can help. Richards and Frankland (2017) argue that transience, meaning forgetting, supports flexible decisions and generalisation, so a learning system needs both persistence and forgetting. This does not contradict CLS, but it changes what the neocortical store is for.

## Key methods

Three landmark alternatives explain how memories are organised over time:

- [Medial temporal lobe lesions (Scoville & Milner, 1957)](../medial-temporal-lesions/index.md): patient evidence that the hippocampus is needed to form new memories. CLS is the best-known explanation of that evidence.
- [Long-term potentiation (Bliss & Lømo, 1973)](../long-term-potentiation/index.md): a cellular mechanism for strengthening synapses, which the CLS framework does not specify and can be combined with.
- Standard consolidation: memories depend on the hippocampus at first and become independent of it over time, without the specific division of labour that CLS proposes.

## Connections

- Parent topic: [Memory & Learning in the Brain](../index.md)
- Other method on this topic: [Medial Temporal Lobe Lesions](../medial-temporal-lesions/index.md)
- Other method on this topic: [Long-Term Potentiation](../long-term-potentiation/index.md)
- Machine learning: replay in continual learning is the direct descendant of the interleaving idea. See [Replay and memory in continual learning](../../../theory/paradigms/continual/replay-and-memory/index.md) and the wider [continual learning](../../../theory/paradigms/continual/index.md) paradigm, which deals with catastrophic forgetting.
- Sparse codes: the pattern separation that the theory attributes to the hippocampus is discussed in [Sparse coding](../../computational-neuroscience/sparse-coding/index.md).

## Applications

- **Replay in machine learning.** Replay buffers and rehearsal are standard tools in continual learning, where a network learns new tasks without forgetting old ones. The CLS account is often cited as the origin of this idea, and the continual learning pages describe the methods.
- **Memory design for AI systems.** The split between a fast episodic store and slow, shared weights is a common design pattern in systems that combine retrieval from external memory with a trained model. This is a design analogy rather than evidence about brains.
- **Understanding amnesia.** Patients with hippocampal damage can learn new skills but cannot form new episodic memories, which fits the division of labour the theory proposes. See the [medial temporal lobe lesions](../medial-temporal-lesions/index.md) page.

## Open questions

- How does replay select which memories to reactivate, and does the selection depend on importance, novelty or emotional salience?
- How much of the neocortical transfer happens during sleep and how much during waking rest?
- Does the hippocampus keep a full copy of each episode, or only an index that points to cortical traces? The answer changes how the two systems divide the work.
- How should persistence and forgetting be balanced across systems, as Richards and Frankland (2017) propose, and does the CLS framework need a forgetting mechanism?

## References

### Seminal papers

- McClelland, J. L., McNaughton, B. L. & O'Reilly, R. C. (1995). Why there are complementary learning systems in the hippocampus and neocortex: Insights from the successes and failures of connectionist models of learning and memory. *Psychological Review*. https://doi.org/10.1037/0033-295X.102.3.419 — The original CLS theory, with simulations showing catastrophic interference in sequential learning and its avoidance with interleaved training.
- Wilson, M. A. & McNaughton, B. L. (1994). Reactivation of hippocampal ensemble memories during sleep. *Science*. https://doi.org/10.1126/science.8036517 — Recordings in rats showing that hippocampal cells active during behaviour fire together more often in later sleep, supporting the replay part of the account.

### Surveys and textbooks

- O'Reilly, R. C., Bhattacharyya, R., Howard, M. D. & Ketz, N. (2014). Complementary learning systems. *Cognitive Science*. https://doi.org/10.1111/j.1551-6709.2011.01214.x — Review of the framework's core ideas and their support over fifteen years, covering encoding, recall, consolidation and hippocampus–neocortex interaction.
- Kumaran, D., Hassabis, D. & McClelland, J. L. (2016). What learning systems do intelligent agents need? Complementary learning systems theory updated. *Trends in Cognitive Sciences*. https://doi.org/10.1016/j.tics.2016.05.004 — A revision of the CLS theory that asks which learning systems intelligent agents need, in the context of replay and deep learning.
- Frankland, P. W. & Bontempi, B. (2005). The organization of recent and remote memories. *Nature Reviews Neuroscience*. https://doi.org/10.1038/nrn1607 — Review of how recent and remote memories are organised across the hippocampus and the cortex over time.
- Richards, B. A. & Frankland, P. W. (2017). The persistence and transience of memory. *Neuron*. https://doi.org/10.1016/j.neuron.2017.04.037 — Argues that forgetting supports flexible decisions and generalisation, so memory should be seen as a balance of persistence and transience.
