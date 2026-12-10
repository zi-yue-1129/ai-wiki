---
status: draft
last_reviewed: 2026-10-28
related:
  - society/governance
  - society/ethics
tags:
  - AI literacy
  - education
  - public understanding
aliases:
  - AI 素養
  - 人工智慧素養
  - AI literacy
---

# AI literacy and public understanding

AI literacy is the set of competencies that lets people understand what AI systems can and cannot do, judge their output, and use them responsibly. Public understanding of AI shapes how people trust these systems, and it shapes how much say they have in how AI is governed.

## Overview

Most people meet AI through products rather than through its technical workings. A search ranking, a voice assistant and a chatbot can all rely on machine learning, yet users rarely know which part is learned from data, which part is a rule, and how confident the system should be. Literacy means being able to ask those questions. It does not require programming, though it does require a working model of where AI errs.

## Key concepts

- **AI literacy**: competencies for understanding, evaluating and using AI, including knowing its limits.
- **Mental model**: a person's internal picture of how a system works. A model can be accurate, partial or misleading.
- **Calibration gap**: the difference between the calibration errors of human and model confidence relative to observed correctness (in the sense used by Steyvers and colleagues).
- **Algorithmic awareness**: knowing that a service uses automated decisions, and what those decisions affect.

## How it works

AI literacy is built through education, product design and public communication, and these three routes reinforce each other. Education gives learners concepts and the habit of questioning outputs. Design can make a system's uncertainty and sources visible. Public communication shapes the expectations people bring to a product before they use it.

Research on how people build mental models of language models points to a central problem. Steyvers and colleagues compare how confident people are in LLM answers with how reliable those answers are. They describe a **calibration gap** and a **discrimination gap**, which compares the ability of human and model confidence to distinguish correct from incorrect answers [(Steyvers et al., 2025)](https://doi.org/10.1038/s42256-024-00976-7). A literate user is one whose trust tracks reliability, not fluency.

### Mean confidence versus discrimination

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/human-confidence-discrimination-still.svg" width="640" data-motion-src="../../assets/concept-animations/human-confidence-discrimination-motion.svg" data-still-src="../../assets/concept-animations/human-confidence-discrimination-still.svg" alt="Four correct and four incorrect answers initially receive the same 50% confidence. The correct group moves to 100%, the incorrect group to 0%, while the mean stays at 50%. AUC changes from 0.5 to 1.">
</div>

*Original instructional animation, CC BY-SA 4.0.* In this deliberately idealised example, four of eight LLM answers are correct. Each marker represents the common human confidence assigned to all four answers in its group. Initially every answer receives 50% confidence, so the mean confidence equals the accuracy (50%) but the ratings cannot rank correct answers above wrong ones (ROC AUC 0.5, with ties counting as half). At the final endpoint, the correct answers receive 100% and the wrong answers 0%; mean confidence is still 50%, but AUC is 1. The movement illustrates hypothetical ratings, not a learning trajectory or an empirical effect. Matching aggregate accuracy is not sufficient to establish calibration across confidence levels. Steyvers et al. (2025) compare human and model confidence using both calibration error and discrimination (AUC); these synthetic numbers are not from their experiments.

On the MkDocs site, use **Play/Pause** to inspect the sequence; a [static SVG preview](../../assets/concept-animations/human-confidence-discrimination-still.svg) remains available on GitHub and for reduced motion.

## Frameworks and curricula

Long and Magerko propose a set of AI literacy competencies together with design considerations for learning systems, grounding the concept in what a person needs to know to interact with AI [(Long and Magerko, 2020)](https://doi.org/10.1145/3313831.3376727). Ng and colleagues carry out an exploratory review of how the concept of AI literacy has been conceptualised [(Ng et al., 2021)](https://doi.org/10.1016/j.caeai.2021.100041). A scoping review by Laupichler and colleagues maps the literature on teaching AI literacy in higher and adult education [(Laupichler et al., 2022)](https://doi.org/10.1016/j.caeai.2022.100101).

Regulation has started to include literacy as a duty. Article 4 of the EU AI Act requires providers and deployers of AI systems to take measures to ensure a sufficient level of AI literacy among their staff and other people who operate systems on their behalf [(Regulation (EU) 2024/1689)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).

## Connections

Mental models of AI link to the cognitive science side of the wiki, where people's expectations of systems are studied as a special case of how people form beliefs about agents. The governance implications are on [Law, policy and governance](../governance/index.md). The companionship and dependence questions, which depend on how people understand what a chatbot is, are discussed in [AI companionship](ai-companionship.md).

## Applications

Literacy programmes are taught in schools, universities and adult education. Public agencies and companies publish explainers and product notices. Newsrooms and fact-checkers use similar skills when they assess AI-generated content, which is covered in [Misinformation and deepfakes](../misinformation/index.md).

## Open questions

- Which competencies matter most for ordinary users, and how can they be measured without testing knowledge of trivia?
- Does explaining how AI works reduce overtrust, or does it sometimes increase it?
- How should literacy be taught to adults who never studied the underlying mathematics?
- How much of the responsibility for literacy belongs to providers, schools and users?

## References

### Seminal papers

- Long and Magerko, *What is AI Literacy? Competencies and Design Considerations*, CHI Conference on Human Factors in Computing Systems (2020). https://doi.org/10.1145/3313831.3376727 — Defines AI literacy through competencies and gives design considerations for teaching it.
- Ng, Leung, Chu and Qiao, *Conceptualizing AI literacy: An exploratory review*, Computers and Education: Artificial Intelligence (2021). https://doi.org/10.1016/j.caeai.2021.100041 — Reviews how the term has been defined and organised in the literature.
- Steyvers, Tejeda, Kumar, Belem, Karny and Hu, *What large language models know and what people think they know*, Nature Machine Intelligence (2025). https://doi.org/10.1038/s42256-024-00976-7 — Measures the calibration and discrimination gaps between people and LLMs.

### Surveys and textbooks

- Laupichler, Aster, Schirch and Raupach, *Artificial intelligence literacy in higher and adult education: A scoping literature review*, Computers and Education: Artificial Intelligence (2022). https://doi.org/10.1016/j.caeai.2022.100101 — Maps the teaching of AI literacy in higher and adult education.

### Articles and documentation

- European Union, *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*, Official Journal of the European Union (2024). https://eur-lex.europa.eu/eli/reg/2024/1689/oj — Sets an AI literacy duty for providers and deployers.
