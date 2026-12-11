---
related:
- brain-mind/psychology
- society/economics
- society/ethics
- theory/models/agents
aliases:
  - 社會科學
  - 人文學
---

# Social Sciences & Humanities

## Computational social science

- **Text as data**: topic models, embeddings and LLMs to measure ideology, sentiment, framing and policy positions in speeches, news and social media
- **Network analysis** of social ties, diffusion of information and misinformation
- **Digital trace data**: mobility, online behaviour, administrative records
- **Prediction vs explanation**: the Fragile Families Challenge showed that even with rich data and ML, life outcomes were barely predictable (Salganik et al., 2020, *PNAS*) — a sobering lesson for predictive policy tools
- **LLMs as annotators**: zero-shot LLM coding can match or exceed crowdworkers for many tasks (Gilardi et al., 2023), but must be validated per task and can encode biases

## Simulating people and societies

- **Silicon samples**: conditioning LLMs on demographic backstories to approximate survey responses (Argyle et al., 2023); results vary by population and question, and under-represent variance and minority views
- **Agent-based models with LLM agents**: Generative Agents (Park et al., 2023) and later simulations of 1,000 real people's attitudes from interviews (Park et al., 2024)
- **Uses**: piloting surveys and experiments, exploring hypotheses; **not** a substitute for real participants

## Economics

- Causal ML for treatment effects (double/debiased ML, causal forests)
- Nowcasting with satellite imagery and alternative data (e.g. poverty mapping from night lights and daytime imagery, Jean et al., 2016)
- Economics *of* AI: see [Economics & Work](../../society/economics/index.md)

## Political science and public policy

- Measuring polarisation, propaganda and censorship
- Persuasion research: personalised AI dialogue reduced belief in conspiracy theories in a large study (Costello, Pennycook & Rand, 2024)
- Algorithmic decision making in government can cause serious harm when errors go unchecked

## Digital humanities

- OCR and handwritten text recognition for archives (Transkribus)
- Deciphering and restoring ancient texts: Ithaca for Greek inscriptions (Assael et al., 2022)
- Stylometry and authorship attribution
- Cultural analytics over millions of books, images and films
- Translation and revitalisation of endangered languages

### Ithaca: restore high-confidence gaps first

Ithaca's restoration head predicts missing characters from the surrounding inscription. Its non-sequential beam search chooses positions according to confidence, rather than requiring every missing character to be filled from left to right. The published system keeps a beam of width 100 and presents the top 20 decoded restoration hypotheses for historians to examine.[^ithaca-restoration]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/ithaca-confidence-restore-still.svg" width="640" data-motion-src="../../assets/concept-animations/ithaca-confidence-restore-motion.svg" data-still-src="../../assets/concept-animations/ithaca-confidence-restore-still.svg" alt="Three missing positions have confidence scores 0.55, 0.90 and 0.70. The second position is filled first with B; the recomputed scores then select the first position, and finally the third, yielding A B C in this illustrative path.">
</div>

*Original instructional animation, CC BY-SA 4.0.* Each number is the confidence of a hypothetical best character at an unfilled position. The orange outline marks the highest-confidence gap; green letters are characters already filled. After B is inserted in gap 2, the remaining confidences are recomputed, so gap 1 is selected next and gap 3 last. The diagram follows one illustrative beam path, not the full beam search or a measured Ithaca trace. Actual search keeps alternative hypotheses, and a high model score is not proof that a restoration is historically correct. The historian can compare alternatives against independent textual and archaeological evidence.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/ithaca-confidence-restore-still.svg).

### Ithaca: encode a date interval rather than a single year

