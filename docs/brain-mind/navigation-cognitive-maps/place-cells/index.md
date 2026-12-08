---
status: complete
last_reviewed: 2026-10-28
tags:
- neuroscience
- navigation
- memory
aliases:
  - 位置細胞
  - Place cells
  - Place cell
  - 認知地圖假說
---

# Place cells and the cognitive-map hypothesis (O'Keefe & Dostrovsky, 1971)

Place cells are hippocampal neurons that fire strongly when an animal is in one particular part of an environment. O'Keefe and Dostrovsky (1971) reported unit recordings from freely moving rats and proposed that the hippocampus holds a spatial map, which gives a neural side to Tolman's cognitive-map idea.

This page is part of [Spatial Navigation and Cognitive Maps](../index.md). It covers one method in detail. The wider picture, including head-direction cells and grid-like units, is on that page.

## Overview

Imagine walking through a room. Some hippocampal neurons become active only when you stand in one spot, and each neuron has a different spot. Together, these neurons could tell the brain where the animal is, and that information could be used to plan a route. The 1971 paper reports unit activity from a rat moving freely in an environment, and its title proposes that the hippocampus is a spatial map.

## Key concepts

- **Place field**: the region of an environment where a place cell fires.
- **Spatial map**: a representation in which the population activity tracks where the animal is.
- **Cognitive map**: Tolman's (1948) term for a map-like representation of an environment, used for flexible behaviour such as finding a new route.
- **Remapping**: a change in which place cells fire, and where, when the environment changes.

## Problem

By the early 1970s, the hippocampus was linked to memory and behaviour, but the question was whether its activity carried spatial information. If it did, the hippocampus could be the neural substrate of a cognitive map. The 1971 paper addressed this with unit recordings from a freely moving rat.

## Core idea

The 1971 paper's title states the proposal: the hippocampus is a spatial map, supported by preliminary unit activity from freely moving rats. The proposal links to Tolman's (1948) cognitive-map idea. If many units are tuned to different places, together they could encode the animal's position and support navigation. The idea is about population coding: a whole set of neurons, each tied to its own place, would carry the spatial information.

## Equation or algorithm

A common simple model describes a place cell's firing rate as a Gaussian bump around a preferred location \(c\):

$$
f(x) = r_{\max} \exp\left(-\frac{\lVert x - c \rVert^{2}}{2\sigma^{2}}\right)
$$

where \(x\) is the animal's position, \(r_{\max}\) is the peak rate, and \(\sigma\) sets the width of the place field. This is a simplified description used in modelling. Real place fields vary in shape and size, and the paper itself is the primary source for the observations.


### Animated place-field walkthrough

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-firing-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-firing-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-firing-still.svg" alt="A position marker moves through three Gaussian place fields while the corresponding normalized firing-rate bars change">

*Original teaching animation (CC BY-SA 4.0).* The orange marker follows a continuous loop; the blue, teal and purple bars show the instantaneous **normalized** Gaussian tuning of three independent model place cells, with $r_i(x)/r_{\max}=\exp(-\lVert x-c_i\rVert^2/(2\sigma^2))$ and $\sigma=49$ arbitrary diagram units. These curves illustrate location tuning, **not observed spikes, firing-rate recordings, remapping, or a navigation experiment**. On MkDocs, use Play/Pause; the [GitHub-readable static preview](../../../assets/concept-animations/place-cell-firing-still.svg) remains available when motion is disabled.

### Rate and global remapping

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-remapping-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-remapping-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-remapping-still.svg" alt="Three panels sample two place-field curves at the same moving position: the reference, unchanged centers with different peak rates, and changed centers with different peak rates">

*Original teaching animation (CC BY-SA 4.0).* The orange cursor samples identical positions in all three contexts. The blue filled dot and teal ring show two cells' normalized activities. The reference field centers are 1 and 3, with peak rates of 1 each. In the rate-remapping example the centers stay fixed but the peaks become 0.5 and 0.75. In the global-remapping example the centers exchange positions and the peaks become 0.75 and 0.5 (for A and B, respectively). At position 1 the activity pair is (1, 0), (0.5, 0), and (0, 0.5), respectively. Leutgeb et al. (2005) distinguished changes in firing rates with preserved field locations from a reorganization of locations and rates. The curves here are deliberately triangular, with half-width 2 in arbitrary position units, not fitted neural data. Exchanging two fields is only a schematic example of spatial reorganization, not a claim that global remapping is a simple swap or that this two-cell toy establishes statistical independence. The cursor sweeps fixed response curves; it does not simulate the temporal dynamics of a context switch. Use Play/Pause on MkDocs or the [GitHub-readable static preview](../../../assets/concept-animations/place-cell-remapping-still.svg).

### Decoding position from population activity

<img data-source-asset-urls src="../../../assets/concept-animations/place-cell-population-decoding-still.svg" data-motion-src="../../../assets/concept-animations/place-cell-population-decoding-motion.svg" data-still-src="../../../assets/concept-animations/place-cell-population-decoding-still.svg" alt="The orange position cursor samples two complementary linear tuning curves, updates two firing-rate bars and moves an activity-weighted position estimate along the lower axis">

