---
related:
- theory/models/computer-vision
- applications/robotics
- engineering/hardware
- brain-mind/snn-neuromorphic
aliases:
  - 製造業
  - 工業
---

# Manufacturing & Industry

## Landscape

| Area | Methods | Value |
|---|---|---|
| Visual quality inspection | CNNs, anomaly detection (PatchCore, PaDiM), few-shot defect detection | Detect scratches, cracks, misalignments faster and more consistently |
| Predictive maintenance | Time-series models on vibration, temperature, current; remaining-useful-life estimation | Reduce unplanned downtime |
| Process optimisation | Bayesian optimisation, RL, surrogate models of processes | Yield, energy, throughput |
| Digital twins | Simulation models synchronised with sensor data | What-if analysis, virtual commissioning |
| Supply chain and planning | Demand forecasting, inventory optimisation, scheduling | Resilience and cost |
| Robotics and automation | Flexible picking, assembly, collaborative robots | See [Robotics](../robotics/index.md) |
| Generative design | Topology optimisation, generative CAD | Lighter, stronger parts |
| Knowledge capture | LLM assistants over manuals, maintenance logs, SOPs | Reduce dependence on retiring experts |

## Patch anomaly scores in industrial images

### PatchCore: distance to a normal patch

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/patchcore-nearest-patch-still.svg" width="640" data-motion-src="../../assets/concept-animations/patchcore-nearest-patch-motion.svg" data-still-src="../../assets/concept-animations/patchcore-nearest-patch-still.svg" alt="Two query features at 2 and 8 are compared against normal memory features 1, 4 and 5. The nearest distances are 1 and 3.">
</div>

*Original instructional animation, CC BY-SA 4.0.* [Roth et al. (2021)](https://arxiv.org/abs/2106.08265) use a memory bank of nominal patch embeddings, optionally reduced by coreset selection. A test patch is scored by its Euclidean distance to the nearest retained normal embedding. In this one-dimensional example the bank contains 1, 4 and 5; query 2 is nearest to 1 (distance 1), while query 8 is nearest to 5 (distance 3). The extending brackets reveal the selected distances, not an exhaustive search trace. A larger local distance can signal an unusual patch, but it is not a calibrated defect probability. The original method also aggregates patch scores for image-level detection and describes a reweighting step; neither is shown here. All values are invented one-dimensional teaching examples, not model outputs or dataset measurements.

On the MkDocs site, use **Play/Pause** to inspect the calculation; GitHub has a [static SVG preview](../../assets/concept-animations/patchcore-nearest-patch-still.svg).

### PaDiM: location-conditioned normality

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/padim-location-conditioned-score-still.svg" width="640" data-motion-src="../../assets/concept-animations/padim-location-conditioned-score-motion.svg" data-still-src="../../assets/concept-animations/padim-location-conditioned-score-still.svg" alt="The same query feature, 4, is compared with two location-specific distributions with mean 2 and standard deviations 1 and 2. The scores are 2 and 1.">
</div>

*Original instructional animation, CC BY-SA 4.0.* [Defard et al. (2020)](https://arxiv.org/abs/2011.08785) fit a multivariate Gaussian to normal patch embeddings at each spatial position of the feature map. At test time the patch at that position is scored by Mahalanobis distance using its own mean and covariance. In the one-dimensional case this reduces to absolute deviation divided by standard deviation. Both example locations have mean 2 and query 4, but standard deviations 1 and 2, so the scores are 2 and 1 respectively. The brackets have equal raw length; the shaded intervals show why the standardised distances differ. Real PaDiM uses multivariate features and covariance regularisation; the intervals are not classification thresholds or defect probabilities. All values are invented one-dimensional teaching examples, not model outputs or dataset measurements.

On the MkDocs site, use **Play/Pause** to inspect the calculation; GitHub has a [static SVG preview](../../assets/concept-animations/padim-location-conditioned-score-still.svg).

## Semiconductors and electronics

- **Chip design**: RL-assisted floorplanning (Mirhoseini et al., 2021), ML-driven EDA tools for placement, routing and verification; LLMs generating RTL
- **Fab yield**: wafer-map defect classification, virtual metrology, process-control models
- **Lithography**: computational lithography accelerated with GPUs and ML

## Practical challenges

- **Few defect examples**: defects are rare → unsupervised anomaly detection, synthetic data, few-shot methods
- **Domain shift**: new product lines, lighting, sensor changes
- **Edge deployment**: real-time inference on factory hardware; low-power options include [neuromorphic and spiking approaches](../../brain-mind/snn-neuromorphic/index.md)
- **Data silos and OT/IT integration**
- **Explainability for operators** and safety certification

## Key methods

Three methods are most relevant here. Each links to the page that explains it.

- [Anomaly detection](../../theory/paradigms/unsupervised/anomaly-detection/index.md): PatchCore and PaDiM score defects against the distribution of normal parts, which suits rare defects (Roth et al., 2021; Defard et al., 2020).
- [Residual CNNs](../../theory/models/cnn/backbones-and-scaling/resnet/index.md): backbones for visual quality inspection and defect classification (He et al., 2016).
- [Transformer](../../theory/models/transformer/attention-is-all-you-need/index.md): the architecture behind LLM assistants over manuals and maintenance logs (Vaswani et al., 2017).

## References

### Seminal papers

- Roth et al. (2021). Towards Total Recall in Industrial Anomaly Detection. arXiv. https://arxiv.org/abs/2106.08265 — PatchCore scores anomalies by comparing patch features with a memory bank of normal patches.
- Defard et al. (2020). PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization. arXiv. https://arxiv.org/abs/2011.08785 — PaDiM models the distribution of normal patch features for anomaly localisation.
- Bergmann et al. (2019). MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection. CVPR. https://doi.org/10.1109/CVPR.2019.00982 — Benchmark dataset of industrial images for unsupervised defect detection.
- Mirhoseini et al. (2021). A graph placement methodology for fast chip design. *Nature*. https://doi.org/10.1038/s41586-021-03544-w — Reinforcement learning for chip floorplanning, the basis of the chip-design claim above.
- He, K. et al. (2016). Deep Residual Learning for Image Recognition. CVPR. https://doi.org/10.1109/CVPR.2016.90 — Residual connections that make very deep CNNs trainable.
- Vaswani, A. et al. (2017). *Attention Is All You Need*. NeurIPS. https://arxiv.org/abs/1706.03762 — Introduces the Transformer, built on multi-head self-attention.
