---
related:
  - applications/science
  - applications/climate-energy
  - theory/models/gnn
aliases:
  - 天氣預報
  - 地球觀測
  - 遙測
---

# Weather Forecasting and Earth Observation

Weather forecasting is one of the clearest successes of machine learning in science. Learned models now match or beat physics-based forecasts on many medium-range metrics, at a fraction of the compute. Earth observation applies similar models to satellite and other remote-sensing data to map land, disasters and economic activity.

## Landscape

| Area | Methods | Notes |
|---|---|---|
| Medium-range global forecasting | GraphCast (graph neural network); Pangu-Weather (3D transformer with Earth-specific priors); FourCastNet (adaptive Fourier neural operators) | Forecasts take seconds to minutes on a GPU; numerical models remain the physics baseline |
| Foundation models for the Earth system | Aurora (Bodnar et al., 2025) | Pretrained on diverse Earth data, then adapted to several forecasting tasks |
| Evaluation | WeatherBench 2 (Rasp et al., 2023) | Common scores for learned and numerical models |
| Satellite and remote sensing | Convolutional and transformer segmentation of imagery | Land cover, flood and fire mapping |
| Socioeconomic mapping from imagery | Transfer of imagery features to predict asset wealth | Jean et al. (2016) |
| Climate-relevant ML | Surveys of applications across forecasting and monitoring | Rolnick et al. (2022) |

## How it works

Numerical weather prediction solves the equations of atmospheric physics on a grid, starting from an estimate of the current state. Learned models are usually trained on decades of reanalysis data, a reconstruction of past weather that combines observations with a numerical model. Given the current state, the model predicts the state a few hours later, and it is rolled out autoregressively to reach days ahead.

### Rolling a learned forecast forward

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/graphcast-rolling-state-still.svg" width="640" data-motion-src="../../assets/concept-animations/graphcast-rolling-state-motion.svg" data-still-src="../../assets/concept-animations/graphcast-rolling-state-still.svg" alt="Three six-hour steps feed two successive weather states into the same model. The predicted plus six hour and plus twelve hour states are reused as inputs to later steps.">
</div>

