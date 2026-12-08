---
status: complete
last_reviewed: 2026-10-28
related:
- brain-mind/neuroscience
- brain-mind/memory-learning
tags:
- neuroscience
- emotion
aliases:
  - LeDoux 2000
  - Emotion circuits
  - Threat circuit
---

# Emotion Circuits in the Brain (LeDoux 2000)

LeDoux (2000) reviewed the circuits in the brain that detect threat and produce fear responses, with the amygdala at the centre. Sensory input reaches the amygdala by a fast route, and an output path drives the autonomic and behavioural responses. The review set out a framework that has guided work on fear conditioning ever since, and it made the amygdala the best-studied hub of emotional learning.

This page is part of [Emotion and Affective Computing](../index.md). The parent page gives the overview; this page covers the method and its evidence.

## The problem

Fear responses can be learned quickly, and they can be recalled long after the original event. The question was which brain pathways carry the threat signal, and where the learning that links a stimulus to a threat takes place. Earlier accounts combined many structures without a clear picture of how they connect.

## The approach

The review draws on animal studies of fear conditioning, in which a neutral stimulus is paired with an aversive one. It traces the sensory inputs to the amygdala, the connections within it, and the outputs that drive responses. It then proposes a circuit that accounts for the conditioned response.

The steps of the proposed circuit are:

1. Sensory information about a stimulus reaches the lateral amygdala, both directly from the thalamus and through cortex.
2. Learning within the amygdala links the stimulus to the threat, so that the stimulus alone later triggers a response.
3. The central amygdala sends output to brainstem and hypothalamic structures that drive autonomic and behavioural responses.
4. Cortical pathways modulate these responses, and can refine the appraisal of a threat.

Step 2 is the core of the account. Fear learning is plastic, and it depends on changes in the amygdala's inputs.

### Visual intuition: Auditory routes converge

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scrollable teaching animation" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/ledoux-auditory-threat-routes-still.svg" data-motion-src="../../../assets/concept-animations/ledoux-auditory-threat-routes-motion.svg" data-still-src="../../../assets/concept-animations/ledoux-auditory-threat-routes-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block;" alt="Blue and teal signals travel from auditory thalamus directly and via auditory cortex to the lateral amygdala. An orange marker proceeds from LA through CE to defensive responses.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* LeDoux (2000, Figure 3) describes auditory thalamic and cortical inputs to the lateral amygdala (LA), with central amygdala (CE) output involved in defensive responses through downstream structures. The blue route omits cortical processing; the teal route includes auditory cortex. Moving dots make the distinct paths and their convergence visible; orange indicates the downstream route. The display groups several thalamic and cortical nuclei and omits intermediate amygdala and output circuitry. The arrival order and dot speed are illustrative, not measured latencies; the routes can operate in parallel, and a signal arriving at LA is not sufficient evidence for a subjective feeling of fear.

On MkDocs, use Play/Pause (Tab, then Enter or Space); focus the diagram to scroll horizontally or swipe on small screens. Reduced-motion users can keep the still image. [GitHub static preview](../../../assets/concept-animations/ledoux-auditory-threat-routes-still.svg).

### Visual intuition: Acquisition versus expression

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Scrollable teaching animation" style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/ledoux-cue-conditioning-still.svg" data-motion-src="../../../assets/concept-animations/ledoux-cue-conditioning-motion.svg" data-still-src="../../../assets/concept-animations/ledoux-cue-conditioning-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block;" alt="Three time strips show a tone alone before conditioning, a tone paired with an aversive event, and a tone alone after conditioning with a defensive response. A cursor reveals each strip.">
</div>
</div>

*Original teaching animation, CC BY-SA 4.0.* In the example, a relatively neutral tone (conditioned stimulus, CS) initially produces no learned defensive response. During acquisition the tone is paired with an aversive unconditioned stimulus (US); in a later test, the tone by itself can elicit a conditioned defensive response (LeDoux, 2000, Figure 1 and p. 160). Blue and orange bars mark stimuli; teal marks an illustrative defense response. Each column is a separate trial type, not a claim that one pairing always suffices. The lengths, onset times and binary bars are schematic, not measurements, a synaptic learning rule, or a prediction of behavior. Absence of a teal bar means absence of the illustrated response, not absence of all neural or orienting activity.

On MkDocs, use Play/Pause (Tab, then Enter or Space); focus the diagram to scroll horizontally or swipe on small screens. Reduced-motion users can keep the still image. [GitHub static preview](../../../assets/concept-animations/ledoux-cue-conditioning-still.svg).

## Results

The review reports that the amygdala is necessary for conditioned fear, and that it receives sensory input that can carry a threat signal before cortical processing is complete. The findings are summarised qualitatively. Check the full text before quoting specific results.

## Limitations

- The circuit is built mostly from rodent studies, and its direct application to human emotion needs separate evidence.
- The amygdala is not the only structure involved, and its role in other emotions is less clear.
- The review describes fear more clearly than other emotional states.

## Connections

- **Dimensional model**: how these threat signals map onto arousal and valence is on [Russell 1980](../circumplex-model/index.md).
- **Memory**: the synaptic plasticity that supports fear learning is discussed on [Memory & Learning in the Brain](../../memory-learning/index.md).
- **Neuroscience background**: the amygdala and the wider limbic system are summarised on [Neuroscience Basics](../../neuroscience/index.md).
- **Emotion overview**: the wider picture, including affective computing, is on the [parent page](../index.md).

## Open questions

- **Do humans share the same threat circuit?** Human imaging supports a role for the amygdala, but the detailed pathways are harder to resolve.
- **How do cortical appraisals change the fast route?** The modulation of the fast pathway by cortex is still being mapped.

## References

### Seminal papers

- LeDoux, J. E. (2000). Emotion circuits in the brain. *Annual Review of Neuroscience*. https://doi.org/10.1146/annurev.neuro.23.1.155 — Reviews the amygdala-centred circuits for fear and threat.

### Surveys and reviews

- Lindquist, K. A., Wager, T. D., Kober, H., Bliss-Moreau, E. & Barrett, L. F. (2012). The brain basis of emotion: a meta-analytic review. *Behavioral and Brain Sciences*. https://doi.org/10.1017/S0140525X11000446 — A meta-analysis that questions whether each emotion has a dedicated circuit.
- Russell, J. A. (1980). A circumplex model of affect. *Journal of Personality and Social Psychology*. https://doi.org/10.1037/h0077714 — The dimensional model of affect that the threat signal maps onto.
- Ekman, P. (1992). An argument for basic emotions. *Cognition and Emotion*. https://doi.org/10.1080/02699939208411068 — The basic-emotion view, which the circuit account tests for fear.
- Picard, R. W. (1997). *Affective Computing*. MIT Press. https://www.computerhistory.org/collections/catalog/102628597 — Sets out the field of machines that recognise emotion, which does not depend on the detail of these circuits.
