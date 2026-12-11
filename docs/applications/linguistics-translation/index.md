---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/models/nlp
  - theory/models/transformer
  - brain-mind/attention-brain-machine
aliases:
  - 語言學與機器翻譯
  - Machine translation
  - Linguistics
---

# Linguistics and Machine Translation

AI now does most of the work of translating text between languages, and it is increasingly used to study language itself. This page covers how AI is used in translation and linguistic research. The underlying language models are described in [Natural Language Processing](../../theory/models/nlp/index.md).

## Landscape

| Area | Examples |
|---|---|
| Text translation | Commercial and open neural machine translation for documents, websites and chat |
| Speech translation | Spoken input translated to text or speech, used in travel and meetings |
| Corpus linguistics | Large annotated corpora and automatic tagging of grammar and meaning |
| Low-resource languages | Translation and documentation for languages with little written data |
| Literary and specialist translation | Drafting tools used by translators, with human review |
| Language learning | Automatic feedback on grammar, pronunciation and vocabulary |

## From rules to neural models

Machine translation began with hand-written rules, then moved to statistical models that learned phrase correspondences from parallel text. The standard reference for that period is Koehn's textbook (see References). Since about 2014, neural models have replaced most of the statistical pipeline.

## Key methods

Three landmark ideas shaped neural translation. Each links to the page that explains it.

- [Attention for alignment (Bahdanau et al. 2014)](../../theory/models/transformer/bahdanau-attention/index.md): the decoder learns to look back at the source words most relevant to each output word.
- [Transformer (Vaswani et al. 2017)](../../theory/models/transformer/attention-is-all-you-need/index.md): attention alone replaces recurrence, which made training faster and is the basis of current systems.
- Subword units: splitting rare words into smaller pieces, so the vocabulary does not have to list every word (Sennrich et al. 2015, see References).

## Low-resource languages

Most of the world's languages have little parallel text, so systems trained on web data serve them poorly. The NLLB project (2022) built a system covering 200 languages, with new datasets gathered by interviewing native speakers. Its authors report large gains over earlier systems, but the quality gap between high-resource and low-resource languages remains, and a single benchmark cannot show how a system works for every community.

### Back-translation: which side is synthetic?

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/translation-backtranslation-pairs-still.svg" width="640" data-motion-src="../../assets/concept-animations/translation-backtranslation-pairs-motion.svg" data-still-src="../../assets/concept-animations/translation-backtranslation-pairs-still.svg" alt="Two original target sentences y1 and y2 enter a reverse target-to-source translator, yielding synthetic source sentences. Each synthetic source is paired with its original target to train the forward source-to-target model.">
</div>

*Original instructional animation, CC BY-SA 4.0.* Sennrich et al. (2016) use target-language monolingual text to create additional training pairs.[^translation-back] Follow the moving markers from the original target sentences (green), through a reverse translation model, to generated source sentences (orange). The lower row reuses those generated sentences as inputs and the unchanged original target sentences as supervision for the forward model. Each index denotes a separate pair, not a concatenated sentence. The moving markers illustrate data flow, not decoder steps or measured training dynamics. Generated source text may contain translation errors, and the benefit depends on the reverse model and the data domain.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/translation-backtranslation-pairs-still.svg).

## Evaluation

- Automatic scores such as BLEU compare system output with reference translations. They correlate only roughly with human judgement, and they can mislead when references are few.
- Human evaluation is the standard for publication, but it is slow and costly.
- Safety checks, such as toxicity benchmarks, are now part of major multilingual evaluations.

### BLEU: clip repeated matches

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/translation-bleu-clipped-unigrams-still.svg" width="640" data-motion-src="../../assets/concept-animations/translation-bleu-clipped-unigrams-motion.svg" data-still-src="../../assets/concept-animations/translation-bleu-clipped-unigrams-still.svg" alt="The reference is A B B C and the candidate is A A A B. A scan accepts the first A and the B, rejects two excess A tokens, and yields clipped unigram precision 2 out of 4 rather than 4 out of 4.">
</div>

