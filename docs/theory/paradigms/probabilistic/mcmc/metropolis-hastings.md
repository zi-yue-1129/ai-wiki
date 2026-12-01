---
status: complete
last_reviewed: 2026-11-07
related:
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - sampling
aliases:
  - Metropolis–Hastings
  - Metropolis-Hastings algorithm
  - 梅特羅波利斯–黑斯廷斯演算法
---

# Metropolis–Hastings

Metropolis–Hastings constructs a [Markov chain](index.md) for a target distribution by proposing a candidate and applying an acceptance rule. The rule uses the target up to a normalising constant and accounts for the probability of proposing the reverse move.[^hastings]

## Proposal and acceptance

Let $\pi(x)=\tilde{\pi}(x)/Z$ be a proper target mass or density, where $0 < Z < \infty$ may be unknown. Initialise the chain at a state with positive, finite target value. From the current state $x$, draw $y$ from $q(\cdot\mid x)$ and use the acceptance probability

$$
\alpha(x,y)=\min\!\left(1,\frac{\tilde{\pi}(y)\,q(x\mid y)}
{\tilde{\pi}(x)\,q(y\mid x)}\right).
$$

The normalising constant cancels. Here $q(y\mid x)$ is the forward proposal probability or density and $q(x\mid y)$ is its reverse. If the proposal has zero target value or zero reverse proposal value, reject the move. A symmetric proposal has equal forward and reverse values, leaving only the target ratio. Metropolis et al. introduced the symmetric rule for statistical physics. Hastings extended it to asymmetric proposals.[^metropolis][^hastings]

### One step in log space

For positive terms in the ratio, compute

$$
\ell=\log\tilde{\pi}(y)-\log\tilde{\pi}(x)
+\log q(x\mid y)-\log q(y\mid x).
$$

Draw $u$ uniformly on $(0,1)$ and accept if $\log u < \min(0,\ell)$. This implements the same rule without exponentiating the log ratio. Record $y$ when accepted and $x$ otherwise. Rejection contributes a transition back to the current state. Keep that repeated state when computing ordinary chain averages.[^intro]

## Why the target is stationary

For distinct $x$ and $y$, the probability flow from $x$ to $y$ at stationarity is proportional to

$$
\tilde{\pi}(x)q(y\mid x)\alpha(x,y)
=\min\!\left(\tilde{\pi}(x)q(y\mid x),\tilde{\pi}(y)q(x\mid y)\right).
$$

The expression is symmetric in the two states, so flow balances in both directions. This property is called **detailed balance**. Integrating or summing it over the starting state shows that one step preserves $\pi$. The probability of staying completes the transition kernel.[^intro][^tierney]

Stationarity describes a chain started in equilibrium. Convergence from an arbitrary start is a separate question. On a finite target support, irreducibility of the accepted transitions and aperiodicity suffice for convergence to the target. For example, a proposal may offer a move between regions that always fails because its reverse has zero probability. Conversely, a chain that deterministically alternates between two equally weighted states is stationary under their uniform distribution but periodic from a fixed start. General state spaces require the corresponding Markov chain conditions.[^tierney]

### Worked example with an asymmetric proposal

Let $\pi(A)=1/4$ and $\pi(B)=3/4$. Choose $q(B\mid A)=3/4$ and $q(A\mid B)=1/8$, with the remaining proposal probability in each row assigned to the current state.

| Move | Forward proposal | Reverse proposal | Acceptance | Probability of the move |
|---|---|---|---|---|
| $A\to B$ | $3/4$ | $1/8$ | $1/2$ | $3/8$ |
| $B\to A$ | $1/8$ | $3/4$ | $1$ | $1/8$ |

For $A\to B$, the acceptance ratio is $(3/4)(1/8)/[(1/4)(3/4)]=1/2$. The stationary flows in the two directions are $(1/4)(3/8)=(3/4)(1/8)=3/32$. The chain stays in $A$ with probability $5/8$ and in $B$ with probability $7/8$. Counting only changes of state would produce alternating visits and lose the unequal time spent in the two states.

## Animated walkthrough

![Four stages of Metropolis–Hastings: current state, proposal, acceptance and rejection](../../../../assets/concept-animations/mh-accept-reject-motion.svg)

