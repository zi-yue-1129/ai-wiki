---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/neuro-symbolic
tags:
  - neuro-symbolic AI
  - real-valued logic
  - fuzzy logic
aliases:
  - Logic tensor networks
  - LTN
  - 邏輯張量網路
---

# Logic Tensor Networks

Logic tensor networks (LTNs) are a neuro-symbolic framework in which first-order formulas receive real truth degrees in [0, 1], so that a knowledge base can be trained together with neural networks. Part of [Neuro-symbolic AI](index.md).

## Overview

Logic states rules precisely, and neural networks learn patterns from data. LTN asks whether a learner can be trained to satisfy logical axioms as well as to fit labelled examples. Serafini and d'Avila Garcez (2016) introduced the approach, with a first-order language whose symbols are grounded in vectors and neural networks. Badreddine et al. (2022) give the full framework and its semantics.

## Key concepts

- **Grounding**: each constant is mapped to a vector, and each predicate to a neural network that returns a truth degree in [0, 1] for its arguments.
- **Fuzzy connectives**: conjunction, disjunction, negation and implication are computed with fuzzy operators. The choice of operators shapes what the model learns.
- **Quantifiers**: universal and existential quantifiers are approximated by aggregating truth degrees over a finite set of groundings, for example with a generalised mean.
- **Satisfaction**: the degree to which a formula holds under the current groundings. Training tries to maximise the satisfaction of the knowledge base.

## How it works

Training combines two terms. A data loss is the usual supervised loss on labelled groundings. A satisfaction loss penalises axioms that hold to a low degree. Minimising the sum adjusts both the predicate networks and the vector groundings.

Suppose the knowledge base contains two predicates, Smokes(x) and Friends(x, y), and the axiom "for all x and y, if x and y are friends and x smokes, then y smokes". Each object is a vector, the axiom is evaluated on every pair of objects, and the truth degrees are aggregated over all pairs. Gradients flow back into the predicate networks, so the model is pushed toward values that respect the axiom. This example is schematic; the exact operators and aggregation used are described in the papers.

### Universal quantification with p-mean error

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-pmean-error-still.svg" data-still-src="../../../../assets/concept-animations/ltn-pmean-error-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-pmean-error-motion.svg" alt="Three truth degrees and squared errors flow into a universal aggregate of approximately 0.524." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/ltn-pmean-error-still.svg). Original art, **CC BY-SA 4.0**.

For three ground formula truth degrees $u=(1,0.8,0.2)$, a universal aggregator can use p-mean error (Badreddine et al., 2022):

$
A_{\forall,p}(u)=1-\left(\frac{1}{3}\sum_{j=1}^3(1-u_j)^p\right)^{1/p}.
$

At $p=2$, squared errors are $0,0.04,0.64$; their mean is approximately $0.227$, its square root is approximately $0.476$, and aggregate truth is $0.524$. The arithmetic mean of the truths would be $0.667$. Increasing $p$ from 1 makes the aggregator more sensitive to low truth values; the limit is the minimum truth. The bars depict successive arithmetic operations, not optimization or measured model results.

### How the universal aggregator distributes gradients

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-universal-gradient-still.svg" data-still-src="../../../../assets/concept-animations/ltn-universal-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-universal-gradient-motion.svg" alt="Truth degrees 1, 0.8 and 0.2 produce error magnitudes 0, 0.2 and 0.8 and satisfaction derivatives 0, 0.140 and 0.560." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/ltn-universal-gradient-still.svg). Original art, **CC BY-SA 4.0**.

For the preceding illustrative example with $p=2$, write $E=\sqrt{\frac{1}{3}\sum_j(1-u_j)^2}$ and $A=1-E$. For $E>0$, the chain rule gives

$
\frac{\partial A}{\partial u_j}=\frac{1-u_j}{3E}.
$

At $u=(1,0.8,0.2)$, $E\approx0.476$. The three derivatives are approximately $0$, $0.140$, and $0.560$. The last grounding receives four times the local satisfaction gradient of the second. The diagram first grows the truth and error bars, then the derivative bars (on a common gradient scale). These are derivatives with respect to truth degrees, not network parameters: the actual parameter gradient includes the predicate Jacobian and any other loss terms. Minimizing $1-A$ reverses the derivative signs. At zero error this unstabilized RMS expression is not differentiable in the unconstrained space; implementations may stabilize it. This is a schematic derivative calculation, not measured model performance.

