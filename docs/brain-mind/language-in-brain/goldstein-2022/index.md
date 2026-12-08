---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/neuroai
- theory/models/llm
- theory/models/transformer
tags:
- neuroscience
- language
aliases:
  - Goldstein 2022
  - Shared computational principles
  - Contextual embeddings and next-word prediction
---

# Shared Computational Principles for Language (Goldstein et al. 2022)

Goldstein et al. (2022) asked whether an autoregressive language model and the human brain share computational principles during real listening, or whether the similarity appears only in the final predictions. They recorded electrocorticography (ECoG) while people listened to a podcast, and compared the neural signals with GPT-2 on three properties: prediction before a word is heard, surprise after it is heard, and contextual embeddings for each word. The match was strongest for the contextual embeddings, and it improved as the context grew.

This page is part of [Language in the Brain](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Language models predict the next word, and so does the listener. The open question was whether the brain's prediction and the model's prediction line up word by word during natural speech, and whether the internal representations match as well. Earlier studies compared models with brains mostly on sentences or on the final outputs, so the temporal structure of the match was not clear.

## The approach

Nine participants listened to a 30-minute podcast while ECoG was recorded from electrodes placed for clinical reasons. For each word, the authors compared three things with GPT-2: the human predictability of the word, a surprise signal after the word was heard, and the contextual embedding of the word. They also used GloVe, a static word embedding, as a baseline.

The steps were:

1. Collect word-level predictions from human participants, and compare them with GPT-2's predictions for the same words.
2. Measure how well each electrode's signal encodes GPT-2 embeddings and GloVe embeddings.
3. Test whether neural activity before word onset predicts the upcoming word, and whether post-onset activity tracks surprise.
4. Decode word identity from neural signals, and compare the decoding performance across embedding types.

Step 2 is the comparison that separates contextual embeddings from static ones. Electrodes that encode GPT-2 can be compared with those that encode GloVe, site by site.

### Teaching animation: Prediction before onset, surprise after onset

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="Teaching animation: Prediction before onset, surprise after onset">
<img data-source-asset-urls src="../../../assets/concept-animations/language-onset-surprise-still.svg" data-motion-src="../../../assets/concept-animations/language-onset-surprise-motion.svg" data-still-src="../../../assets/concept-animations/language-onset-surprise-still.svg" width="640" alt="A fixed next-word distribution assigns rain probability 0.8 and snow 0.2. After the onset marker, alternative outcome bars grow to 0.322 and 2.322 bits respectively.">
</div>

[Static preview](../../../assets/concept-animations/language-onset-surprise-still.svg)

Goldstein et al. (2022) distinguish uncertainty before word onset from surprise about the word actually heard. In this constructed binary vocabulary, the distribution is fixed at rain = 0.8 and snow = 0.2 before either outcome is revealed. For a revealed word w, its surprisal is minus the base-2 logarithm of its pre-onset probability. If rain arrives, the result is 0.322 bits; if snow arrives instead, it is 2.322 bits. The two right-hand bars represent alternative outcomes, not two successive words; their growth reveals a calculated value rather than a time-varying probability. Distribution entropy before onset is the expected surprisal, not the surprisal of a particular outcome. The study related model-derived predictors to ECoG activity, not these numerical examples; the diagram's probabilities, timing and values are synthetic, and it does not identify a neural implementation.

On the MkDocs site, use **Play/Pause** (Enter or Space when focused); reduced-motion preferences keep the still image. Focus the diagram region to scroll horizontally on narrow screens. GitHub readers can open the static preview above. Original illustration licensed **CC BY-SA 4.0**.

### Teaching animation: Removing or shuffling contextual information

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/language-context-ablation-still.svg" data-motion-src="../../../assets/concept-animations/language-context-ablation-motion.svg" data-still-src="../../../assets/concept-animations/language-context-ablation-still.svg" alt="Two occurrences of the same word have vectors (1, 3) and (3, 1). Averaging makes both (2, 2); shuffling exchanges the original vectors across contexts." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

Goldstein et al. (2022, Fig. 6b) compared contextual embeddings with two controls for repeated occurrences of the same word. In this toy example, contexts A and B have vectors (1, 3) and (3, 1). Averaging assigns the same vector (2, 2) to both occurrences and removes occurrence-specific variation. Shuffling preserves the original collection of vectors but changes which context receives which vector. Both manipulations reduced neural encoding performance in the study. The changing bar lengths only illustrate the transition between endpoints, not intermediate computed embeddings in the shuffle. The two-dimensional values and two occurrences are invented; the paper's analysis used words with at least five occurrences, actual GPT-2 embeddings and ECoG recordings. A drop in encoding performance does not establish identical mechanisms in the brain and the language model.

On MkDocs, use **Play/Pause** (Enter or Space on the control); reduced-motion preferences retain the still image. Focus the region to scroll with arrow keys on narrow screens. [Static GitHub preview](../../../assets/concept-animations/language-context-ablation-still.svg). Original illustration licensed **CC BY-SA 4.0**.

## Results

Human predictability and GPT-2 predictions correlated at r = 0.79. The match improved as the context grew, from r = 0.46 at two words to about 0.79 at roughly 100 words.

GPT-2 contextual embeddings were encoded at 208 left-hemisphere electrodes and 34 right-hemisphere electrodes. Of the left-hemisphere sites, 71 were not found with GloVe. Decoding word identity with GPT-2 embeddings gave a mean ROC-AUC of 0.74, against 0.68 for GloVe. For unpredicted words, post-onset activity peaked around 400 ms after onset.

## Limitations

- The study has nine participants, so the generality across individuals is limited.
- ECoG is recorded only where clinical needs place electrodes. This constrains which regions can be studied.
- The authors argue for a biologically plausible framework. The results do not show that the brain implements a transformer.

## Connections

- **Method family**: the comparison of brain responses with transformer models is also on [Schrimpf et al. 2021](../schrimpf-2021/index.md), which uses fMRI and ECoG on sentences rather than a continuous podcast.
- **Model families**: the autoregressive model used here is on [Large Language Models](../../../theory/models/llm/index.md), and the transformer architecture is on [Transformer](../../../theory/models/transformer/index.md).
- **Static embeddings**: GloVe, the baseline in the study, is a static word embedding, described in [Pennington et al. 2014](https://aclanthology.org/D14-1162/).
- **Earlier framework**: the streams the regions are read against are in [Hickok and Poeppel 2007](../hickok-poeppel-2007/index.md).

## Open questions

- **Does the match hold for other people and other languages?** Nine participants and one podcast leave the generality open.
- **Is the similarity mechanistic?** Matching representations and predictions is evidence of shared structure, not of shared computation.

## References

### Seminal papers

- Goldstein, A., Zada, Z., Buchnik, E., Schain, M., Price, A., et al. (2022). Shared computational principles for language processing in humans and deep language models. *Nature Neuroscience*. https://doi.org/10.1038/s41593-022-01026-4 — Compares human ECoG responses with GPT-2 on prediction, surprise and contextual embeddings during a podcast.
- Schrimpf, M., Blank, I. A., Tuckute, G., Kauf, C., Hosseini, E. A., Kanwisher, N., Tenenbaum, J. B. & Fedorenko, E. (2021). The neural architecture of language: Integrative modeling converges on predictive processing. *PNAS*. https://doi.org/10.1073/pnas.2105646118 — Shows that the best transformer models predict nearly all explainable variance in neural responses to sentences.
- Pennington, J., Socher, R. & Manning, C. D. (2014). GloVe: Global Vectors for Word Representation. *EMNLP*. https://aclanthology.org/D14-1162/ — The static word embedding used as the baseline in the study.
- Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł. & Polosukhin, I. (2017). Attention Is All You Need. *NeurIPS*. https://arxiv.org/abs/1706.03762 — Introduces the transformer architecture behind the contextual embeddings.

### Articles and primary research

- Caucheteux, C. & King, J.-R. (2022). Brains and algorithms partially converge in natural language processing. *Communications Biology*. https://doi.org/10.1038/s42003-022-03036-1 — Compares language-model representations with brain recordings, and reports partial convergence between the two.
- Hickok, G. & Poeppel, D. (2007). The cortical organization of speech processing. *Nature Reviews Neuroscience*. https://doi.org/10.1038/nrn2113 — The dual-stream model that frames the cortical regions studied.
