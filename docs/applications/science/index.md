---
related:
- theory/models/agents
- theory/paradigms/symbolic-ai
- theory/paradigms/active
- applications/climate-energy
aliases:
  - 科學發現
  - 科學研究
---

# Scientific Discovery

AI is changing how science is done: as **surrogate simulator**, **pattern finder**, **hypothesis generator**, **experiment planner** and increasingly as **research agent**.

## By field

| Field | Examples |
|---|---|
| Weather and climate | GraphCast (GNN), Pangu-Weather, FourCastNet, GenCast (diffusion, probabilistic); AI forecasts that are competitive with numerical weather models on many metrics (Lam et al., 2023) |
| Materials science | GNoME predicted hundreds of thousands of stable crystals (Merchant et al., 2023); MatterGen generates materials with target properties; machine-learned interatomic potentials (MACE) speed up simulation |
| Chemistry | Retrosynthesis planning, reaction prediction, autonomous chemistry labs (Coscientist, ChemCrow) |
| Physics | Jet tagging and anomaly detection at the LHC; controlling tokamak plasma with RL (Degrave et al., 2022); neural-network quantum states; symbolic regression to rediscover laws |
| Astronomy | Exoplanet detection, galaxy morphology, gravitational-wave detection, imaging the black-hole shadow with learned priors |
| Mathematics | Guiding intuition in knot theory and representation theory (Davies et al., 2021); FunSearch for combinatorics; AlphaProof and AlphaGeometry for olympiad problems; LLM + Lean formalisation |
| Biology | See [Life Sciences](../life-science/index.md) |
| Earth observation | Flood forecasting (Google Flood Hub), deforestation monitoring, crop mapping |
| Neuroscience | Connectome reconstruction, spike sorting, behaviour tracking — see [Neuroscience Basics](../../brain-mind/neuroscience/index.md) |

## Paradigms

- **Surrogate models / emulators**: train a network to approximate an expensive simulation (CFD, climate, molecular dynamics) — orders of magnitude faster
- **Physics-informed ML**: embed differential equations or symmetries into models (PINNs, neural operators like FNO, equivariant networks)
- **Inverse problems**: infer causes from observations (imaging, tomography) with learned priors
- **Closed-loop discovery**: Bayesian optimisation + robotics = self-driving labs (e.g. A-Lab for materials synthesis)
- **Literature-based discovery**: LLMs mining millions of papers for connections
- **AI scientists**: agents that generate hypotheses, run computational experiments and write papers (Sakana's AI Scientist, Google's AI co-scientist, FutureHouse's agents); outputs still need careful human vetting

## Materials discovery: stability and verification

GNoME uses graph networks to predict crystal energies and prioritize candidate structures for first-principles calculations. The candidates compete with other phases at the same overall composition; a low energy alone is not sufficient to establish stability.[^gnome-hull]

### A new phase changes the convex hull

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/gnome-convex-hull-update-still.svg" width="640" data-motion-src="../../assets/concept-animations/gnome-convex-hull-update-motion.svg" data-still-src="../../assets/concept-animations/gnome-convex-hull-update-still.svg" alt="Binary composition and formation energy plot: old hull passes through C and D; new phase E lowers the hull and leaves C and D 0.05 and 0.20 eV per atom above it.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The dashed line is the lower convex envelope of the initially known phases. A mixture of phases on a hull segment has the composition-weighted energy on that segment. With pure A and B at zero and a new phase E at a B fraction of 0.5 and formation energy −0.60 eV/atom, the old hull is replaced by A–E–B. At B fraction 0.25 the new envelope is −0.30, so C at −0.25 is now 0.05 eV/atom above it. D at fraction 0.5 is 0.20 above the new envelope. Their energies did not change; the competing phases did. These invented energies illustrate a zero-temperature formation-energy comparison, not a real material or a measured prediction. Finite-temperature free energies, kinetics, and experimental synthesis require separate evidence.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/gnome-convex-hull-update-still.svg).

