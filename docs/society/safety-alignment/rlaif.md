---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/paradigms/reinforcement-learning/learning-from-human-feedback
tags:
  - alignment
  - AI feedback
aliases:
  - RLAIF
  - Reinforcement learning from AI feedback
  - 基於 AI 回饋的強化學習
---

# Reinforcement learning from AI feedback (RLAIF)

Reinforcement learning from AI feedback (RLAIF) replaces the human preference labels used in RLHF with labels produced by a language model. The learning procedure stays the same: a reward model is trained on preference pairs, and a policy is optimised against it with reinforcement learning. Lee et al. (2024) study this substitution directly and report that AI labels can train a policy about as well as human labels on the tasks they test.

## Problem

RLHF needs many human comparisons of model responses. Each comparison takes time and money, and raters disagree with one another. The question is whether a capable language model can give preference labels that are good enough to train a reward model, so that the human effort can be reduced or moved to a smaller set of checks.

## Core idea

Use an off-the-shelf language model as the labeller. For each prompt and pair of responses, ask the labeller which response is better, and use its probability for each answer as a soft label. Train the reward model on these labels, then run reinforcement learning as in RLHF. The method is a change in the source of labels, not in the reinforcement learning step, which is why it can be compared directly with RLHF.

## Equation or algorithm

1. Sample a prompt $x$ and two responses $y_1, y_2$ from the current policy.
2. Ask the labeller model which response is better. Normalise the probabilities of the two answer tokens with a softmax to get the preference $p$ for $y_1$, and average over both orders of the pair to reduce position bias.
3. Train a reward model $r_\phi$ on the soft labels, with a cross-entropy loss on the softmax of its scores for the two responses. For two responses this is mathematically the same as a Bradley–Terry loss on the score difference, the form used for human labels.

4. Optimise the policy against $r_\phi$ with reinforcement learning, usually with a penalty that keeps the policy close to the starting model.

Lee et al. (2024) also describe a direct variant, d-RLAIF, which skips step 3. The labeller scores responses during reinforcement learning, so no separate reward model is trained.

### Visual walkthrough

<div role="region" tabindex="0" aria-label="Scrollable concept animation" style="overflow-x:auto;max-width:100%"><div style="width:640px;min-width:640px"><img data-source-asset-urls src="../../assets/concept-animations/rlaif-order-aligned-preferences-still.svg" data-motion-src="../../assets/concept-animations/rlaif-order-aligned-preferences-motion.svg" data-still-src="../../assets/concept-animations/rlaif-order-aligned-preferences-still.svg" width="640" height="360" style="display:block;width:640px;min-width:640px;max-width:none;height:auto" alt="Two AI labeler passes reverse response order. The second row moves into response identity order before averaging A to 0.70 and B to 0.30."></div></div>

Focus the figure with Tab, then use the Left and Right arrow keys to scroll. MkDocs provides Play/Pause and a reduced-motion fallback.

*Original continuous teaching animation, CC BY-SA 4.0.* Follow the two cards in the second row: the labeler sees A then B in the first pass and B then A in the second. The normalized slot probabilities are (0.80, 0.20) and (0.40, 0.60), respectively. After remapping the second pass to response identity, the soft target is A = (0.80 + 0.60)/2 = 0.70 and B = (0.20 + 0.40)/2 = 0.30. Averaging the first slots directly would incorrectly give A = 0.60. This order-averaging step follows the procedure described by Lee et al. (2024); it can mitigate position bias but cannot eliminate all labeler biases. The probabilities are synthetic, not measured model outputs. The soft target is subsequently used to train the reward model, not a direct policy update. [GitHub-readable static overview](../../assets/concept-animations/rlaif-order-aligned-preferences-still.svg).

## Results

Lee et al. (2024) compare RLAIF and RLHF on summarisation and on helpful dialogue. Against the supervised baseline, RLAIF wins 71% of comparisons on summarisation and RLHF wins 73%; on helpful dialogue the figures are 63% and 64%. The paper reports these gaps as not statistically significant. The abstract says RLAIF achieves comparable performance to RLHF, and that it can beat the supervised baseline even when the labeller is the same size as the policy, or is the policy's own starting checkpoint. For the same-checkpoint case, the body ties the result to d-RLAIF, which beats the supervised baseline 66% of the time on helpful dialogue. The abstract describes d-RLAIF as superior to standard RLAIF, and the body describes it more cautiously as matching or outperforming it. On summarisation, d-RLAIF beats same-size RLAIF 60% of the time, which the paper reports as significant. These are results from the authors' own evaluation protocols.

## Limitations

- **Labeller bias.** The labeller's preferences become the training target. If it favours particular styles or positions, the reward model learns those preferences too.
- **Self-preference.** A model that labels its own outputs, or outputs close to its own, may prefer them for reasons unrelated to quality.
- **Labeller ceiling.** The policy is trained toward what the labeller can judge. On tasks the labeller cannot evaluate well, the signal is weak, which is the central difficulty of [scalable oversight](scalable-oversight.md).
- **Narrow evidence.** The reported comparisons cover a few tasks. Results on coding, long-horizon agents or open-ended research are not established by these experiments.
- **Reward hacking.** The reward model is still a proxy, and over-optimising it can reduce true quality, as described in [reward hacking](reward-hacking.md).

## Connections

RLAIF is the label-source part of [Constitutional AI](constitutional-ai.md), which adds written principles and critique-and-revision. Compared with the human-feedback framework in [learning from human feedback](../../theory/paradigms/reinforcement-learning/learning-from-human-feedback/index.md), RLAIF keeps the same objective and changes only who gives the comparison. The idea of judging by a rule instead of by direct experience has a human analogue in how people apply written standards, but the analogy is loose.

## Applications

- Reducing the cost of preference data when building chat and summarisation models.
- Generating preference data for tasks where human experts are scarce, with spot-checks by humans.
- Comparing labeller models to choose one whose judgements agree with human raters on a held-out set.

## Open questions

- How well do AI labels track human preferences when the task requires expert knowledge?
- Does d-RLAIF's gain over standard RLAIF persist with stronger labellers and longer training?
- What checks are enough to detect systematic labeller bias before it is baked into a policy?

## References

### Seminal papers

- Lee, H. et al. (2024). *RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback*. Proceedings of ICML 2024 (PMLR 235). https://arxiv.org/abs/2309.00267 — Compares AI-labelled and human-labelled preferences for training policies on summarisation and dialogue.
- Bai, Y. et al. (2022). *Constitutional AI: Harmlessness from AI Feedback*. arXiv:2212.08073. https://arxiv.org/abs/2212.08073 — Introduces training from AI preference labels guided by written principles.
- Christiano, P. et al. (2017). *Deep Reinforcement Learning from Human Preferences*. arXiv:1706.03741. https://arxiv.org/abs/1706.03741 — Learns a reward model from human comparisons, the human-label baseline that RLAIF replaces.

### Surveys and textbooks

- Casper, S., Davies, X. & Shi, C. (2023). *Open Problems and Fundamental Limitations of Reinforcement Learning from Human Feedback*. arXiv:2307.15217. https://arxiv.org/abs/2307.15217 — Surveys open problems in preference-based training, many of which apply to AI-generated labels.
- Ouyang, L. et al. (2022). *Training language models to follow instructions with human feedback*. arXiv:2203.02155. https://arxiv.org/abs/2203.02155 — Applies reward-model RLHF to make a language model follow user instructions.
- Rafailov, R. et al. (2023). *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. arXiv:2305.18290. https://arxiv.org/abs/2305.18290 — Fits a policy directly to preference pairs, with no explicit reward model.
