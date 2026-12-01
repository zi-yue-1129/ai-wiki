---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/neuro-symbolic
tags:
  - neuro-symbolic AI
  - inductive logic programming
  - rule learning
aliases:
  - Differentiable inductive logic programming
  - ∂ILP
  - Differentiable ILP
  - 可微分歸納邏輯程式設計
  - 可微分 ILP
---

# Differentiable Inductive Logic Programming

Differentiable inductive logic programming (∂ILP) learns logic rules from examples by replacing the discrete search over rules with a differentiable forward-chaining procedure, so that the rules can be fitted with gradient descent. Part of [Neuro-symbolic AI](index.md).

## Overview

Inductive logic programming (ILP) learns a set of logical rules that explain positive examples and reject negative ones, given background facts. Classical ILP searches over discrete rules. That search is combinatorial, and it is sensitive to noise, because one wrong example can rule out a correct rule. Evans and Grefenstette (2018) relax the search. The original formulation assigns weights to pairs of complete candidate clauses and computes their consequences in a differentiable way. Learned clause pairs can then be read off from the weights.

## Key concepts

- **Inductive logic programming**: learning rules that explain examples from background knowledge.
- **Forward chaining**: deriving new facts by applying rules to known facts, repeatedly.
- **Soft clause-pair choice**: a joint softmax over a matrix of logits assigns weights to pairs of generated clauses for an intensional predicate.
- **Template**: constraints on the permitted clause shapes, from which complete candidates are generated.

## How it works

The procedure can be summarised in five steps. The paper gives the exact formulation.

1. **Templates.** Generate candidate clauses from the two rule templates for each intensional predicate.
2. **Soft selection.** Normalize logits jointly across the Cartesian product of the two candidate sets.
3. **Differentiable forward chaining.** Compute clause consequences from the current valuation, take the elementwise maximum within each clause pair, and mix pair outputs using their joint weights. Combine consequences with the previous valuation using probabilistic sum for a fixed number of steps.
4. **Training.** Compare derived truth values with labelled examples using cross-entropy and adjust the logits by backpropagation.
5. **Extraction.** Inspect the highest-weighted complete clause pairs; discrete extraction need not preserve soft predictions. The original method does not require temperature annealing.

### Joint clause-pair mixture

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg" data-still-src="../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-clause-pair-mixture-motion.svg" alt="Four clause pairs combine two clause outputs by maximum, multiply by joint softmax weights and sum to 0.72." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/ilp-clause-pair-mixture-still.svg). Original art, **CC BY-SA 4.0**.

For a single ground head, suppose the two candidate sets produce clause outputs $(0.2,0.8)$ and $(0.4,0.6)$. Following Evans and Grefenstette (2018, Sections 4.3–4.4), each pair yields the elementwise maximum of its two clause consequences. The joint softmax weights are $(0.1,0.2,0.3,0.4)$ in row-major order (obtainable from logits $\log(1),\log(2),\log(3),\log(4)$).

$$
b_t=0.1(0.4)+0.2(0.6)+0.3(0.8)+0.4(0.8)=0.72.
$$

The growing bars are the four weighted contributions, then their sum. This is not independent predicate-slot selection: normalization spans complete clause pairs. The numbers are schematic, not measured results.

### Amalgamating successive valuations

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg" data-still-src="../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-valuation-amalgamation-motion.svg" alt="With constant consequence 0.5, probabilistic sum grows from 0 to 0.5, 0.75 and 0.875 while max stays at 0.5 after the first step." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/ilp-valuation-amalgamation-still.svg). Original art, **CC BY-SA 4.0**.

For a single atom with previous truth $a_t$ and inferred consequence $b_t$, the original inference update is (Section 4.4)

$$
a_{t+1}=a_t+b_t-a_tb_t.
$$

With $a_0=0$ and fixed $b_t=0.5$, the sequence is $0,0.5,0.75,0.875$; replacing the update by max gives $0,0.5,0.5,0.5$. The probabilistic sum allows repeated soft consequences to accumulate, while max is idempotent. Its local derivatives are $1-b_t$ and $1-a_t$, which are nonzero in the interior; the actual parameter gradient also depends on how $b_t$ is computed. Repeated consequences need not be independent evidence, and the valuation is not a calibrated posterior. This fixed-consequence example isolates the update, not a measured training or inference trajectory.

### Grounded clause evaluation

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-grounding-max-product-still.svg" data-still-src="../../../../assets/concept-animations/ilp-grounding-max-product-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-grounding-max-product-motion.svg" alt="Three grounded products are 0.40, 0.54 and 0.18; the maximum is 0.54." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use Play/Pause with mouse or keyboard; focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the static diagram. [Static preview](../../../../assets/concept-animations/ilp-grounding-max-product-still.svg). Original art, **CC BY-SA 4.0**.

