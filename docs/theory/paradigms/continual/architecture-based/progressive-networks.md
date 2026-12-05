---
status: draft
tags:
  - continual learning
  - progressive networks
  - parameter isolation
---

# Progressive Neural Networks

Progressive Neural Networks (PNNs) add a trainable column per new task, using learned lateral connections to features from frozen earlier columns.[^pnn] Old task functions are preserved if their inputs, paths and other state remain unchanged.

## Lateral feature transfer

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-lateral-transfer-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-lateral-transfer-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-lateral-transfer-still.svg" width="640" height="360" alt="Frozen A sends layer-one features to its own next layer and to the trainable second layer of B; B also sends its own features forward." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/pnn-lateral-transfer-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

For column $k$ at layer $i$, the basic construction (biases and optional lateral adapters omitted) is[^pnn]

$$
h_i^{(k)}=f\left(W_i^{(k)}h_{i-1}^{(k)}+\sum_{j<k}U_i^{(k:j)}h_{i-1}^{(j)}\right).
$$

The new column's within-column block $W$ and incoming lateral blocks $U$ are trainable. Earlier columns provide activations but their parameters remain fixed. Blue dots mark features originating in A; green arrows denote trainable connections in B, including the lateral projection. The old output is shown for comparison, not because the old head must be evaluated during every new-task forward pass. The original architecture also supports lateral adapters that transform earlier features. Forward transfer is possible but not guaranteed; later tasks do not automatically improve earlier tasks.

## Capacity growth

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/pnn-column-growth-still.svg" data-motion-src="../../../../assets/concept-animations/pnn-column-growth-motion.svg" data-still-src="../../../../assets/concept-animations/pnn-column-growth-still.svg" width="640" height="360" alt="A lower-triangular block matrix fills one row per task; blue diagonal blocks are within-column and green blocks are lateral. Cumulative totals are 1, 3, 6 and 10." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/pnn-column-growth-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

In a simplified dense column design with one own block per column at a particular layer transition and one lateral block from each earlier column, the counts for $K$ tasks are

$$
N_{\mathrm{own}}=K,\qquad N_{\mathrm{lateral}}=\sum_{k=1}^K(k-1)=\frac{K(K-1)}2,\qquad N_{\mathrm{total}}=\frac{K(K+1)}2.
$$

Rows denote targets and columns denote sources. New rows add a diagonal block and blocks from earlier sources; previous rows remain unchanged. The orange outline tracks the current cumulative total. These are illustrative block counts, not scalar parameter counts or measured memory. With equally sized dense blocks, lateral parameter cost grows quadratically while own blocks grow linearly; varying widths, adapters or sparse connectivity change the actual cost.

## Results and limitations

Rusu et al. evaluated sequential Atari and 3D maze reinforcement learning tasks and reported improvements over common pretraining and fine-tuning baselines, with transfer at different feature levels.[^pnn] Task identity or routing is needed to select the output. Computing a late column may require earlier feature paths; freezing must also preserve compatible state. Compare fixed-capacity [PackNet](packnet.md) and the [architecture-based overview](index.md).

## References

- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — Introduces lateral connections and sequential RL experiments.
- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — Uses iterative magnitude pruning and retraining to free capacity in an existing network for subsequent tasks.
- Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — Combines selective retraining with dynamic network expansion when existing capacity is insufficient for a new task.
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — Surveys structural plasticity, replay and knowledge transfer as mechanisms for continual learning.
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares continual classification methods in task-incremental settings, including their stability and plasticity trade-offs.

[^pnn]: Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — Section 2 defines columns and lateral connections.
