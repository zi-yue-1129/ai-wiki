---
status: draft
tags:
  - continual learning
  - parameter isolation
  - pruning
---

# PackNet

PackNet fits multiple sequential tasks into one fixed-size shared backbone by pruning low-magnitude weights, freezing retained parameters, and training later tasks using freed capacity. Each task needs a corresponding inference mask.[^packnet]

## Prune, freeze and reuse

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-prune-reuse-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-prune-reuse-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-prune-reuse-still.svg" width="640" height="360" alt="Eight weight slots. Task A prunes four small weights. Task B grows four new weights in the freed slots and prunes two of those; task C uses the last two. Earlier retained magnitudes stay unchanged." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/packnet-prune-reuse-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

After training the first task, prune a fraction of weights with the smallest absolute values and retrain the surviving subnetwork to recover accuracy. Freeze the survivors after retraining. For the next task, keep the earlier parameters active but fixed, train the freed slots, prune only weights eligible for that task, and retrain before freezing again.[^packnet]

The constructed eight-slot example removes four weights for task A, then trains four free weights for B and removes two of those. Task C uses the remaining two without another pruning round. The rows show successive task subnetworks: four, six and eight active slots. Bar height represents absolute magnitude; the smooth shrinking and growing are explanatory transitions, not optimizer iterations, gradual pruning, or measured weight trajectories. Retraining of the survivors is omitted from the picture; the frozen magnitudes are held fixed only after their task's pruning and retraining. Capacity is finite, and the pruning ratio controls the remaining room for future tasks.

## Restore the task-specific mask at inference

<div role="region" tabindex="0" aria-label="Horizontally scrollable teaching animation" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain"><div style="width:640px;min-width:640px">
  <img data-source-asset-urls src="../../../../assets/concept-animations/packnet-inference-mask-still.svg" data-motion-src="../../../../assets/concept-animations/packnet-inference-mask-motion.svg" data-still-src="../../../../assets/concept-animations/packnet-inference-mask-still.svg" width="640" height="360" alt="Four stored weights have owners A, A, B and C with values 2, minus 1, 3 and 4. The selected task changes from A to B to C and back to A; the active mask and output sum switch between 1, 4 and 8." />
</div></div>

[Static GitHub and reduced-motion preview](../../../../assets/concept-animations/packnet-inference-mask-still.svg). On MkDocs, use Play/Pause (Tab, then Enter or Space). Original instructional animation, CC BY-SA 4.0; constructed values, not measured model statistics.

Let the integer allocation label $a_i$ record the first task that retains weight $w_i$ (zero for a free slot); A, B and C correspond to tasks 1, 2 and 3. A task can use earlier weights and its own weights, but not weights first allocated later. For a schematic linear unit without bias,

$$
m_i^{(t)}=\mathbf 1[1\le a_i\le t],\qquad y_t=\sum_i m_i^{(t)}w_i x_i.
$$

For inputs all equal to one and weights (2, -1, 3, 4), the allocation labels are (1, 1, 2, 3). Switching masks changes the active contributions, not the stored weights:

$$
y_A=2-1=1,\qquad y_B=2-1+3=4,\qquad y_C=2-1+3+4=8.
$$

The colored pulses identify active channels; the ON/OFF mask and output change discretely with task selection. The three tasks here share a toy scalar output for comparison, not a real classification head. Evaluating A with the final all-active mask would give 8 instead of 1 even though its original weights were unchanged. Correct task routing and masking are therefore essential. Preservation is relative to the model after each task's pruning and retraining, and requires all other state affecting that task (including its head, biases and normalization statistics) to remain compatible.

## Results and limitations

Mallya and Lazebnik report that several fine-grained image classification tasks can be added to an ImageNet-pretrained VGG-16 backbone with performance close to separate models.[^packnet] These results depend on architecture, task sequence and available capacity. PackNet assumes task identity for selecting the appropriate mask and head. Fixed shared parameter capacity can run out, and pruning can reduce accuracy before retraining. Mask storage and task-specific heads add overhead; unstructured sparsity does not automatically yield faster inference on ordinary dense hardware. See the [architecture-based overview](index.md) for methods that instead expand the model.

## References

- Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — Defines magnitude pruning, freezing and task-specific masks.
- Rusu, A. A. et al. (2016). *Progressive Neural Networks*. https://arxiv.org/abs/1606.04671 — Contrasts fixed capacity with new task-specific columns.
- Yoon, J. et al. (2018). *Lifelong Learning with Dynamically Expandable Networks*. ICLR. https://arxiv.org/abs/1708.01547 — Studies selective retraining and adaptive capacity expansion.
- Parisi, G. I. et al. (2019). *Continual Lifelong Learning with Neural Networks: A Review*. Neural Networks. https://arxiv.org/abs/1802.07569 — Surveys continual learning and structural plasticity.
- De Lange, M. et al. (2021). *A continual learning survey: Defying forgetting in classification tasks*. IEEE TPAMI. https://arxiv.org/abs/1909.08383 — Compares task-incremental learning and resource trade-offs.

[^packnet]: Mallya, A. & Lazebnik, S. (2018). *PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning*. CVPR. https://arxiv.org/abs/1711.05769 — Section 3 describes the pruning, retraining and inference-mask procedure.