### DFT verification provides new training data

GNoME filters candidates by predicted stability, evaluates selected structures using density functional theory (DFT), and incorporates calculated energies of relaxed structures into further training rounds.[^gnome-hull] The model is a screening tool rather than an independent experimental confirmation.

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/gnome-dft-feedback-still.svg" width="640" data-motion-src="../../assets/concept-animations/gnome-dft-feedback-motion.svg" data-still-src="../../assets/concept-animations/gnome-dft-feedback-still.svg" alt="Three candidates receive GNN scores. A and C pass the toy filter; DFT gives A a negative score and C a positive score. Both labeled results feed the next training round; B has no DFT result.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The numbers are toy signed energy differences relative to the same fixed reference hull, not nonnegative distances to a hull that includes each candidate. A negative value suggests a possible improvement to the reference envelope. With an illustrative threshold of zero, A and C are selected. Their DFT-derived scores differ from predictions: A remains below the reference hull while C lies above it. Both calculated results provide energy supervision for later training; the dataset stores structure and calculated energy, not just a binary stability flag. B is unverified, not a confirmed unstable structure. The threshold, energies, selection rate and timing are schematic, not GNoME results or its actual screening policy. DFT remains a computational approximation, and a new hull must be recomputed across competing structures.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/gnome-dft-feedback-still.svg).

## Concerns

- **Reproducibility**: data leakage in ML-based science is widespread (Kapoor & Narayanan, 2023, found leakage across many fields)
- **Validation**: AI-generated hypotheses and claims need experimental confirmation before they are accepted
- **Understanding vs prediction**: accurate predictions without mechanistic insight
- **Monoculture**: over-reliance on the same tools and datasets narrows inquiry (Messeri & Crockett, 2024, *Nature*)

## Key methods

Three methods are most relevant here. Each links to the page that explains it.

- [Active learning](../../theory/paradigms/active/index.md): closed-loop discovery, in which a model chooses the next experiment, as in self-driving labs (Wang et al., 2023).
- [Symbolic AI](../../theory/paradigms/symbolic-ai/index.md): symbolic regression that recovers interpretable laws from data.
- [Agents](../../theory/models/agents/index.md): LLM agents that generate hypotheses and run experiments, as in AI scientists (Wang et al., 2023).

## References

### Seminal papers

- Lam et al. (2023). Learning skillful medium-range global weather forecasting. *Science*. https://doi.org/10.1126/science.adi2336 — GraphCast, a graph neural network that forecasts global weather.
- Merchant et al. (2023). Scaling deep learning for materials discovery. *Nature*. https://doi.org/10.1038/s41586-023-06735-9 — GNoME, which predicts large numbers of stable new crystals.
- Davies et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature*. https://doi.org/10.1038/s41586-021-04086-x — Uses machine learning to guide mathematicians toward conjectures in knot and representation theory.
- Kapoor & Narayanan (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*. https://doi.org/10.1016/j.patter.2023.100804 — Documents data leakage in machine-learning-based science across fields.

### Surveys and textbooks

- Wang et al. (2023). Scientific discovery in the age of artificial intelligence. *Nature*. https://doi.org/10.1038/s41586-023-06221-2 — Review of AI across the stages of scientific discovery.
- Karniadakis et al. (2021). Physics-informed machine learning. *Nature Reviews Physics*. https://doi.org/10.1038/s42254-021-00314-5 — Review of embedding physical laws into machine learning models.
- Messeri & Crockett (2024). Artificial intelligence and illusions of understanding in scientific research. *Nature*. https://doi.org/10.1038/s41586-024-07146-0 — Argues that AI tools can create illusions of understanding in science.

[^gnome-hull]: Merchant et al. (2023), [Scaling deep learning for materials discovery](https://www.nature.com/articles/s41586-023-06735-9), GNoME and Active learning — Describes stability relative to competing phases, model-based candidate filtering, DFT evaluation and iterative training on computed energies.