*Original instructional animation, CC BY-SA 4.0.* In GraphCast ([Lam et al., 2023](https://doi.org/10.1126/science.adi2336)), the two most recent atmospheric states, six hours apart, are inputs to a shared learned predictor. The first step uses the initial states at −6 and 0 hours to predict +6 hours; the next uses 0 and the predicted +6 hours to predict +12 hours. From the third step onward both dynamic state inputs are predictions. The dashed arrows indicate reuse of a predicted state, and the moving marker shows the active model step. Known forcing variables and other inputs are omitted for clarity. The time labels describe the model's step interval, not measured forecast accuracy or a particular weather event. Prediction errors can propagate through later steps; their magnitude need not grow monotonically.

On the MkDocs site, use **Play/Pause** to inspect the sequence; a [static SVG preview](../../assets/concept-animations/graphcast-rolling-state-still.svg) is available on GitHub.

### Pangu-Weather: composing different forecast intervals

Pangu-Weather trains separate predictors for 1-, 3-, 6- and 24-hour transitions. Its hierarchical temporal aggregation selects the largest interval that does not exceed the remaining lead time, feeding each predicted state into the next selected model.[^weather-pangu]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/weather-pangu-step-composition-still.svg" width="640" data-motion-src="../../assets/concept-animations/weather-pangu-step-composition-motion.svg" data-still-src="../../assets/concept-animations/weather-pangu-step-composition-still.svg" alt="Two timelines reach 30 hours: the fixed interval uses five six-hour model calls, while the mixed schedule uses one 24-hour call followed by one six-hour call. Colored bars progressively fill the intervals.">
</div>

*Original instructional animation, CC BY-SA 4.0.* To reach +30 hours, a hypothetical fixed six-hour rollout calls its predictor five times; the mixed schedule calls the 24-hour predictor once and the six-hour predictor once. The bars indicate successive model calls, not intermediate hourly predictions within a single call. This is an arithmetic illustration of the scheduling rule, not measured inference time or accuracy. Fewer calls reduce opportunities for repeated error propagation, but do not guarantee smaller error for every weather state. A different output cadence may require additional forecasts, and the separately trained models need not give identical results along different paths to the same lead time.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/weather-pangu-step-composition-still.svg).

**Read the timeline as a dependency graph.** If only the +30 h state is needed, the two-call path is 0 → 24 → 30. If the output must include +6, +12 and +18 h as well, these three states still need to be generated; for example, a separate six-hour chain from 0 → 6 → 12 → 18 provides them. The mixed schedule now uses five calls in total to produce all five six-hourly states through +30 h, rather than two. The +24 h state on that schedule comes directly from the initial state, not from +18 h. This is a constructed call-count example, not a benchmark or a claim of identical predictions.

### WeatherBench 2: weighting errors by represented area

An equally spaced latitude–longitude grid does not represent equal areas on a sphere. WeatherBench 2 weights grid-cell errors by area before computing global metrics such as RMSE.[^weather-area]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/weather-area-weighted-error-still.svg" width="640" data-motion-src="../../assets/concept-animations/weather-area-weighted-error-motion.svg" data-still-src="../../assets/concept-animations/weather-area-weighted-error-still.svg" alt="Two cells with equal angular spans centered at zero and sixty degrees latitude have relative areas two to one. Equal weights of one half change to two thirds and one third. With absolute errors one and two, equal-cell RMSE is 1.58 and area-weighted RMSE is 1.41.">
</div>

*Original instructional animation, CC BY-SA 4.0.* Consider only two cells with the same longitude span and symmetric, equal latitude spans, centered at 0 and 60 degrees. On a spherical Earth their areas are proportional to the sine of the upper latitude boundary minus the sine of the lower boundary; the ratio is 2:1. The colored rectangles schematically show this width difference. With absolute errors 1 and 2 in arbitrary units, equal-cell averaging gives a mean squared error of (1 + 4)/2 = 2.5 and RMSE of about 1.58. Normalizing the two areas gives weights 2/3 and 1/3, yielding a mean squared error of (2 + 4)/3 = 2 and RMSE of about 1.41. The interpolation illustrates the change in weighting, not a physical change in the cells or an optimization trajectory. The actual benchmark uses the full grid, common evaluation resolution and appropriate masks; area weighting can raise or lower a score depending on the spatial distribution of errors. These are toy values, not observed forecast scores.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/weather-area-weighted-error-still.svg).

**Try reversing the model ranking.** Keep the two areas in the animation fixed, but compare two hypothetical forecasts on the same cells and valid mask. Forecast A has absolute errors 1 and 3; B has errors 2 and 2. The equal-cell RMSEs are about 2.24 and 2.00, respectively; the area-weighted RMSEs are about 1.91 and 2.00. B wins by equal-cell RMSE, but A wins by area-weighted RMSE. The metric is not just a rescaling of every forecast by the same constant: it changes which errors count most. These synthetic values are not scores from WeatherBench 2.

## Why it is hard

- **Extremes**: hurricanes, heat waves and atmospheric rivers are rare in the training record, so models can under-predict them.
- **Inherited bias**: reanalysis data is produced by numerical models, so a learned model can absorb their errors.
- **Physical consistency**: a model can be accurate on average yet violate conservation laws, which matters for downstream use.
- **Sparse observations**: many regions and sensors have few measurements, which limits both training and checking.

## Key methods

- [Graph neural networks](../../theory/models/gnn/index.md): GraphCast operates on a mesh of the globe, passing messages between neighbouring grid points. See [Message passing](../../theory/models/gnn/message-passing/index.md) for the general form.
- [Convolutional networks and U-Net](../../theory/models/cnn/unet/index.md): the standard architecture for segmenting satellite imagery, such as flood or burn-scar maps.
- [Computer vision](../../theory/models/computer-vision/index.md): the image tasks behind remote sensing, from classification to detection.
- [Domain adaptation](../../theory/paradigms/transfer/domain-adaptation/index.md): needed when a model trained on one sensor, region or climate must work on another.