For chronological attribution, Ithaca predicts a categorical distribution over ten-year bins. Date annotations may specify a range rather than one known year; the paper represents a multi-decade range with probability mass shared among its covered bins.[^ithaca-dates]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/ithaca-date-interval-still.svg" width="640" data-motion-src="../../assets/concept-animations/ithaca-date-interval-motion.svg" data-still-src="../../assets/concept-animations/ithaca-date-interval-still.svg" alt="Two histograms use the same probability scale. An interval from 110 up to 140 covers three ten-year bins with one third of the target mass each; a point date of 125 has all target mass in the 120 to 130 bin.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The toy interval [110, 140) assigns one third of the target probability to each of the three covered decades and zero to the others. A point date of 125 gives all target mass to the [120, 130) bin. Both targets sum to one; the rising bars illustrate construction of the target vector, not a time evolution of the inscription or an optimisation trace. The target distribution encodes the date annotation, whereas the predicted distribution is the model's output. Neither an annotation range nor the mean of a predicted distribution establishes the exact historical date. The dates and probabilities here are illustrative, not measured Ithaca predictions.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/ithaca-date-interval-still.svg).

## Methodological cautions

- Validate measurement against human-coded gold standards
- Beware of training-data contamination when using LLMs on well-known texts
- Report prompts and model versions for reproducibility; closed models change silently
- Consider ethics of scraping and consent

## Key methods

Three methods are most relevant here. Each links to the page that explains it.

- [Transformer](../../theory/models/transformer/attention-is-all-you-need/index.md): the architecture behind the text-as-data and annotation tools described above (Vaswani et al., 2017).
- [InstructGPT and RLHF](../../theory/models/llm/instructgpt-rlhf/index.md): instruction-following models used as zero-shot annotators (Gilardi et al., 2023).
- [Agents](../../theory/models/agents/index.md): LLM agents used to simulate people and societies (Park et al., 2023; Park et al., 2024).

## References

### Seminal papers

- Salganik et al. (2020). Measuring the predictability of life outcomes with a scientific mass collaboration. *PNAS*. https://doi.org/10.1073/pnas.1915006117 — The Fragile Families Challenge, showing the limits of predicting life outcomes.
- Gilardi et al. (2023). ChatGPT outperforms crowd workers for text-annotation tasks. *PNAS*. https://doi.org/10.1073/pnas.2305016120 — Compares zero-shot ChatGPT annotations with crowd workers.
- Argyle et al. (2023). Out of One, Many: Using Language Models to Simulate Human Samples. *Political Analysis*. https://doi.org/10.1017/pan.2023.2 — Conditions language models on demographic backstories to simulate survey samples.
- Park et al. (2023). Generative Agents: Interactive Simulacra of Human Behavior. arXiv. https://arxiv.org/abs/2304.03442 — LLM agents in a simulated town that plan and remember.
- Park et al. (2024). LLM Agents Grounded in Self-Reports Enable General-Purpose Simulation of Individuals. arXiv. https://arxiv.org/abs/2411.10109 — Simulates individuals from interview transcripts and checks them against their survey responses.
- Jean et al. (2016). Combining satellite imagery and machine learning to predict poverty. *Science*. https://doi.org/10.1126/science.aaf7894 — Predicts poverty from satellite imagery with machine learning.
- Costello, Pennycook & Rand (2024). Durably reducing conspiracy beliefs through dialogues with AI. *Science*. https://doi.org/10.1126/science.adq1814 — Dialogues with an AI durably reduced conspiracy beliefs in a large experiment.
- Assael et al. (2022). Restoring and attributing ancient texts using deep neural networks. *Nature*. https://doi.org/10.1038/s41586-022-04448-z — Ithaca, a neural network for restoring and dating Greek inscriptions.

### Surveys and textbooks

- Ziems et al. (2024). Can Large Language Models Transform Computational Social Science? *Computational Linguistics*. https://doi.org/10.1162/coli_a_00502 — Review of how large language models can be used in computational social science.

[^ithaca-restoration]: Assael et al. (2022), https://doi.org/10.1038/s41586-022-04448-z — Describes confidence-ordered beam search and ranked restoration hypotheses in Methods.
[^ithaca-dates]: Assael et al. (2022), https://doi.org/10.1038/s41586-022-04448-z — Explains the categorical date distribution and decade-based interval targets.
