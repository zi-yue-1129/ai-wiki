---
status: draft
tags:
  - continual learning
  - network expansion
  - parameter isolation
---

# Dynamically Expandable Networks (DEN)

Dynamically Expandable Networks adapt network size and sharing structure as new tasks arrive. Unlike adding a complete frozen column for every task, DEN first tries to reuse existing features, adds capacity when necessary, and duplicates units whose incoming weights have changed too much.[^den]

## Selective retraining and conditional expansion

DEN first fits a sparse connection from the new output to existing top-layer features, traces nonzero connections backward through the sparse network, and retrains the selected subnetwork. If the resulting loss exceeds the chosen threshold, it adds candidate units and uses group sparsity to remove unnecessary additions.[^den]

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-loss-gate-still.svg" data-motion-src="../../../../assets/concept-animations/den-loss-gate-motion.svg" data-still-src="../../../../assets/concept-animations/den-loss-gate-still.svg" width="640" height="360" alt="Two independent toy cases end selective retraining at losses 0.3 and 0.6 against threshold 0.4. Only B expands; one candidate group shrinks to zero and the other is retained." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/den-loss-gate-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

With loss measured after selective retraining, the expansion decision is

$$
L_t>\tau\ \Longrightarrow\ \text{expand capacity}.
$$

A and B are independent illustrative cases, not consecutive tasks. Both begin at loss 0.8; A finishes at 0.3 and B at 0.6. For threshold 0.4, only B expands. The two candidate group norms then decrease; C2 reaches zero and is discarded, whereas C1 remains. Bars interpolate illustrative values, not recorded optimizer steps. The left bars show pre-expansion loss, not the post-expansion result. A zero group norm represents an unused candidate; implementation must remove the corresponding unit and connected weights consistently. Low training loss does not guarantee generalization.

## Drift-triggered duplication and timestamped inference

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-drift-timestamp-still.svg" data-motion-src="../../../../assets/concept-animations/den-drift-timestamp-motion.svg" data-still-src="../../../../assets/concept-animations/den-drift-timestamp-still.svg" width="640" height="360" alt="After retraining, two existing units have incoming-weight distances 0.2 and 0.8 against threshold 0.5. Only U2 is duplicated; the new unit is timestamped at task 2 and unavailable to task 1." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/den-drift-timestamp-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

After drift-regularized retraining, DEN compares the current incoming weights of hidden unit i with its previous weights using Euclidean distance:[^den]

$$
\rho_i^t=\|w_i^t-w_i^{t-1}\|_2,\qquad \rho_i^t>\sigma\ \Longrightarrow\ \text{duplicate unit }i.
$$

For distances 0.2 and 0.8 and threshold 0.5, only U2 is duplicated. The original method trains again after introducing the duplicate and its connections. The moving orange marker illustrates copying, not a gradient or parameter value. Each added unit records the task stage at which it was introduced. The matrix shows **eligibility**, not mandatory connectivity: task 1 cannot use a unit introduced at task 2; task 2 may use earlier and newly added units if the connections exist. Older eligible units can still be updated. Timestamping alone does not guarantee exact preservation of an old function.

## Tracing the selected sparse subnetwork

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-sparse-trace-still.svg" data-motion-src="../../../../assets/concept-animations/den-sparse-trace-motion.svg" data-still-src="../../../../assets/concept-animations/den-sparse-trace-still.svg" width="640" height="360" alt="Backward tracing from output O reaches B1 and B3, then A1 and A2, then X1 and X2. B2, A3 and X3 remain unselected." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/den-sparse-trace-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

After fitting sparse output connections, DEN traces nonzero incoming edges backward, collecting the units that have paths to the new output before retraining the selected weights.[^den] In this toy graph, O reaches B1 and B3; their predecessors are A1 and A2 (A2 is shared), and the reachable inputs are X1 and X2. B2, A3 and X3 are excluded. Green edges represent selected structural dependencies, not backpropagated gradient magnitudes. Crossing lines without a node do not connect. Earlier tasks sharing these weights can still be affected.

## Why group sparsity can eliminate whole candidates

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/den-group-shrink-still.svg" data-motion-src="../../../../assets/concept-animations/den-group-shrink-motion.svg" data-still-src="../../../../assets/concept-animations/den-group-shrink-still.svg" width="640" height="360" alt="A threshold increases from zero to three. Vector A moves from (3,4) to (1.2,1.6), while B moves from (0,2) to zero when the threshold reaches two. Dashed vectors are the original values." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/den-group-shrink-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; schematic, not measured model results.

DEN uses group sparsity to discard unnecessary expansion candidates.[^den] To isolate the mechanism, consider the proximal operator of the Euclidean group penalty: minimize one half of the squared distance to a fixed vector v plus a nonnegative coefficient times the norm of the updated vector. Here the group threshold is distinct from the expansion loss threshold. The solution is

$$
P_\kappa(v)=\begin{cases}(1-\kappa/\|v\|_2)v,&\|v\|_2>\kappa,\\0,&\|v\|_2\le\kappa.\end{cases}
$$

For independent illustrative groups A = (3, 4) and B = (0, 2), the norms are 5 and 2. Sweeping the threshold from 0 to 3 gives A = (1.2, 1.6) and B = (0, 0). B reaches zero at threshold 2 and stays there during the increasing sweep; A preserves its direction. Dashed segments show original vectors; numeric labels give start and final endpoints. This is an isolated proximal calculation, not the complete DEN training algorithm or an empirical optimizer trajectory. Actual removal must respect the grouping of weights and connected units.

## Results and limitations

The original study reports experiments with feedforward and convolutional networks on sequential classification datasets, comparing selective retraining, adaptive expansion and timestamped inference against fixed-growth and other continual-learning baselines.[^den] Results depend on architecture, task sequence and evaluation settings. Capacity can still grow; expansion and split thresholds govern the reuse–isolation trade-off. Incoming-weight drift is a proxy, not a direct measure of changes in old-task predictions. The method assumes identifiable task stages. Compare [Progressive Neural Networks](progressive-networks.md), which freezes earlier columns, and [PackNet](packnet.md), which releases fixed-network capacity through pruning.

## References

- Yoon, J., Yang, E., Lee, J. & Hwang, S. J. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — Defines selective retraining, loss-gated expansion, unit duplication and timestamped inference in a sequential learning setting.
- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — Introduces frozen earlier columns and lateral feature transfer for sequential reinforcement learning tasks.
- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — Uses iterative magnitude pruning and retraining to release capacity for subsequent tasks in a shared network.
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — Reviews structural plasticity, replay and transfer learning as mechanisms for lifelong learning.
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares task-incremental classification methods and their stability and plasticity trade-offs.

[^den]: Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. https://arxiv.org/abs/1708.01547 — Section 3 and Algorithms 1–4 specify selective retraining, expansion, splitting and timestamps.
