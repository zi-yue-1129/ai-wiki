---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/neuro-symbolic
  - theory/paradigms/probabilistic/graphical-models
tags:
  - neuro-symbolic AI
  - probabilistic logic
  - graphical models
aliases:
  - 馬可夫邏輯網路
  - MLN
  - Markov logic
---

# Markov Logic Networks

A Markov logic network (MLN) is a set of first-order logical formulas, each with a real-valued weight. Together with a finite set of objects, it defines a Markov network over all possible worlds. A world is more probable the more satisfied formulas it has, weighted by their weights. Part of [Neuro-symbolic AI](index.md).

## Overview

Classical logic treats a formula as true or false, so one counter-example makes a rule false. Real data contain exceptions and uncertainty. An MLN keeps logical rules but allows them to be violated with a cost that depends on the weight. A rule with a large weight behaves almost like a hard constraint, and a rule with a small weight is a soft preference. Richardson and Domingos (2006) introduced this combination of first-order logic and Markov networks.

## Key concepts

- **Formula and weight**: a first-order formula \(F_i\) with weight \(w_i\). A positive weight favours worlds in which the formula holds.
- **Grounding**: substituting every combination of objects into a formula to get a propositional formula. The MLN defines a Markov network over the grounded atoms.
- **Possible world**: an assignment of truth values to all grounded atoms.
- **Hard and soft constraints**: a formula with infinite weight must hold in every world with non-zero probability. Finite weights make it a soft constraint.
- **Ground Markov network**: the Markov network obtained by grounding all formulas over the objects. Its nodes are ground atoms, and each grounded formula contributes a factor over its atoms.

## How it works

For a world \(x\), let \(n_i(x)\) be the number of true groundings of formula \(i\). The MLN defines

\[
P(X=x)=\frac{1}{Z}\exp\!\Big(\sum_i w_i\, n_i(x)\Big),
\]

where \(Z\) is the normalising partition function. Learning the weights from data maximises the likelihood, and the gradient for \(w_i\) is the difference between the observed count \(n_i\) and its expectation under the model. Inference, such as computing the probability of a query atom, requires approximate methods, typically Markov chain Monte Carlo or belief propagation on the grounded network. The grounded network can be very large, which is a central practical issue.

### Conditioning on observed evidence

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-evidence-conditioning-still.svg" data-still-src="../../../../assets/concept-animations/mln-evidence-conditioning-still.svg" data-motion-src="../../../../assets/concept-animations/mln-evidence-conditioning-motion.svg" alt="Four worlds have masses 3, 3, 1, 3; conditioning on A equals one excludes the first two and normalizes the remaining masses to 0.25 and 0.75." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/mln-evidence-conditioning-still.svg). Original art, **CC BY-SA 4.0**.

Consider two Boolean ground atoms $A,B$ and one ground implication $A\Rightarrow B$ with weight $w=\ln 3$. Worlds $(0,0),(0,1),(1,0),(1,1)$ have true-grounding counts $1,1,0,1$ and unnormalized masses $3,3,1,3$. The unconditional partition function is $Z=10$.

Observing $A=1$ excludes the first two worlds and changes the normalizer to $Z_{A=1}=1+3=4$. Thus

$
P(B=1\mid A=1)=\frac{3}{1+3}=0.75.
$

The violating world $(1,0)$ still has conditional probability $0.25$: finite-weight rules are soft constraints. Fading rows represent conditioning, not deleting rules; the right-hand bars show normalized probabilities. This exact enumeration is schematic, not model measurements. Larger networks usually require approximate inference.

### Conditional weight learning: observed minus expected count

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-conditional-gradient-still.svg" data-still-src="../../../../assets/concept-animations/mln-conditional-gradient-still.svg" data-motion-src="../../../../assets/concept-animations/mln-conditional-gradient-motion.svg" alt="Given A equals one, the expected true-grounding count is 0.75; observing B true yields a positive gradient of 0.25 and observing B false yields a negative gradient of 0.75." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/mln-conditional-gradient-still.svg). Original art, **CC BY-SA 4.0**.

Continue the single-rule example $A\Rightarrow B$ and condition on $A=1$. With label $b\in\{0,1\}$, the true-grounding count is $b$. The conditional log-likelihood is $\ell(w)=bw-\log(1+e^w)$, so

$
\frac{\partial\ell}{\partial w}=b-\frac{e^w}{1+e^w}.
$