[Static final-state preview for GitHub and reduced-motion readers](../../../../assets/concept-animations/mh-accept-reject-still.svg). On the MkDocs site, use **Play animation / Pause animation**. With a keyboard, press Tab to focus the control, then Enter to activate it.

The animation uses $\pi(\theta)\propto\exp(-\theta^2/2)$ and a symmetric proposal. From $-1.0$ to $0.4$, the acceptance probability is $1$. The next proposal moves from $0.4$ to $2.5$ with acceptance probability $\exp[-(2.5^2-0.4^2)/2]\approx0.048$. The illustrative uniform draw $u=0.60$ rejects the move, so the next recorded state is $0.4$. These values are a constructed teaching example.[^hastings]

*Original instructional animation and fallback licensed CC BY-SA 4.0.*

### Animated walkthrough: balancing asymmetric proposal flow

<div class="reviewed-motion-scroll" role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="MCMC teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mh-stationary-flow-still.svg" data-motion-src="../../../../assets/concept-animations/mh-stationary-flow-motion.svg" data-still-src="../../../../assets/concept-animations/mh-stationary-flow-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Unequal stationary proposal flows split into equal accepted flows and rejected mass returning to A.">
</div>
</div>

[Static fallback preview](../../../../assets/concept-animations/mh-stationary-flow-still.svg).

The bars start with the **stationary proposal flow**, not the proposal probability alone. The teal segments represent accepted cross-state transitions; the rose segment is rejected mass returned to the starting state. The animated splitting is a visual interpolation of the fixed acceptance calculation, not a sequence of Markov transitions.

The example above gives proposal flows $6/32$ and $3/32$. Applying the acceptance probabilities $1/2$ and $1$ leaves $3/32$ in each direction. Rejected forward mass $3/32$ stays in A, in addition to the original self-proposal mass. This explains why detailed balance holds even when proposal probabilities and acceptance rates differ.[^hastings]

Use Play/Pause (Tab, then Enter). On narrow screens, focus the diagram region and use the Left/Right arrow keys to scroll, or swipe horizontally. All quantities are constructed probabilities, not measured frequencies.

*Original instructional animation and fallback, CC BY-SA 4.0.*

### Animated walkthrough: Convergence from two initial laws

<div class="reviewed-motion-scroll" role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mh-law-convergence-still.svg" data-motion-src="../../../../assets/concept-animations/mh-law-convergence-motion.svg" data-still-src="../../../../assets/concept-animations/mh-law-convergence-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Two curves start from A and B and approach stationary probability 0.25, halving their deviations at each discrete step.">
</div>
</div>

[Static fallback preview](../../../../assets/concept-animations/mh-law-convergence-still.svg).

Let $a_n=\Pr(X_n=A)$, using the asymmetric example above. One step propagates the law via the accepted transition probabilities:
 
$$
a_{n+1}=\tfrac58 a_n+\tfrac18(1-a_n).
$$

Subtracting the stationary value gives

$$
a_n-\tfrac14=2^{-n}(a_0-\tfrac14).
$$

The circle follows the law started at A, and the square follows the law started at B. After four transitions the probabilities of A are $19/64$ and $15/64$, respectively. The red dashed reference is the invariant probability $1/4$. Each integer step halves the deviation from equilibrium; the connecting segments are visual interpolation, not additional Markov steps. This is a deterministic calculation of marginal laws, not a simulated sample trace, an empirical histogram or a universal convergence rate.[^tierney]

Use Play/Pause (Tab, then Enter). On narrow screens focus the diagram region and use the Left/Right arrow keys, or swipe horizontally. All values are constructed examples, not model measurements.

*Original instructional animation and fallback, CC BY-SA 4.0.*

### Animated walkthrough: Periodic and lazy kernels

<div class="reviewed-motion-scroll" role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; focus and use arrow keys to scroll">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/mh-periodic-lazy-still.svg" data-motion-src="../../../../assets/concept-animations/mh-periodic-lazy-motion.svg" data-still-src="../../../../assets/concept-animations/mh-periodic-lazy-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A circular marker alternates between probabilities one and zero, while a square marker reaches the uniform target after one step.">
</div>
</div>

