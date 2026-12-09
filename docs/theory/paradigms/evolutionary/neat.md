---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/paradigms/evolutionary
  - theory/models/mlp
tags:
  - evolutionary
  - neuroevolution
aliases:
  - NEAT
  - NeuroEvolution of Augmenting Topologies
  - 神經演化增生拓撲
---

# NEAT

NEAT evolves a neural network's connection weights and its topology together. It starts from minimal networks with no hidden nodes and adds nodes and connections over generations. Stanley and Miikkulainen (2002) introduced it with two mechanisms that make structural change workable: historical markings, which align genes across genomes, and speciation, which protects a new structure until it has been tuned. Part of [Evolutionary & Swarm Intelligence](index.md).

## Overview

Earlier neuroevolution methods fixed the network's topology in advance and evolved only the weights. NEAT treats the structure as part of the search, so networks grow only as complex as the task needs.

## Problem

Two obstacles make evolving topologies hard. The first is the competing conventions problem: two parents can encode the same function with hidden nodes in different orders, so crossover between them can destroy the function. The second is that a new structure usually lowers fitness at first, because a freshly added node has not been tuned yet. Selection then removes it before it can improve.

## Core idea

Each gene carries an innovation number, a global id given to each new structural mutation. Genes with the same number are matched during crossover even when they sit in different positions, so parents are aligned by their history rather than by position. Genomes are grouped into species by the similarity of their genes, and fitness is shared within each species. A new structure therefore competes mainly with similar networks and survives while it is tuned.

## Algorithm

A genome is a list of node genes and connection genes. Each connection gene records its input, output, weight, an enabled flag and an innovation number. Mutations change a weight, add a connection between two nodes that are not yet linked, or split an existing connection by inserting a node.

Crossover aligns the two genomes by innovation number. Matching genes are inherited at random from either parent, and excess or disjoint genes come from the fitter parent. The paper measures how far two genomes are apart with a compatibility distance,

\[
\delta = \frac{c_1 E}{N} + \frac{c_2 D}{N} + c_3 \bar W,
\]

where \(E\) and \(D\) count excess and disjoint genes, \(\bar W\) is the mean weight difference of matching genes, \(N\) is the size of the larger genome, and \(c_1, c_2, c_3\) are coefficients. Genomes whose distance falls below a threshold are placed in the same species.


### Worked example: align genes before computing distance

Innovation numbers identify shared history, not positions in a list. Matching IDs occur in both parents. An unmatched ID is disjoint unless it is beyond the other parent's largest ID, in which case it is excess.[^alignment] Consider these **schematic connection-gene lists**; node and endpoint fields are omitted:

| Innovation ID | A weight | B weight | Classification |
|---|---|---|---|
| 1 | 0.5 | 0.7 | Matching |
| 2 | 1.0 | — | Disjoint |
| 3 | — | 0.2 | Disjoint |
| 4 | −1.0 | −0.6 | Matching |
| 5 | — | 0.8 | Disjoint |
| 6 | 0.3 | — | Disjoint |
| 7 | — | −0.2 | Excess |

There are two matches, four disjoint genes and one excess gene. Count genes rather than unused numbers between IDs. The larger list has five genes, so its size is 5, not its largest innovation number, 7. The absolute weight gaps at the two matches are 0.2 and 0.4, giving

$$
\bar W=\frac{0.2+0.4}{2}=0.3.
$$

For the **illustrative** coefficients $c_1=c_2=1$ and $c_3=0.4$, normalising by the larger genome uses $N=5$. The original paper also permits $N=1$ when both genomes have fewer than 20 genes.[^alignment] The two conventions give:

$$
\begin{aligned}
\delta_{N=5}&=\frac{1+4}{5}+0.4(0.3)=1.12,\\
\delta_{N=1}&=1+4+0.4(0.3)=5.12.
\end{aligned}
$$

A threshold of 3 would accept this pair under the first convention and reject it under the second. The normalisation rule must therefore be specified together with the coefficients and threshold. This is a pairwise compatibility calculation, not a complete population-clustering example.

For crossover, additionally assume that A is **strictly fitter**, every listed gene is enabled, and no mutation follows. The child retains IDs 1, 2, 4 and 6: matching genes 1 and 4 can come from either parent, while A supplies its unmatched genes 2 and 6. B-only genes 3, 5 and 7 are omitted. These are inherited historical IDs, not newly assigned mutation IDs.[^alignment]

The paper's compatibility comparison includes disabled genes too; an enabled-network drawing alone is not the complete genome ledger.[^alignment] All IDs and weights above are constructed teaching values, not a measured evolutionary result.