*Original teaching animation (CC BY-SA 4.0).* Encoding maps a position to activities; decoding estimates the position from those activities. For a one-dimensional track from 0 to 4, take field centers at 0 and 4 and complementary rates $r_A=1-x/4$ and $r_B=x/4$. The scaled population-vector decoder is the activity-weighted mean of the centers: $\hat{x}=(0r_A+4r_B)/(r_A+r_B)$. At position 1 the rates are 0.75 and 0.25, so the decoded position is 1. At position 3 they are 0.25 and 0.75, giving 3. Zhang et al. (1998) discuss reconstruction from place-cell populations, including scaled positional vectors. The orange output marker follows the weighted mean computed by this toy model, not a separate measured trajectory. Exact recovery here follows from the chosen complementary curves and noiseless rates; real decoding need not be exact, and the formula is undefined if total activity is zero. Values are illustrative, not recorded spikes or experimental errors. Use Play/Pause on MkDocs or the [GitHub-readable static preview](../../../assets/concept-animations/place-cell-population-decoding-still.svg).

Focus each figure viewport with Tab, then use Left/Right to scroll; playback controls remain visible.

## Results

O'Keefe and Dostrovsky (1971) present preliminary evidence from unit activity in the freely moving rat, in support of the proposal that the hippocampus is a spatial map. The report is preliminary, and its claims are limited to the cells and environments the authors studied.

Later work added two points that matter for the map idea. Place cells are part of a wider circuit that includes a second population, grid-like units in the entorhinal cortex (Moser et al., 2008). Grid-like units are covered on the [grid-like units page](../../neuroai/grid-like-units/index.md). And the hippocampus may represent space as a predictive map rather than a simple location code (Stachenfeld et al., 2017).

## Limitations

- **Preliminary report.** The 1971 paper is an early, preliminary report, and its claims are limited to the animals and environments it describes. Later work tested the claims more widely.
- **Location is not all of it.** Place cells may carry information beyond location, and later models include landmark-like and other non-spatial signals. The [Tolman–Eichenbaum Machine](../tolman-eichenbaum-machine/index.md) proposes such a model (Whittington et al., 2020).
- **Stability and remapping.** Whether place fields stay stable or change, and why, is part of the model comparison. The TEM model predicts that remapping is structured rather than random.

## Connections

- **Cognitive map**: place cells are the best-known neural candidate for the cognitive map. See [Spatial Navigation and Cognitive Maps](../index.md).
- **Successor representation**: a predictive map in the hippocampus can be read as an SR over space. See [Successor representation](../successor-representation/index.md).
- **Memory**: place cells replay recent experience during rest and sleep, which links spatial coding to memory. See [Memory & Learning in the Brain](../../memory-learning/index.md).
- **AI**: place-cell maps inspired discussions of learned world models in agents. See [World Models & Embodied AI](../../../theory/models/world-models/index.md).

## Applications

- **Neuroscience of navigation**: place cells are the reference point for studying how the hippocampus represents space.
- **Predictive maps**: Stachenfeld et al. (2017) use the predictive-map view to connect place cells to reinforcement learning. The link to planning and to [Model-Based vs Model-Free Control](../../decision-reward/model-based-vs-model-free/index.md) is discussed there.

## Open questions

- **What drives place fields?** How much of a place field comes from landmarks, self-motion or internal state is still debated.
- **Map or predictive map?** Whether place cells encode position itself or the future states expected from it is an open question (Stachenfeld et al., 2017).
- **How is the map used?** Place cells provide the spatial code, but how that code supports planning and novel routes is still being studied (Behrens et al., 2018).

## References

### Seminal papers

- O'Keefe, J. & Dostrovsky, J. (1971). The hippocampus as a spatial map. Preliminary evidence from unit activity in the freely-moving rat. *Brain Research*. https://doi.org/10.1016/0006-8993(71)90358-1 — Preliminary evidence from unit activity in a freely moving rat, with the proposal, in its title, that the hippocampus is a spatial map.
- Tolman, E. C. (1948). Cognitive maps in rats and men. *Psychological Review*. https://doi.org/10.1037/h0061626 — Introduces the term "cognitive map" in a paper on rats and people, the idea that place-cell research later took up.
- Stachenfeld, K. L., Botvinick, M. M. & Gershman, S. J. (2017). The hippocampus as a predictive map. *Nature Neuroscience*. https://doi.org/10.1038/nn.4650 — Proposes, drawing on reinforcement learning, that hippocampal place cells carry a predictive map rather than a purely spatial one.

- Leutgeb, S. et al. (2005). Independent codes for spatial and episodic memory in hippocampal neuronal ensembles. *Science*, 309(5734), 619–623. https://doi.org/10.1126/science.1114037 — Contrasts rate changes at stable field locations with reorganization of both spatial firing locations and rates.
- Zhang, K., Ginzburg, I., McNaughton, B. L. & Sejnowski, T. J. (1998). Interpreting neuronal population activity by reconstruction: unified framework with application to hippocampal place cells. *Journal of Neurophysiology*, 79(2), 1017–1044. https://doi.org/10.1152/jn.1998.79.2.1017 — Compares population-vector and other reconstruction methods for hippocampal place-cell recordings.

### Surveys and textbooks

- Behrens, T. E. J. et al. (2018). What Is a Cognitive Map? Organizing Knowledge for Flexible Behavior. *Neuron*. https://doi.org/10.1016/j.neuron.2018.10.002 — Reviews evidence that map-like representations seen in space may be an instance of general mechanisms for organising knowledge.
- Moser, E. I., Kropff, E. & Moser, M.-B. (2008). Place Cells, Grid Cells, and the Brain's Spatial Representation System. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.neuro.31.061307.090723 — Reviews how place cells and grid cells, as parts of one circuit, may represent places and routes during behaviour and memory.
