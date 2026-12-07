---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/language-in-brain
- brain-mind/cognitive-science
tags:
- psychology
- development
- language
aliases:
  - Saffran 1996
  - Statistical learning in infants
  - Transitional probabilities
---

# Statistical Learning in Infants (Saffran, Aslin & Newport 1996)

Saffran, Aslin and Newport (1996) showed that eight-month-old infants can detect word-like units in continuous speech after only a few minutes of exposure. The infants heard a stream of syllables with no pauses or stress marking word boundaries. They then distinguished sequences that had high transition probabilities, meaning that one syllable reliably followed another, from sequences that did not. The result showed that infants extract structure from the statistics of their input, which is one of the foundations of the statistical-learning account of language acquisition.

This page is part of [Developmental Cognition and How Children Learn](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Speech arrives as a continuous sound, and infants must find where words begin and end before they know what the words mean. Early accounts relied on stress, pauses or the meaning of words, which are not always available. The question was whether the statistics of the sound stream alone could provide the segmentation cues infants need.

## The approach

Infants were familiarised with a continuous stream of syllables, generated from a few nonsense words strung together in random order. Within the stream, the syllables inside a word followed one another with high probability, while syllables across word boundaries did not. After a short exposure, the infants were tested on two sequences of syllables, one that had been a word in the stream and one that had crossed a boundary.

The steps were:

1. Play infants a continuous stream of syllables with no pauses or stress marking word boundaries.
2. Vary the transition probabilities so that syllables within a word follow one another reliably, and syllables across boundaries do not.
3. Test infants on a sequence that was a word in the stream and a sequence that spanned a boundary.
4. Compare listening times, to see which sequence the infants recognised as familiar.

Step 2 is what makes the statistics the only cue. The design removes stress and pauses, so any preference must come from the transition structure.

### Visual intuition: From stream to transitions

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/stat-learning-transition-counts-still.svg" data-motion-src="../../../assets/concept-animations/stat-learning-transition-counts-motion.svg" data-still-src="../../../assets/concept-animations/stat-learning-transition-counts-still.svg" alt="A two-syllable window counts ba to di twice, di to ku once, ku to ba once and di to pa once. Normalising by outgoing observations gives 1, 0.5, 1 and 0.5." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* Slide a two-syllable window across the six-token stream `ba di ku ba di pa`. Each adjacent pair contributes one count; the blue bars grow as those observations arrive. After counting, divide each pair count by the number of observed outgoing transitions from its first syllable (the final syllable has no observed successor). The resulting estimates are ba→di = 2/2, di→ku = 1/2, ku→ba = 1/1 and di→pa = 1/2. The sample is deliberately tiny: low conditional probability can be a candidate boundary cue, not proof of a boundary. A probability of one from a single observation is not strong evidence of certainty. The bar growth is a visual reveal of discrete counts, not a fractional count. This stream is synthetic, not a stimulus or infant measurement from the paper.

On MkDocs, use Play/Pause (Enter or Space on the control); focus the diagram region to scroll with arrow keys or swipe horizontally on a narrow screen. The [static GitHub preview](../../../assets/concept-animations/stat-learning-transition-counts-still.svg) shows the completed example.

### Visual intuition: Same count, different probability

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scroll the teaching diagram horizontally" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/stat-learning-matched-frequency-still.svg" data-motion-src="../../../assets/concept-animations/stat-learning-matched-frequency-motion.svg" data-still-src="../../../assets/concept-animations/stat-learning-matched-frequency-still.svg" alt="Both A to B and C to D have two target observations, but their contexts have two and four outgoing observations respectively, so conditional probabilities are 1.00 and 0.50." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original animated teaching visual, CC BY-SA 4.0.* Two contexts have the same target-pair count: A is followed twice by B; C is followed twice by D and twice by E. The blue tokens show the target successors and grey tokens show alternatives. When all observations have appeared, divide by the context-specific totals: 2/2 = 1.00 versus 2/4 = 0.50. The growing teal bars reveal these final ratios rather than a time-varying probability estimate. This illustrates why equal raw frequencies need not imply equal conditional probabilities. Aslin, Saffran and Newport (1998) tested this distinction with words and boundary-spanning part-words matched in frequency but differing in transitional probabilities. The toy symbols and counts here are not their experimental corpus or results, and the illustration does not establish the algorithm infants use internally.

On MkDocs, use Play/Pause (Enter or Space on the control); focus the diagram region to scroll with arrow keys or swipe horizontally on a narrow screen. The [static GitHub preview](../../../assets/concept-animations/stat-learning-matched-frequency-still.svg) shows the completed example.

## Results

The paper reports that after a few minutes of exposure, the eight-month-old infants listened differently to the familiar word-like sequences than to the boundary sequences. The summary used for this page gives this qualitatively. Check the full paper before quoting specific values.

## Limitations

- The stream was artificial, with nonsense words and no meaning, so the generality to natural speech needs separate evidence.
- The task shows detection of statistical structure, not understanding of words or grammar.
- The effect size and its persistence over time depend on the details of the exposure and the test.

## Connections

- **Language in the brain**: how the adult language system handles speech segmentation is on [Language in the Brain](../../language-in-brain/index.md).
- **Looking-time paradigm**: the method used to test object knowledge in infants is on [Baillargeon et al. 1985](../violation-of-expectation/index.md).
- **Complexity**: the finding that infants prefer intermediate complexity is in [Kidd et al. 2012](../index.md), summarised on the parent page.
- **Cognitive science**: how statistical learning relates to adult cognition is in [Cognitive Science](../../cognitive-science/index.md).

## Open questions

- **How far does statistical learning go?** It explains segmentation well, but whether it extends to grammar, meaning and abstract rules is contested.
- **Is statistical learning separate from core knowledge?** The two may use different mechanisms, and their interaction is still being studied.

## References

### Seminal papers

- Saffran, J. R., Aslin, R. N. & Newport, E. L. (1996). Statistical learning by 8-month-old infants. *Science*. https://doi.org/10.1126/science.274.5294.1926 — Shows that infants detect word-like units from transition probabilities in a continuous syllable stream.
- Aslin, R. N., Saffran, J. R. & Newport, E. L. (1998). Computation of conditional probability statistics by 8-month-old infants. *Psychological Science*, 9(4), 321–324. https://doi.org/10.1111/1467-9280.00063 — Controls the frequency of test words and part-words to isolate the contribution of transitional probability to segmentation.
- Baillargeon, R., Spelke, E. S. & Wasserman, S. (1985). Object permanence in five-month-old infants. *Cognition*. https://doi.org/10.1016/0010-0277(85)90008-3 — Another looking-time study, of infant expectations about objects.

### Surveys and reviews

- Spelke, E. S. & Kinzler, K. D. (2007). Core knowledge. *Developmental Science*. https://doi.org/10.1111/j.1467-7687.2007.00569.x — The core-knowledge view that statistical learning is contrasted with.
- Lake, B. M., Ullman, T. D., Tenenbaum, J. B. & Gershman, S. J. (2017). Building machines that learn and think like people. *Behavioral and Brain Sciences*. https://doi.org/10.1017/S0140525X16001837 — Discusses how learning from limited data in children relates to machine learning.
- Kidd, C., Piantadosi, S. T. & Aslin, R. N. (2012). The Goldilocks effect: human infants allocate attention to visual sequences that are neither too simple nor too complex. *PLoS ONE*. https://doi.org/10.1371/journal.pone.0036399 — Shows that infants attend to sequences of intermediate complexity, which bears on which statistical patterns they pick up.
