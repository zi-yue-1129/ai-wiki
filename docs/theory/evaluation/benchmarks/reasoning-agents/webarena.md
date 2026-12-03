---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - reasoning-agents
---

# WebArena

WebArena is a reproducible environment for language-guided agents that perform tasks on websites. It provides fully functional sites from four common domains: e-commerce, social forum discussion, collaborative software development and content management. The sites come with tools such as a map and external knowledge sources (Zhou et al., 2023).

## Task and data

An agent receives a natural-language instruction, such as a purchase, a post or a repository change, and must act through a browser on the sites. Because the environment is self-hosted, every run starts from the same state, which makes results comparable across systems (Zhou et al., 2023).

## Protocol and metric

Success is judged by a task-specific evaluator; state-based tasks check whether the website meets the goal rather than merely accepting the agent's claim of completion. The metric is **task success rate**. The result depends on the observation format, the action space and the step limit, so these must be reported with the score.

### Visual walkthrough: Final-state evaluation

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/webarena-state-checks-still.svg" data-motion-src="../../../../assets/concept-animations/webarena-state-checks-motion.svg" data-still-src="../../../../assets/concept-animations/webarena-state-checks-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Two agents say Done, but their carts contain one and two mugs respectively; only the second passes both state checks.">
</div>

For a constructed shopping task, both independent runs start from an empty cart and add a mug. B changes the quantity to two; A leaves it at one. Both reply `Done`, but a state-based evaluator checks the item and quantity after termination. Only B satisfies both predicates, scoring one rather than zero. The official evaluator can combine programmatic HTML/content checks and other task-specific evaluators by multiplying their scores.[^webarena-evaluator] Some tasks instead evaluate the final answer string or URL; state checks are not the sole WebArena evaluation type. This is a schematic task, not an official task instance or measured agent performance. The two predicates here illustrate conjunction, not partial credit. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/webarena-state-checks-still.svg) · [Full animated SVG](../../../../assets/concept-animations/webarena-state-checks-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

## What it shows

Realistic web tasks are hard for agents built on current models, and the gap between the best agent and a person is large. The benchmark was built because agents tested in simplified synthetic settings did not transfer to real websites (Zhou et al., 2023).

## Limitations

- **Simulated sites.** The sites are realistic copies, not the live web, so behaviour on the open internet can differ.
- **Four domains.** Coverage is limited to four types of site.
- **Observation design.** How the page is shown to the model, as text, screenshot or accessibility tree, changes results a great deal.
- **Step limits.** Long tasks are sensitive to the budget, so scores at different budgets are not comparable.

## Related

- [GAIA](gaia.md) tests assistants on open-web questions.
- [SWE-bench](../math-and-code/swe-bench.md) tests agents on software repositories with tests as the judge.
- [Reasoning and agents family overview](index.md) compares the benchmarks in this area.

## References

### Seminal papers

- Zhou, S. et al. (2023). *WebArena: A Realistic Web Environment for Building Autonomous Agents*. arXiv. https://arxiv.org/abs/2307.13854 — Introduces the self-hosted websites, the tasks and the success-based evaluation.
- Mialon, G. et al. (2023). *GAIA: a benchmark for General AI Assistants*. arXiv. https://arxiv.org/abs/2311.12983 — A benchmark for assistants that use web browsing among other tools.

### Articles and documentation

- WebArena authors. *Evaluation harness: evaluators.py*. https://github.com/web-arena-x/webarena/blob/main/evaluation_harness/evaluators.py — Implements task-specific answer, URL and programmatic content checks with multiplicative aggregation.

- Yang, J. et al. (2024). *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. arXiv. https://arxiv.org/abs/2405.15793 — Shows that the interface an agent is given changes how many tasks it completes.
- Jimenez, C. E. et al. (2023). *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* arXiv. https://arxiv.org/abs/2310.06770 — A parallel benchmark for agents that act in a software environment.

### Additional sources

- Wei, J. et al. (2022). *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*. arXiv. https://arxiv.org/abs/2201.11903 — Reasoning steps that agents often use between observations and actions.

[^webarena-evaluator]: WebArena authors. *Evaluation harness: evaluators.py*. https://github.com/web-arena-x/webarena/blob/main/evaluation_harness/evaluators.py — Implements task-specific answer, URL and programmatic content checks with multiplicative aggregation.