### Quantifier order changes the result

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/ltn-quantifier-order-still.svg" data-still-src="../../../../assets/concept-animations/ltn-quantifier-order-still.svg" data-motion-src="../../../../assets/concept-animations/ltn-quantifier-order-motion.svg" alt="A two-by-two identity truth matrix yields 0.707 by row-wise existential then universal aggregation, but 0.293 by column-wise universal then existential aggregation." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/ltn-quantifier-order-still.svg). Original art, **CC BY-SA 4.0**.

Let $R(x,y)$ have truth matrix $\begin{pmatrix}1&0\\0&1\end{pmatrix}$, with rows indexed by $x$ and columns by $y$. Use existential p-mean $A_{\exists,2}(u)=\sqrt{\operatorname{mean}(u^2)}$ and the preceding universal p-mean error, both without numerical stabilization (Badreddine et al., 2022).

For $\forall x\exists y\,R(x,y)$, first aggregate each row to $\sqrt{1/2}\approx0.707$, then apply universal aggregation to the two equal values, leaving $0.707$. For $\exists y\forall x\,R(x,y)$, first aggregate each column to $1-\sqrt{1/2}\approx0.293$, then apply existential aggregation to the equal values, leaving $0.293$. The animation grows the inner aggregates before the outer aggregate.

The two orders have different meanings: every row can have its own witness, whereas the reversed order asks for one common witness. The finite-$p$ results are approximate truth degrees, not probabilities or measured model outputs. In the min/max limit the respective values become 1 and 0.

## Key methods

- [Markov logic networks](markov-logic-networks.md): weighted formulas that define a probability distribution over possible worlds. MLNs keep a probabilistic semantics, while LTNs use real truth degrees.
- [Differentiable inductive logic programming](differentiable-ilp.md): learns rules from examples, rather than satisfying axioms given in advance.

## Connections

- [Knowledge graphs](../knowledge-graphs/index.md) supply the relations and axioms that LTNs can be trained on.
- [Neuro-symbolic AI](index.md) places LTNs among the approaches that use logic as a training constraint.
- Lake et al. (2017) argue that learning systems need structured knowledge of this kind, which motivates the axiom-based approach.

## Applications

- **Learning with background knowledge**: training classifiers when labels are scarce but axioms about the classes are known.
- **Relational data**: combining learned predicates with axioms about relations, as in knowledge completion.
- **Checking models**: finding which axioms a trained model violates, which gives an interpretable test of its behaviour.

## Open questions

- The choice of fuzzy semantics and quantifier aggregation changes the results, and the theory of which choices are sound is incomplete.
- Grounding all pairs of objects grows quadratically with the number of objects, so scaling to large domains is hard.
- Whether satisfaction degrees faithfully reflect logical entailment, rather than being a useful approximation, is still debated.

## References

### Seminal papers

- Serafini, L. & d'Avila Garcez, A. (2016). Logic tensor networks: deep learning and logical reasoning from data and knowledge. arXiv:1606.04422. https://arxiv.org/abs/1606.04422 — Introduces Real Logic and trains neural groundings to satisfy first-order axioms together with data.
- Badreddine, S., d'Avila Garcez, A., Serafini, L. & Spranger, M. (2022). Logic tensor networks. *Artificial Intelligence* 303, 103649. https://doi.org/10.1016/j.artint.2021.103649 — The full framework, its semantics and its training method.
- Lake, B. M., Ullman, T. D., Tenenbaum, J. B. & Gershman, S. J. (2017). *Building machines that learn and think like people*. *Behavioral and Brain Sciences* 40, e253. https://doi.org/10.1017/S0140525X16001837 — Argues that human-like learning needs structured knowledge such as causal and compositional models.

### Surveys and textbooks

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — Survey of the neuro-symbolic field, including real-valued logics.
- Besold, T. R., d'Avila Garcez, A. S. & Bader, S. (2017). *Neural-Symbolic Learning and Reasoning: A Survey and Interpretation*. arXiv:1711.03902. https://arxiv.org/abs/1711.03902 — Surveys how neural and symbolic methods are combined for learning and reasoning.