At $w=\ln 3$ the conditional expected count is $0.75$. For the positive label $b=1$, the gradient is $+0.25$; for the negative label $b=0$, it is $-0.75$. The signed bars grow in opposite directions from zero, so gradient ascent increases the rule weight for the first observation and decreases it for the second. These are separate hypothetical observations at the same weight, not consecutive training steps. For negative log-likelihood minimization the gradient signs reverse. In a general MLN the expected count sums over the conditional world distribution; exact enumeration is not generally tractable. All values are schematic, not measured results.

### A Gibbs update from local factors

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/mln-gibbs-conditional-still.svg" data-still-src="../../../../assets/concept-animations/mln-gibbs-conditional-still.svg" data-motion-src="../../../../assets/concept-animations/mln-gibbs-conditional-motion.svg" alt="Two implication factors with evidence A equals one and C equals zero produce masses three and two for B, normalized to 0.6 and 0.4; a draw of 0.4 selects B equals one." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

On MkDocs use **Play/Pause** (mouse or keyboard); focus and scroll the diagram horizontally on narrow screens. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/mln-gibbs-conditional-still.svg). Original art, **CC BY-SA 4.0**.

Consider two ground rules $A\Rightarrow B$ and $B\Rightarrow C$ with weights $\ln3$ and $\ln2$. Hold $A=1,C=0$ fixed. For $B=1$ only the first rule holds, giving mass 3; for $B=0$ only the second holds, giving mass 2. Thus the single-site full conditional is $P(B=1\mid A=1,C=0)=3/5=0.6$.

A Gibbs update draws $u$ uniformly in $[0,1)$ and sets $B=1$ if $u<0.6$, otherwise $B=0$. The diagram normalizes the two masses and shows an illustrative draw $u=0.4$, so the new state is $B=1$. Factors not containing the updated atom cancel from the conditional ratio. This is one conditional update, not a complete MCMC inference run; in a larger network the other non-evidence atoms must also be updated and mixing assessed. All numbers are schematic.

## Variants

- **Discriminative and generative weight learning** fit the weights to predict some atoms given others, or to model the full joint distribution.
- **Symmetry-exploiting inference** works on groups of objects that behave alike, which avoids grounding every formula and reduces the cost for large domains.
- **Learning the formulas themselves** searches over rules as well as weights, and it is much more expensive than weight learning alone.

## Results and limits

- MLNs combine logical knowledge with uncertainty in one model, so an expert's rules can be kept and tuned from data.
- The grounded network grows with the number of objects and the arity of formulas, so inference and learning become expensive for large domains.
- Approximate inference can be inaccurate, and the probability values depend on the chosen weights in ways that are not always easy to interpret.
- Learning formulas from data, rather than writing them by hand, is hard, and it is the bottleneck in many applications.

## Applications

- **Entity resolution**: deciding whether records refer to the same entity, using rules about attributes and relations (Richardson & Domingos, 2006).
- **Relational classification**: predicting labels of objects that depend on the labels of related objects.
- **Information extraction**: combining rules about text with learned weights for noisy signals.

## Open questions

- Scaling inference to very large domains is the main research question, and lifted methods help only when the model has symmetry.
- Combining MLNs with deep neural features, so that the weights come from a network, links them to the neuro-symbolic programme described in Garcez and Lamb (2023).
- Learning structure and weights from noisy data, with guarantees on the quality of the learned rules, is still an open problem.

## References

### Seminal papers

- Richardson, M. & Domingos, P. (2006). Markov logic networks. *Machine Learning* 62(1–2), 107–136. https://doi.org/10.1007/s10994-006-5833-1 — Defines MLNs, their semantics as Markov networks and their use in relational learning.
- Evans, R. & Grefenstette, E. (2018). Learning explanatory rules from noisy data. *Journal of Artificial Intelligence Research* 61, 1–64. https://doi.org/10.1613/jair.5714 — Learns logical rules from noisy data, a related approach to weighted formulas.
- Serafini, L. & Garcez, A. d'A. (2016). Logic tensor networks: deep learning and logical reasoning from data and knowledge. arXiv:1606.04422. https://arxiv.org/abs/1606.04422 — Shows how a real-valued logic can be combined with neural networks, a related way of mixing formulas and learning.

### Surveys and textbooks

- Garcez, A. d'A. & Lamb, L. C. (2023). Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review* 56(11), 12387–12406. https://doi.org/10.1007/s10462-023-10448-w — Places Markov logic networks within neuro-symbolic research.
- Domingos, P. & Lowd, D. (2009). *Markov Logic: An Interface Layer for Artificial Intelligence*. Synthesis Lectures on Artificial Intelligence and Machine Learning. https://doi.org/10.2200/S00206ED1V01Y200907AIM007 — Short monograph on Markov logic, covering its semantics, inference and weight learning.
