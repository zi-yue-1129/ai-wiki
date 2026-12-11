---
related:
- brain-mind/psychology
- theory/paradigms/probabilistic
- applications/healthcare
- society/ethics
aliases:
  - 心理健康
  - 精神健康
---

# Mental Health

## Landscape

| Area | Examples |
|---|---|
| Computational psychiatry | Formal models (RL, Bayesian inference) of symptoms; parameters as biomarkers |
| Digital phenotyping | Smartphone sensors, typing, sleep, mobility and speech as signals of mood and relapse |
| Language-based assessment | Detecting depression, suicidality or psychosis risk from text and speech |
| Conversational support | Chatbots delivering CBT-style exercises; general LLMs used informally for emotional support |
| Clinician support | Session summarisation, therapist training simulations, measurement-based care |
| Crisis services | Triage and prioritisation of messages |
| Neuroimaging and neuromodulation | Predicting treatment response; personalising TMS targets |

## Computational psychiatry

Uses the models of [reinforcement learning](../../theory/paradigms/reinforcement-learning/index.md) and [Bayesian inference](../../theory/paradigms/probabilistic/index.md) to describe how cognition goes awry:

- **Depression**: reduced reward sensitivity or learning rate; pessimistic priors; altered exploration
- **Anxiety**: overestimating threat probability; intolerance of uncertainty
- **Addiction**: model-free (habitual) control overriding model-based control; aberrant dopamine prediction errors
- **Psychosis**: aberrant salience; imbalanced weighting of priors vs sensory evidence (predictive-processing accounts)
- **Autism**: proposals of attenuated priors or altered precision weighting (debated)
- **OCD**: imbalance between goal-directed and habitual control

Huys, Maia & Frank (2016), "Computational psychiatry as a bridge from neuroscience to clinical applications", *Nature Neuroscience*, is a standard review.

### Reward sensitivity versus learning rate

Computational models can separate the subjective scale of a reward from the speed of updating its expected value. Huys et al. (2013) investigated this distinction in a model-based meta-analysis of reward-learning tasks.[^mental-reward]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/mental-reward-scale-rate-still.svg" width="640" data-motion-src="../../assets/concept-animations/mental-reward-scale-rate-motion.svg" data-still-src="../../assets/concept-animations/mental-reward-scale-rate-still.svg" alt="Three value trajectories over twelve unit-reward trials start at zero. The baseline approaches one rapidly; lower reward sensitivity approaches one half; a smaller learning rate approaches one more slowly. The latter two share the first update of 0.25.">
</div>

*Original instructional animation, CC BY-SA 4.0.* In this single-value example, the reward is 1 on every trial, the initial value is 0, and the update is `Q_next = Q + alpha * (rho * reward - Q)`. Reward sensitivity rho scales the target; learning rate alpha scales the prediction-error update. The baseline uses rho = 1 and alpha = 0.5. Low reward sensitivity (rho = 0.5, alpha = 0.5) and slow updating (rho = 1, alpha = 0.25) both yield 0.25 on the first trial, but approach different limiting values (0.5 and 1 respectively). Line segments connect discrete trial values; the sweep reveals them in order. A short or noisy behavioural task may not identify these parameters separately. These values are synthetic, not fitted patient parameters, diagnostic criteria or a claim that every person with depression has the same mechanism.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/mental-reward-scale-rate-still.svg).

## Digital phenotyping: missing observations are not zero activity

Smartphone sensing can produce gaps because of permissions, operating-system restrictions or other technical and behavioural factors. Currey and Torous (2023) examined coverage and the consequences of missing sensor data for derived features.[^mental-coverage]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/mental-sensor-missingness-still.svg" width="640" data-motion-src="../../assets/concept-animations/mental-sensor-missingness-motion.svg" data-still-src="../../assets/concept-animations/mental-sensor-missingness-still.svg" alt="Six scheduled windows yield activity counts 4, 0, missing, 2, missing and 6. Four of six windows were observed. Their mean is 12 divided by 4, or 3; replacing both missing values with zero gives 12 divided by 6, or 2.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The scanning marker reveals six equal-duration scheduled windows. Green cells contain valid event counts (including an observed zero); orange dashes represent unavailable observations. Four of six expected windows are available, so coverage is two thirds. The observed-window mean is 3; treating missing windows as zeros lowers it to 2 without adding evidence of inactivity. Neither estimate necessarily equals the full-period mean: the observed mean can also be biased if missingness depends on activity or other factors. Report the sampling schedule and coverage alongside the feature, retain a missingness mask, and investigate the reasons for gaps before interpreting them. These are invented counts, not patient data or a diagnostic threshold.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/mental-sensor-missingness-still.svg).