[^alignment]: Stanley and Miikkulainen (2002), in References, Sections 3.2–3.3: historical crossover, compatibility distance including disabled genes, and the optional small-genome normalisation. [Author-hosted full text](https://nn.cs.utexas.edu/downloads/papers/stanley.ec02.pdf).

## Animated walkthrough: add-node mutation

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../assets/concept-animations/neat-add-node-innovation-still.svg" data-motion-src="../../../assets/concept-animations/neat-add-node-innovation-motion.svg" data-still-src="../../../assets/concept-animations/neat-add-node-innovation-still.svg" alt="NEAT splits a connection, disables its historical gene and introduces a hidden node with two new innovation IDs" />
</div></div>

[Static GitHub and reduced-motion preview](../../../assets/concept-animations/neat-add-node-innovation-still.svg). On MkDocs, use **Play/Pause** (Tab and Enter or Space); the still shows both topologies and the post-mutation genome.

The left graph has a single enabled input-to-output connection with innovation ID **#3**. On the right, the *add-node* mutation **disables #3**, creates a hidden node, and introduces two enabled links with new innovation IDs **#8** and **#9**. The moving amber marker traces the new route after the structural edit. The ID values are invented to make historical marking visible; their particular magnitudes are not meaningful. This is **one mutation event, not a generational fitness or training trajectory**. In a full NEAT population, identical historical structural innovations share IDs for crossover alignment; each new structural innovation receives an appropriate innovation identifier. The underlying mechanism is described in Stanley and Miikkulainen (2002), already cited below.

*Original instructional animation and static fallback, CC BY-SA 4.0.*

### Trace a single add-node mutation

The following schematic gene edit is **one atomic mutation**, not three independent mutations:

1. Start with enabled connection **#3**, \(\mathrm{In}\to\mathrm{Out}\), weight \(w\).
2. Mark connection **#3 as disabled**; preserve its gene and innovation ID for future genome alignment.
3. Insert a new hidden node, with enabled **#8** (\(\mathrm{In}\to\mathrm{Hidden}\), weight 1) and **#9** (\(\mathrm{Hidden}\to\mathrm{Out}\), weight \(w\)). The two new innovation IDs denote distinct connections.

For an **identity** hidden activation and input \(x=0.8,w=1.4\), the original output is \(wx=1.12\), and the split route gives \(w(1x)=1.12\). This algebra explains the usual initial weight assignment but **does not guarantee function preservation for arbitrary nonlinear hidden activations**, biases, or subsequent weight mutations. The numbering and values are constructed; population-level historical bookkeeping is outside this one-genome illustration.



### Interactive experiment: mutation-state ledger

Step through **#3 disabled → hidden node inserted → #8 enabled → #9 enabled**; the sequence inspects one atomic structural mutation. Change the input \(x\), edge weight \(w\), or choose **Identity / tanh** for the inserted hidden node. Compare original \(wx\) with the split route \(w\phi(x)\): they coincide with an identity activation, but need not coincide for nonlinear activation. Controls support **Previous / Next, Play / Pause, Seek, speed and Reset** with keyboard operation; narrow screens can scroll the plot. IDs and numerical values are constructed, not experimental results. The still diagram and gene-edit list above remain available without JavaScript.

<div data-ewc-neat-lab="neat" data-locale="en"><p>JavaScript-free fallback: the preceding three-step gene-edit list describes the disabled historical edge and the two new enabled edges.</p></div>


## Key results

The original paper evaluates pole-balancing tasks and uses ablations to test historical crossover, protection of innovation, and incremental growth from minimal networks. These experiments concern complete evolving populations, not the single artificial edge split shown here; the animation and lab do not reproduce the paper's fitness or speed results.

## Limitations

- Each genome must be evaluated by running the task, so large populations are expensive.
- The compatibility coefficients and the species threshold are set by hand.
- The encoding is direct, so every connection is stored explicitly. This limits how far the method scales to very large networks.
- Gradient-based training is far more efficient for large networks. NEAT's main strength is in small networks and control problems.

## Connections

- [Evolutionary & Swarm Intelligence](index.md) is the overview where NEAT sits beside the other population methods.
- [Genetic algorithms](genetic-algorithms.md) and [genetic programming](genetic-programming.md) are the representation-based methods that NEAT extends to neural networks.
- [Multilayer perceptrons](../../models/mlp/index.md) are the fixed-topology networks that NEAT builds from, and that gradient training normally optimises.
- [Zeroth-order and evolutionary optimisation](../../optimization/zeroth-order-and-evolutionary.md) covers the continuous-parameter methods that evolve weights without changing structure.

## Applications

- Control problems with small networks, such as pole balancing and simulated robot controllers.
- Game-playing agents and other settings where the network is small and evaluation is cheap.

## Open questions

- Can innovation-based topology search scale to networks with millions of weights, or does it need an indirect encoding?
- Should the speciation threshold adapt during a run, rather than being fixed in advance?

## References

### Seminal papers

- Stanley, K. O. & Miikkulainen, R. (2002). Evolving Neural Networks through Augmenting Topologies. *Evolutionary Computation*, 10, 99–127. https://doi.org/10.1162/106365602320169811 — Introduces NEAT, with innovation numbers, speciation and growth from minimal networks.
- Stanley, K. O., Clune, J., Lehman, J. & Miikkulainen, R. (2019). Designing neural networks through neuroevolution. *Nature Machine Intelligence*, 1, 24–35. https://doi.org/10.1038/s42256-018-0006-z — Reviews neuroevolution methods, including the approach of evolving topology alongside weights.
- Real, E., Aggarwal, A., Huang, Y. & Le, Q. V. (2018). Regularized Evolution for Image Classifier Architecture Search. arXiv:1802.01548. https://arxiv.org/abs/1802.01548 — Evolves network architectures with tournament selection and ageing, as an alternative to speciation for large search spaces.

### Surveys and textbooks

- Eiben, A. E. & Smith, J. E. (2015). *Introduction to Evolutionary Computing*. Springer. https://doi.org/10.1007/978-3-662-44874-8 — Textbook covering the selection and variation operators that NEAT's reproduction builds on.
- Bäck, T. (1996). *Evolutionary Algorithms in Theory and Practice*. Oxford University Press. https://doi.org/10.1093/oso/9780195099713.001.0001 — Textbook on evolution strategies, genetic algorithms and their analysis, for readers who want the theory behind population search.

## Further learning

Optional pointers for readers who want to go further. These are not references.

- [NEAT-Python](https://neat-python.readthedocs.io/) is an open-source Python implementation of NEAT with documentation and examples.
