---
status: complete
last_reviewed: 2026-10-28
related:
  - society/interpretability
  - brain-mind/neuroai
tags:
  - interpretability
  - neuroscience
  - representations
aliases:
  - 表徵相似度分析
  - RSA
  - Representational similarity analysis
---

# Representational similarity analysis

!!! info "Part of Probing classifiers"
    This method page belongs to [Probing classifiers and representation analysis](probing.md). It explains the method in detail; the parent page compares it with the other probing methods.

Representational similarity analysis (RSA) compares two systems, such as a brain region and a network layer, by the structure of their responses to the same stimuli rather than by matching individual units. Kriegeskorte, Mur and Bandettini (2008) proposed the framework for systems neuroscience, and it is now also used to compare artificial networks with brains.

## Problem

Neural recordings and network activations come in different formats, with different numbers of units, so they cannot be compared unit by unit. The problem is to compare them on a common footing that does not require the units to correspond.

## Core idea

For each system, compute the dissimilarity between every pair of stimulus responses, which gives a representational dissimilarity matrix (RDM). Two systems are similar if their RDMs have similar structure, whatever the number of units in each. The comparison is therefore made between the geometries of the representations.

## Equation

For responses $r_i$ and $r_j$ to stimuli $i$ and $j$, a common choice of dissimilarity is one minus the correlation between the response patterns:

$$
\mathrm{RDM}_{ij} = 1 - \mathrm{corr}(r_i, r_j).
$$

Two systems are compared by correlating the upper triangles of their RDMs.

## Animated walkthrough

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
  <div style="width:640px;min-width:640px">
    <img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/rsa-pairwise-rdm-still.svg" width="640" height="360" data-motion-src="../../assets/concept-animations/rsa-pairwise-rdm-motion.svg" data-still-src="../../assets/concept-animations/rsa-pairwise-rdm-still.svg" alt="The same four stimuli have two-dimensional and three-dimensional responses; highlighted pairs fill both symmetric RDM entries with matching Euclidean distances.">
  </div>
</div>

[Open continuous SVG animation](../../assets/concept-animations/rsa-pairwise-rdm-motion.svg) · [View GitHub-safe static preview](../../assets/concept-animations/rsa-pairwise-rdm-still.svg).

The orange outlines select the same stimulus pair in both systems. Each pair populates two symmetric entries of its RDM. This example uses Euclidean distance rather than the correlation dissimilarity above: the systems encode each stimulus as $(x,y)$ and $(3,x+1,y+4)$, respectively. The six off-diagonal upper-triangle distances in AB, AC, AD, BC, BD, CD order are 1, 2, √5, √5, 2, 1 in both systems. The diagonal is zero and is excluded from the comparison; the upper triangles are identical, so their Pearson correlation is 1. This shows how the geometry can match despite different numbers of units and different coordinate values. It does not establish that the two systems implement the same computation. The reveal order is merely an accounting traversal, not the temporal evolution of a network. The coordinates and distances are synthetic, not neural recordings or model measurements.

On MkDocs, **Play/Pause** (Tab, then Enter or Space) switches between the animation and the complete static result; restarting begins a new loop. Narrow screens can scroll horizontally, and reduced-motion readers start with the still figure.

*Original instructional artwork, CC BY-SA 4.0.*

## Results

Kriegeskorte et al. present RSA as a framework for comparing systems through their response geometry. The paper's contribution is the method and its use for comparison, not a single measured effect. Later work applies the same comparison to artificial networks, where the question is whether a layer's geometry matches a brain region's.

## Limitations

- **Stimulus dependence.** The RDM is only defined for the stimuli used, so conclusions depend on the chosen stimulus set.
- **Metric choice.** The dissimilarity measure affects which structure is visible, and different choices can give different answers.
- **Similarity is not mechanism.** Two representations can share geometry without computing the same function.

## Connections

RSA is a geometric alternative to the single-label [linear probes](linear-probes.md) and to the [control tasks](control-tasks.md) that check them. It belongs to the same family of representation analyses as [probing](probing.md). Its origins are in systems neuroscience, which connects to the [neuroAI](../../brain-mind/neuroai/index.md) comparison of artificial and biological networks. Work on linear geometry in language models (Park et al., 2023) asks a related question about concept directions.

## Applications

- Comparing the representations of a vision model with the responses of visual cortex to the same images.
- Checking whether two trained networks organise the same inputs similarly, regardless of architecture.
- Tracking how the geometry of a language model's layers changes across training.

## Open questions

- How should the stimulus set be chosen so that RSA results generalise beyond it?
- Which dissimilarity measure best matches the question being asked?
- When does shared geometry imply a shared computation, and when does it not?

## References

### Seminal papers

- Kriegeskorte, N., Mur, M. & Bandettini, P. (2008). Representational similarity analysis – connecting the branches of systems neuroscience. *Frontiers in Systems Neuroscience*, 2. https://doi.org/10.3389/neuro.06.004.2008 — Defines RSA for comparing systems through the geometry of their responses.
- Alain, G. & Bengio, Y. (2016). Understanding intermediate layers using linear classifier probes. arXiv:1610.01644. https://arxiv.org/abs/1610.01644 — A different way to read the layers of a network, against which RSA is often compared.
- Park, K., Choe, Y. J. & Veitch, V. (2023). The Linear Representation Hypothesis and the Geometry of Large Language Models. arXiv:2311.03658. https://arxiv.org/abs/2311.03658 — Studies concepts as linear directions in a language model's representation space, and the inner product that gives them geometric meaning.

### Surveys and textbooks

- Belinkov, Y. (2022). Probing Classifiers: Promises, Shortcomings, and Advances. *Computational Linguistics*, 48(1), 207–219. https://doi.org/10.1162/coli_a_00422 — Reviews probing, one of the main tools for comparing representations with other systems.
- Hewitt, J. & Liang, P. (2019). Designing and Interpreting Probes with Control Tasks. *Proceedings of EMNLP-IJCNLP 2019*. https://doi.org/10.18653/v1/D19-1275 — Shows the need for controls when interpreting how well a representation matches a property.