## Connections

- Climate mitigation and energy are covered in [Climate & Energy](../climate-energy/index.md). This page concerns forecasting and observation, which that page also uses.
- The broader role of AI in scientific prediction, including surrogate models of physical simulators, is on [Scientific Discovery](../science/index.md).

## Applications

- Operational medium-range and nowcasting forecasts
- Monitoring floods, wildfires, droughts and crop conditions from satellites (see [Agriculture & Food](../agriculture/index.md))
- Estimating poverty and infrastructure from imagery
- Early warning and disaster response

## Risks and limits

- **Verification gaps**: benchmark scores can hide poor performance on rare, high-impact events.
- **Operational trust**: forecasters need to know when a learned model is likely to fail.
- **Data access and equity**: observation coverage is uneven across countries.
- **Dependence**: if forecasts come from a few learned models, errors can be correlated.

## Open questions

- Whether learned models can reliably forecast extremes they have never seen.
- How to combine data-driven and physics-based forecasts in operational systems.

## References

### Seminal papers

- Lam, R. et al. (2023). Learning skillful medium-range global weather forecasting. *Science*. https://doi.org/10.1126/science.adi2336 — Introduces GraphCast, a graph neural network that outperforms the leading numerical forecast on many medium-range scores.
- Bi, K. et al. (2023). Accurate medium-range global weather forecasting with 3D neural networks. *Nature*. https://doi.org/10.1038/s41586-023-06185-3 — Introduces Pangu-Weather, a 3D network with Earth-specific priors for medium-range forecasts.
- Pathak, J. et al. (2022). FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators. arXiv. https://arxiv.org/abs/2202.11214 — Global forecasting model using Fourier neural operators at high spatial resolution.
- Ronneberger, O., Fischer, P. & Brox, T. (2015). U-Net: Convolutional Networks for Biomedical Image Segmentation. arXiv. https://arxiv.org/abs/1505.04597 — The encoder-decoder architecture widely used for dense segmentation, including of satellite images.
- Jean, N. et al. (2016). Combining satellite imagery and machine learning to predict poverty. *Science*. https://doi.org/10.1126/science.aaf7894 — Uses features learned from daytime satellite imagery to predict household wealth in several African countries.

### Surveys and textbooks

- Schultz, M. G. et al. (2021). Can deep learning beat numerical weather prediction? *Philosophical Transactions of the Royal Society A*. https://doi.org/10.1098/rsta.2020.0097 — Reviews what learned models can and cannot yet do relative to numerical forecasting.
- Rolnick, D. et al. (2022). Tackling Climate Change with Machine Learning. *ACM Computing Surveys*. https://doi.org/10.1145/3485128 — Survey of ML applications to forecasting, monitoring and mitigation, with a discussion of their limits.
- Rasp, S. et al. (2023). WeatherBench 2: A benchmark for the next generation of data-driven global weather models. arXiv. https://arxiv.org/abs/2308.15560 — Common evaluation framework for comparing learned and numerical weather models.

### Articles and documentation

- Bodnar, C. et al. (2025). A foundation model for the Earth system. *Nature*. https://doi.org/10.1038/s41586-025-09005-y — Aurora, a model pretrained on diverse Earth-system data and adapted to several forecasting tasks.

[^weather-pangu]: Bi et al. (2023), https://doi.org/10.1038/s41586-023-06185-3 — Introduces hierarchical temporal aggregation to reduce repeated forecast iterations.
[^weather-area]: Rasp et al. (2024), https://doi.org/10.1029/2023MS004019 — Defines spatial area weighting and deterministic RMSE in Section 4.3.