Consider the rule $r(X,Y)\leftarrow p(X,Z),q(Z,Y)$ and the ground head $r(a,b)$. Section 4.5 of Evans and Grefenstette (2018) uses a precomputed index tensor to gather the two body-atom truth values for each admissible grounding, multiplies them, and takes the maximum over groundings. Suppose the products for $Z=u,v,w$ are $0.8(0.5)=0.40$, $0.6(0.9)=0.54$, and $0.9(0.2)=0.18$; assume all other admissible groundings have zero product. The resulting clause consequence is $0.54$, not the sum of these products. The animation grows each product bar before displaying the maximum. Index construction is discrete; the product and max act on continuous valuations (max is nondifferentiable at ties in the usual sense). Values are illustrative, not measurements.

### Gradient through joint clause-pair weights

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg" data-still-src="../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/ilp-pair-logit-gradient-motion.svg" alt="Four pair-logit derivatives are negative 0.032, negative 0.024, positive 0.024 and positive 0.032." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use Play/Pause with mouse or keyboard; focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the static diagram. [Static preview](../../../../assets/concept-animations/ilp-pair-logit-gradient-still.svg). Original art, **CC BY-SA 4.0**.

Holding the four pair consequences $G_i$ fixed, let $w_i=\operatorname{softmax}(W)_i$ and $b=\sum_i w_iG_i$. Differentiating this mixture from Sections 4.3–4.4 gives

$
\frac{\partial b}{\partial W_i}=w_i(G_i-b).
$

With the earlier mixture $b=0.72$, the four derivatives are $(-0.032,-0.024,0.024,0.032)$. The signed bars extend from zero in opposite directions. They sum to zero because adding a common constant to all logits leaves softmax unchanged. These are local derivatives of the consequence, not loss gradients: the latter require the downstream loss derivative and, for repeated inference, all additional paths through valuations. Numbers are schematic, not measured training results.

## Key methods

- [Markov logic networks](markov-logic-networks.md): attach weights to given formulas and define a probability distribution over worlds. The formulas are supplied, not learned from examples.
- [Logic tensor networks](logic-tensor-networks.md): train groundings to satisfy axioms given in advance. ∂ILP instead learns the rules themselves.

## Connections

- [Knowledge graphs](../knowledge-graphs/index.md): rules learned over relations can be used to complete a graph.
- [Neuro-symbolic AI](index.md) gives the wider context of combining rules with learning.
- Garcez and Lamb (2023) discuss rule extraction from neural models, a related question of making learned behaviour explicit.

## Applications

- **Relational learning**: learning rules over relations from noisy examples, a setting the paper evaluates.
- **Interpretable models**: learned rules that a person can inspect and correct.
- **Neural perception with rules**: combining a learned perception model with explicit rules, as in the neuro-symbolic surveys.

## Open questions

- Templates are chosen by hand. Learning which templates to use is an open problem.
- The number of candidate rules grows quickly with the number of predicates and constants, which limits scale.
- Soft semantics during training can produce rules that do not hold exactly, and the step that makes them discrete can change their behaviour.

## References

### Seminal papers

- Evans, R. & Grefenstette, E. (2018). Learning explanatory rules from noisy data. *Journal of Artificial Intelligence Research* 61, 1–64. https://doi.org/10.1613/jair.5714 — Introduces ∂ILP, a differentiable method for learning rules from noisy examples.
- Manhaeve, R., Dumančić, S., Kimmig, A., Demeester, T. & De Raedt, L. (2018). DeepProbLog: neural probabilistic logic programming. arXiv:1805.10872. https://arxiv.org/abs/1805.10872 — Combines neural predicates with a probabilistic logic programming language, another way to join rules and learning.
- Dong, H., Mao, J., Lin, T., Wang, C., Li, L. & Zhou, D. (2019). Neural logic machines. arXiv:1904.11694. https://arxiv.org/abs/1904.11694 — Learns relational rules with neural modules that apply logical operations.

### Surveys and textbooks

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — Survey of rule learning and rule extraction in neuro-symbolic systems.
- Besold, T. R., d'Avila Garcez, A. S. & Bader, S. (2017). *Neural-Symbolic Learning and Reasoning: A Survey and Interpretation*. arXiv:1711.03902. https://arxiv.org/abs/1711.03902 — Surveys neural-symbolic learning, including rule induction.