*Original instructional animation, CC BY-SA 4.0.* BLEU's modified n-gram precision caps each candidate n-gram's count at its largest count in any single reference.[^translation-bleu] Follow the scan of candidate tokens: the first A consumes the reference's one A, so the next two As do not count. One B counts even though the reference has two Bs. The denominator remains four candidate unigrams. An unclipped membership count would give 4/4, but clipped unigram precision is 2/4. The scan order is illustrative; the actual count is independent of the order in which matching occurrences are assigned. These toy tokens are not measured translations. Full corpus BLEU aggregates clipped counts for several n-gram orders, uses a geometric mean and a brevity penalty, and is not itself a semantic accuracy measure.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/translation-bleu-clipped-unigrams-still.svg).

## Risks

- **Errors in high-stakes text.** A mistranslated medical instruction or legal clause can cause real harm, so professional review is still needed.
- **Bias and stereotyping** carried over from training data, for example gendered pronouns in occupations.
- **Language endangerment.** Automatic tools may spread a dominant language's norms and reduce incentives to document minority languages.

## Connections

- Attention in translation was named by analogy to selective attention in the brain. The analogy is loose; see [Attention in Brains & Machines](../../brain-mind/attention-brain-machine/index.md).
- Language models used for translation are covered in [Natural Language Processing](../../theory/models/nlp/index.md).

## Open questions

- How well do translation systems handle languages with no written standard, dialects and code-switching?
- How should translation quality be measured when there is no single correct answer?
- Can machine-assisted translation improve the work of human translators, without lowering pay or quality?

## References

### Seminal papers

- Bahdanau, D., Cho, K. & Bengio, Y. (2014). Neural Machine Translation by Jointly Learning to Align and Translate. arXiv. https://arxiv.org/abs/1409.0473 — Introduces learned soft alignment between source and target words, so the model no longer compresses a sentence into one fixed vector.
- Vaswani, A. et al. (2017). Attention Is All You Need. NeurIPS. https://arxiv.org/abs/1706.03762 — Introduces the Transformer, which uses attention alone and improves translation quality while training faster.
- Sennrich, R., Haddow, B. & Birch, A. (2015). Neural Machine Translation of Rare Words with Subword Units. arXiv. https://arxiv.org/abs/1508.07909 — Splits rare words into subword units, so neural systems can translate words they have not seen before.
- NLLB Team (2022). No Language Left Behind: Scaling Human-Centered Machine Translation. arXiv. https://arxiv.org/abs/2207.04672 — A translation system for 200 languages, built with new datasets and an open evaluation across more than 40,000 language pairs.

- Sennrich, R., Haddow, B. & Birch, A. (2016). Improving Neural Machine Translation Models with Monolingual Data. ACL. https://aclanthology.org/P16-1009/ — Generates synthetic source sentences from target-language monolingual data for additional supervised translation training.
- Papineni, K., Roukos, S., Ward, T. & Zhu, W.-J. (2002). BLEU: a Method for Automatic Evaluation of Machine Translation. ACL. https://aclanthology.org/P02-1040/ — Defines clipped n-gram precision, geometric aggregation and brevity penalty for corpus-level translation evaluation.

### Surveys and textbooks

- Koehn, P. (2009). *Statistical Machine Translation*. Cambridge University Press. https://www.cambridge.org/core/books/statistical-machine-translation/94EADF9F680558E13BE759997553CDE5 — A textbook on statistical machine translation, covering word-based, phrase-based and tree-based models, and evaluation.

[^translation-back]: Sennrich et al. (2016), [Improving Neural Machine Translation Models with Monolingual Data](https://aclanthology.org/P16-1009/) — Pairs target-side monolingual text with automatic back-translations.
[^translation-bleu]: Papineni et al. (2002), [BLEU: a Method for Automatic Evaluation of Machine Translation](https://aclanthology.org/P02-1040/) — Defines modified n-gram precision and corpus aggregation.
