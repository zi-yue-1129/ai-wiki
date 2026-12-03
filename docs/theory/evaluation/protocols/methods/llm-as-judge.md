---
last_reviewed: 2026-10-28
related:
  - engineering/evaluation
  - theory/evaluation/protocols/index.md
tags:
  - evaluation
  - protocols
  - llm-as-judge
---

# LLM as Judge

LLM-as-judge is an evaluation protocol in which a language model scores another model's outputs against a written rubric or compares two outputs directly. It makes open-ended answers measurable at a scale that human raters cannot reach, but the judge has its own biases, so its scores must be checked against people (Zheng et al., 2023).

## Procedure

The protocol has three parts: a rubric that defines what a good answer is, a judge prompt that asks for a score or a preference, and a parser that turns the reply into a number. Pairwise comparison asks the judge which of two answers is better, and single-answer grading assigns each answer a score on a fixed scale (Zheng et al., 2023).

## Key methods

Three judging methods have their own pages. Each answers the same question, how to get a reliable judgement from a model, in a different way.

- [MT-Bench](mt-bench.md): pairwise and single-answer judging with a fixed prompt, swapped answer order and ties. Its agreement figures with human experts are the main evidence for model judges.
- [Length-Controlled AlpacaEval](length-controlled-alpacaeval.md): corrects an automatic judge's preference for longer answers with a regression, and reports a higher correlation with Chatbot Arena.
- [Elo rating and arenas](elo-rating.md): turns many pairwise verdicts, from people or from models, into a ranking. This is the aggregation step that Chatbot Arena uses.

## Known biases

Zheng et al. (2023) report position bias, where the judge favours the first answer in a pair, verbosity bias, where longer answers score higher, and self-preference, where a judge favours answers in its own style. Swapping the order of the two answers and averaging both verdicts reduces position bias, and checking against a human-rated sample reveals the rest.

## Animated agreement under task-mix shifts

<div role="region" tabindex="0" aria-label="Scrollable teaching figure" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/judge-agreement-task-mix-still.svg" data-motion-src="../../../../assets/concept-animations/judge-agreement-task-mix-motion.svg" data-still-src="../../../../assets/concept-animations/judge-agreement-task-mix-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two fixed judge-human agreement rates of 90 and 40 percent produce overall agreement of 85, 65 and 45 percent as the task mixture changes.">
</div>

Suppose a fixed judge agrees with a fixed human reference on 90% of task A and 40% of task B. Let $w$ be the share of A in the evaluation sample. Overall item-weighted agreement is $0.9w+0.4(1-w)$. With A shares of 90%, 50% and 10%, it becomes 85%, 65% and 45%, even though neither conditional agreement rate changes. These are three constructed sample mixtures, not measured judge performance. Report task-level agreement, sample counts and aggregation weights along with the overall number; compare judges on the same task mix. Agreement with a human reference is not necessarily correctness, and uncertainty in the subgroup estimates also matters. This illustrates the value of scenario-level reporting discussed in the broader HELM evaluation framework (Liang et al., 2022).

On the website, use the keyboard-accessible Play/Pause button; narrow screens can scroll horizontally. Reduced-motion preference retains the still. [Full animated SVG](../../../../assets/concept-animations/judge-agreement-task-mix-motion.svg) · [GitHub-readable static fallback](../../../../assets/concept-animations/judge-agreement-task-mix-still.svg). *Original instructional figure, CC BY-SA 4.0.*

## Reporting

Report the judge model and version, the exact rubric and prompt, the order-swap policy, the agreement with human raters on a stated sample, and the number of judgements per item. A change to the rubric or the judge changes the score, so the baseline must be rescored.

## Limitations

- **Circularity.** A judge trained with the same preferences it is asked to apply can reward its own style.
- **Narrow rubrics.** A judge can be consistent and still measure the wrong thing.
- **Cost and drift.** Hosted judge models change over time, so results need the version and the date.

## Related

- [Protocols overview](../index.md) lists the other protocol methods.
- [Elo rating and arenas](elo-rating.md) aggregates preferences from many judgements.
- [Human evaluation](human-evaluation.md) provides the reference judgements that a judge must match.

## References

### Seminal papers

- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. arXiv. https://arxiv.org/abs/2306.05685 — Studies model-based judging, its agreement with humans and its position and verbosity biases.
- Wang, P. et al. (2023). *Large Language Models are not Fair Evaluators*. arXiv. https://arxiv.org/abs/2305.17926 — Shows that the order of candidate answers can change an LLM evaluator's verdict.
- Dubois, Y. et al. (2024). *Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators*. arXiv. https://arxiv.org/abs/2404.04475 — Proposes a length-controlled win rate for an automatic judge and reports its correlation with Chatbot Arena.

### Articles and documentation

- Chiang, W.-L. et al. (2024). *Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference*. arXiv. https://arxiv.org/abs/2403.04132 — Combines human pairwise preferences with model-based judging in a public platform.
- Liang, P. et al. (2022). *Holistic Evaluation of Language Models*. arXiv. https://arxiv.org/abs/2211.09110 — Evaluates models across scenarios and metrics to expose trade-offs.

### Additional sources

- Gehrmann, S. et al. (2022). *Repairing the Cracked Foundation: A Survey of Obstacles in Evaluation Practices for Generated Text*. arXiv. https://arxiv.org/abs/2202.06935 — Surveys evaluation practice for generated text and the validity problems it raises.
- Raji, I. D. & Bender, E. M. et al. (2021). *AI and the Everything in the Whole Wide World Benchmark*. arXiv. https://arxiv.org/abs/2111.15366 — Examines construct validity and the limits of broad claims from benchmarks.