[Static fallback preview](../../../../assets/concept-animations/mh-periodic-lazy-still.svg).

Consider a separate two-state example with a uniform target. A symmetric proposal that always switches states has acceptance probability one. Its transition kernel is periodic. Adding a probability one half of staying in place produces a lazy kernel:

$$
P=\begin{bmatrix}0&1\\1&0\end{bmatrix},
\qquad
P_{\mathrm{lazy}}=\tfrac12(I+P).
$$

Both preserve the uniform target and satisfy detailed balance. Starting from A, the periodic chain has $\Pr(X_n=A)=1$ at even steps and $0$ at odd steps. The lazy chain reaches the uniform marginal law after one step because every entry of its kernel is $1/2$. The target line overlaps the lazy curve after step one. The moving probes connect discrete probabilities for illustration only; the intermediate positions are not actual Markov steps. Thus even acceptance probability one and detailed balance do not imply convergence from a fixed start.[^tierney][^hastings]

Use Play/Pause (Tab, then Enter). On narrow screens focus the diagram region and use the Left/Right arrow keys, or swipe horizontally. All values are constructed examples, not model measurements.

*Original instructional animation and fallback, CC BY-SA 4.0.*

## Related methods and practical limits

- [Gibbs sampling](gibbs-sampling.md) updates a block from its exact full conditional. The target and proposal factors cancel, giving acceptance probability one for that block update.[^intro]
- [Hamiltonian Monte Carlo](hamiltonian-monte-carlo.md) uses gradients to propose longer moves on continuous targets. This addresses the slow exploration that can result from local random walks.[^neal]
- Acceptance frequency measures only how often proposals pass the test. Tiny random-walk steps can be accepted frequently while producing strongly correlated draws. Compare traces and effective sample sizes for quantities of interest across chains. The [MCMC overview](index.md) introduces these diagnostics.[^intro][^neal]

[^metropolis]: Metropolis et al. (1953), section II, describe the symmetric accept-or-stay step for molecular configurations.
[^hastings]: Hastings (1970), section 2, constructs acceptance rules for a general proposal.
[^intro]: Andrieu et al. (2003), sections 3.2–4, discuss invariance, Metropolis–Hastings and Gibbs updates.
[^tierney]: Tierney (1994), sections 2.3 and 3, formalises Metropolis kernels and conditions for convergence.
[^neal]: Neal (2012 preprint), *MCMC using Hamiltonian dynamics*, explains random-walk exploration and proposals based on Hamiltonian dynamics.

## References

### Seminal papers

- Metropolis, N., Rosenbluth, A. W., Rosenbluth, M. N., Teller, A. H. & Teller, E. (1953). *Equation of State Calculations by Fast Computing Machines*. Journal of Chemical Physics 21(6), 1087–1092. https://bayes.wustl.edu/Manual/EquationOfState.pdf — Introduces the symmetric rule in simulations of molecular configurations.
- Hastings, W. K. (1970). *Monte Carlo Sampling Methods Using Markov Chains and Their Applications*. Biometrika 57(1), 97–109. https://www.probability.ca/hastings/hastings.pdf — Generalises the acceptance rule and gives conditions on transition probabilities.
- Tierney, L. (1994). *Markov Chains for Exploring Posterior Distributions*. Annals of Statistics 22(4), 1701–1728. https://www.ma.imperial.ac.uk/~das01/MyWeb/SCBI/Papers/Tierney94.pdf — Relates invariant kernels, reachability and convergence on general state spaces.

### Surveys and textbooks

- Andrieu, C., de Freitas, N., Doucet, A. & Jordan, M. I. (2003). *An Introduction to MCMC for Machine Learning*. Machine Learning 50, 5–43. https://www.cs.princeton.edu/courses/archive/spr06/cos598C/papers/AndrieuFreitasDoucetJordan2003.pdf — Introduces detailed balance, Metropolis–Hastings and Gibbs updates with examples.
- Neal, R. M. (2012 preprint). *MCMC using Hamiltonian dynamics*. https://arxiv.org/abs/1206.1901 — Explains random-walk behaviour and how gradient-based proposals change exploration.
