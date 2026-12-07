---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/cognitive-science
- brain-mind/neuroai
tags:
- emotion
- psychology
aliases:
  - Russell 1980
  - Circumplex model of affect
  - Valence and arousal
---

# Circumplex Model of Affect (Russell 1980)

Russell (1980) proposed that emotional states can be placed on a circle defined by two dimensions, valence and arousal. Words such as "happy", "sad", "calm" and "angry" fall at particular points on the circle, and their relations follow from the angles between them. The model is a dimensional alternative to lists of discrete emotions, and it is still widely used to measure and to label affect in psychology and in affective computing.

This page is part of [Emotion and Affective Computing](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Emotion words are numerous and overlap. Researchers wanted to know whether the variety of emotional language could be reduced to a small structure, and whether that structure reflects how people actually experience emotion. A discrete list makes the boundaries between states hard to draw, and it does not explain why some emotions feel similar.

## The approach

Russell studied how people judge the similarity of emotion words. Participants rated how closely pairs of words related to each other, and the pattern of similarity was analysed to find the underlying dimensions. The analysis pointed to two axes, a pleasant-unpleasant axis (valence) and an activated-deactivated axis (arousal), arranged in a circle.

The steps were:

1. Collect judgements of similarity between emotion words.
2. Analyse the pattern to find the dimensions that best describe the words.
3. Arrange the words on a circle defined by valence and arousal, so that similar words lie close together.
4. Read the relations between states from their positions, such as opposite words lying across the circle.

Step 4 gives the model its explanatory power. A state is defined by its position, not by a label.

### Teaching animation: Moving along valence and arousal axes

<div class="concept-motion-scroll" tabindex="0" role="region" aria-label="Teaching animation: Moving along valence and arousal axes">
<img data-source-asset-urls src="../../../assets/concept-animations/affect-axis-movement-still.svg" data-motion-src="../../../assets/concept-animations/affect-axis-movement-motion.svg" data-still-src="../../../assets/concept-animations/affect-axis-movement-still.svg" width="640" alt="A point moves vertically from positive valence and low arousal to higher arousal, then horizontally toward negative valence with arousal fixed.">
</div>

[Static preview](../../../assets/concept-animations/affect-axis-movement-still.svg)

Russell (1980) represents affective concepts in a two-dimensional space, with pleasantness along the horizontal axis and arousal along the vertical axis. Follow the teal marker: A to B increases arousal at fixed positive valence (from a relaxation-like to an excitement-like region); B to C decreases valence at fixed high arousal (toward distress). The circle and labels are schematic guides rather than measured coordinates. This deliberately constructed path isolates the meaning of each coordinate; the animation is not an observed emotional trajectory, a transition-probability model, evidence of statistically independent affect dimensions, or a diagnostic classification. In particular, the same coordinates need not uniquely identify an emotion.

On the MkDocs site, use **Play/Pause** (Enter or Space when focused); reduced-motion preferences keep the still image. Focus the diagram region to scroll horizontally on narrow screens. GitHub readers can open the static preview above. Original illustration licensed **CC BY-SA 4.0**.

## Results

The paper reports that the emotion words fall into a circular arrangement defined by valence and arousal, and that the arrangement accounts for much of the similarity structure in the judgements. The results are qualitative in the summary used for this page. Check the full paper before quoting figures.

## Limitations

- The model is built from judgements of words, which may not match how people feel in real situations.
- Two dimensions leave out some distinctions, such as the difference between anger and fear, which share high arousal and negative valence.
- Measures based on the model depend on the scales used, and results vary across cultures and languages.

## Connections

- **Discrete alternative**: the view that a small set of basic emotions exists, set against this model, is cited on the [parent page](../index.md) (Ekman 1992).
- **Brain systems**: the circuits that generate the arousal and threat signals the model describes are on [LeDoux 2000](../emotion-circuits/index.md).
- **Cognitive science**: how appraisal relates to dimensional states is on [Cognitive Science](../../cognitive-science/index.md).
- **Affective computing**: using dimensional labels to recognise emotion in machines is on the [parent page](../index.md).

## Open questions

- **Are two dimensions enough?** Adding a dominance or control dimension improves some distinctions, and it is debated whether it is a basic axis.
- **Do the dimensions map onto brain signals?** Links between valence, arousal and neural measures are still being tested.

## References

### Seminal papers

- Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*. https://doi.org/10.1037/h0077714 — Proposes that emotional states lie on a circle defined by valence and arousal.
- LeDoux, J. E. (2000). Emotion circuits in the brain. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.neuro.23.1.155 — The amygdala-centred circuits that generate the arousal and threat signals the model describes.

### Surveys and reviews

- Ekman, P. (1992). An argument for basic emotions. *Cognition and Emotion*. https://doi.org/10.1080/02699939208411068 — The discrete basic-emotion view that the dimensional model is set against.
- Lindquist, K. A., Wager, T. D., Kober, H., Bliss-Moreau, E. & Barrett, L. F. (2012). The brain basis of emotion: a meta-analytic review. *Behavioral and Brain Sciences*. https://doi.org/10.1017/S0140525X11000446 — A meta-analysis of how emotional states map onto brain regions.
- Picard, R. W. (1997). *Affective Computing*. MIT Press. https://www.computerhistory.org/collections/catalog/102628597 — Uses dimensional and discrete models of affect to build systems that recognise emotion.