## Chatbots and LLMs

**Evidence:**

- A randomised trial of the rule-based CBT chatbot Woebot found reduced depression and anxiety symptoms in young adults over two weeks (Fitzpatrick et al., 2017)
- Large numbers of people use general-purpose chatbots for emotional support without clinical oversight

**Risks:**

- Inadequate responses to suicidal ideation or crisis; reinforcing delusions or harmful beliefs via sycophancy
- Emotional dependence on companion apps, especially among adolescents
- Privacy of highly sensitive data
- Policy on AI offered as therapy is changing quickly, and rules differ across jurisdictions

## Ethics

- Informed consent for passive sensing
- Risk of false positives (stigma) and false negatives (missed crises)
- Bias in language-based detection across cultures, dialects and languages
- Clear disclosure that the user is talking to AI; escalation to humans

## Key methods

Three methods are most relevant here. Each links to the page that explains it.

- [Reinforcement learning](../../theory/paradigms/reinforcement-learning/index.md): models of learning and reward that describe symptoms such as reduced reward sensitivity (Huys et al., 2016).
- [Probabilistic inference](../../theory/paradigms/probabilistic/index.md): Bayesian models of belief updating, used to describe pessimistic priors and intolerance of uncertainty (Huys et al., 2016).
- [InstructGPT and RLHF](../../theory/models/llm/instructgpt-rlhf/index.md): the training recipe behind the chat-style tools discussed above (Ouyang et al., 2022).

## References

### Seminal papers

- Fitzpatrick et al. (2017). Delivering Cognitive Behavior Therapy to Young Adults With Symptoms of Depression and Anxiety Using a Fully Automated Conversational Agent (Woebot). *JMIR Mental Health*. https://doi.org/10.2196/mental.7785 — Trial of a rule-based CBT chatbot with young adults.
- Vaswani, A. et al. (2017). *Attention Is All You Need*. NeurIPS. https://arxiv.org/abs/1706.03762 — Introduces the Transformer, built on multi-head self-attention.
- Ouyang, L. et al. (2022). Training language models to follow instructions with human feedback. NeurIPS. https://arxiv.org/abs/2203.02155 — InstructGPT, instruction tuning from human preference feedback.

- Huys, Q. J. M., Pizzagalli, D. A., Bogdan, R. & Dayan, P. (2013). Mapping anhedonia onto reinforcement learning: a behavioural meta-analysis. *Biology of Mood & Anxiety Disorders*. https://pmc.ncbi.nlm.nih.gov/articles/PMC3701611/ — Separates reward sensitivity and learning rate using model-based behavioural analysis.
- Currey, D. & Torous, J. (2023). Increasing the value of digital phenotyping through reducing missingness: a retrospective review and analysis of prior studies. *BMJ Mental Health*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10231441/ — Analyses sensor coverage and the effects of missing data on derived behavioural features.

### Surveys and textbooks

- Huys, Maia & Frank (2016). Computational psychiatry as a bridge from neuroscience to clinical applications. *Nature Neuroscience*. https://doi.org/10.1038/nn.4238 — Review of how computational models can link neuroscience to psychiatric practice.
- Torous et al. (2021). The growing field of digital psychiatry: current evidence and the future of apps, social media, chatbots, and virtual reality. *World Psychiatry*. https://doi.org/10.1002/wps.20883 — Reviews evidence for digital tools in psychiatry, including chatbots.
- Stade et al. (2024). Large language models could change the future of behavioral healthcare: a proposal for responsible development and evaluation. *npj Mental Health Research*. https://doi.org/10.1038/s44184-024-00056-z — Proposes responsible development and evaluation of LLMs in behavioural healthcare.

[^mental-reward]: Huys et al. (2013), https://pmc.ncbi.nlm.nih.gov/articles/PMC3701611/ — Defines reward sensitivity and learning rate in the prediction-error update and discusses parameter distinguishability.
[^mental-coverage]: Currey & Torous (2023), https://pmc.ncbi.nlm.nih.gov/articles/PMC10231441/ — Describes smartphone sensor non-collection, data coverage and consequences for derived features.
