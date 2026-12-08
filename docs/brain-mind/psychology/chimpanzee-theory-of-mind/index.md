---
status: complete
last_reviewed: 2026-10-28
aliases:
  - 黑猩猩心智理論測驗
  - Chimpanzee theory of mind
---

# Chimpanzee Theory-of-Mind Test (Premack & Woodruff 1978)

Premack and Woodruff asked whether a chimpanzee can attribute goals to a human actor. The chimpanzee watched videotapes of a person struggling with a problem, then chose between photographs of possible solutions. The paper introduced the term *theory of mind* for this capacity. It is the parent topic's first landmark method; see [Psychology & AI](../index.md).

## Problem

Can an animal infer what another agent is trying to do, or does it only respond to the visible action? A test has to separate goal attribution from simply reacting to what is seen.

## Core idea

If the chimpanzee reliably picks the photograph that solves the actor's problem, the authors argue that it understood the actor's goal and not only the movements it saw. The actor is shown as stuck, so the choice of solution reveals what the chimpanzee takes the actor to want.

## Procedure

1. Show an adult chimpanzee a series of videotaped scenes of a human actor struggling with a variety of problems.
2. Present several photographs of possible solutions, one of which solves the problem shown.
3. Record which photograph the chimpanzee chooses.
4. Infer goal attribution from a consistent choice of the correct photograph.

### Visual intuition: the problem determines the solution

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="The same stick and key choices are compared for an out-of-reach reward and a locked gate; the stick extends reach, whereas the key releases the lock." style="width:100%;overflow-x:auto">
<div style="width:640px">
<img data-source-asset-urls="true" src="../../../assets/concept-animations/tom-problem-solution-still.svg" data-motion-src="../../../assets/concept-animations/tom-problem-solution-motion.svg" data-still-src="../../../assets/concept-animations/tom-problem-solution-still.svg" alt="The same stick and key choices are compared for an out-of-reach reward and a locked gate; the stick extends reach, whereas the key releases the lock." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block">
</div>
</div>

*Original AI Wiki teaching animation, CC BY-SA 4.0.* Premack and Woodruff (1978, in References) included inaccessible food and a trapped actor among their filmed problems. The two rows here use a shared schematic candidate set to expose the constraint-dependent mapping: the stick extends the actor's reach; the key releases the lock so the gate can open. The green outlines identify compatible options. The right column visualizes hypothetical outcomes for teaching, not what the chimpanzee did during the test (it selected a photograph), and the growing stick is a reveal of available reach, not physical elongation. These are simplified scenes and candidate choices, not reproduced stimuli or measured responses. Correct selection is compatible with goal attribution but does not by itself exclude learned scene–object associations or establish false-belief understanding.

On MkDocs, use Play/Pause (Enter or Space on the focused control). Reduced-motion readers can retain the still; on narrow screens focus the diagram region and use the left/right arrow keys, or swipe horizontally. [GitHub-readable static preview](../../../assets/concept-animations/tom-problem-solution-still.svg).

## Results

The abstract reports that the chimpanzee made a consistent choice of the correct photographs. It gives no trial counts or statistics, so the numbers have to be checked in the full paper.

## Limitations

- The study tests a single adult chimpanzee, so it cannot show how typical the result is.
- Simpler explanations, such as learned associations between scenes and pictures, have to be ruled out before goal attribution is accepted. Whether the design does this is still debated.
- The test concerns goals in one narrow setting. It does not separately test beliefs about the world, which later work on false belief addresses.

## Connections

- The later question for machines is covered in [False-belief tests on language models](../false-belief-llms/index.md).
- The mental-state ideas behind the test connect to the [Theory of mind](../index.md) discussion on the parent page.

## References

### Seminal papers

- Premack, D. & Woodruff, G. (1978). Does the chimpanzee have a theory of mind? *Behavioral and Brain Sciences*. https://doi.org/10.1017/S0140525X00076512 — Introduces the term "theory of mind" and a videotape test of whether a chimpanzee attributes goals to a human actor.
- Rabinowitz, N. C. et al. (2018). Machine Theory of Mind. arXiv. https://arxiv.org/abs/1802.07740 — ToMnet, a meta-learned network that models other agents' behaviour and passes a Sally–Anne false-belief test in gridworlds.
- Sap, M. et al. (2022). Neural Theory-of-Mind? On the Limits of Social Intelligence in Large LMs. arXiv. https://arxiv.org/abs/2210.13312 — Finds that GPT-3 scores well below human accuracy on social and theory-of-mind questions.
- Ullman, T. (2023). Large Language Models Fail on Trivial Alterations to Theory-of-Mind Tasks. arXiv. https://arxiv.org/abs/2302.08399 — Small changes that keep the same principles reverse reported LLM successes on theory-of-mind tasks.
- Shapira, N. et al. (2023). Clever Hans or Neural Theory of Mind? Stress Testing Social Reasoning in Large Language Models. arXiv. https://arxiv.org/abs/2305.14763 — Adversarial tests show that LLM social reasoning is inconsistent and may rely on shallow heuristics.
