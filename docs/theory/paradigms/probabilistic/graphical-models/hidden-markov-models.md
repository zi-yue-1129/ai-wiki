---
status: complete
last_reviewed: 2026-11-04
related:
  - theory/paradigms/probabilistic/graphical-models
  - theory/math/probability-statistics
tags:
  - probabilistic models
  - sequence models
  - time series
aliases:
  - 隱馬可夫模型
  - HMM
  - Hidden Markov model
  - Forward-backward algorithm
  - Viterbi algorithm
---

# Hidden Markov Models

A hidden Markov model (HMM) is a directed graphical model in which a sequence of hidden states follows a Markov chain and each state emits an observation. The observations are the only data seen, and the states must be inferred. Part of [Probabilistic graphical models](index.md).

## Overview

Many sequences have an underlying state that is not measured directly: the phoneme being spoken, the gene region in a DNA sequence, the weather behind a series of sensor readings. An HMM models this with two layers. The hidden chain \(z_1,\dots,z_T\) carries the state, and the observations \(x_1,\dots,x_T\) are emitted from it. The model is simple, its inference is exact, and it was the standard tool for speech recognition for decades (Rabiner, 1989).

## Key concepts

- **Transition matrix** \(A\): \(A_{ij}=p(z_t=j\mid z_{t-1}=i)\).
- **Emission model** \(B\): the distribution \(p(x_t\mid z_t)\), discrete or continuous.
- **Initial distribution** \(\pi\): \(p(z_1)\).
- **Markov property**: the hidden state at time \(t\) depends only on the state at time \(t-1\).

## How it works

The joint distribution factorises along the chain:

\[
p(x_{1:T},z_{1:T}) = \pi(z_1)\prod_{t=2}^{T}A_{z_{t-1}z_t}\prod_{t=1}^{T}B_{z_t}(x_t).
\]

Rabiner (1989) organises the standard problems into three:

1. **Evaluation**: compute \(p(x_{1:T})\). The forward recursion \(\alpha_t(j)=B_j(x_t)\sum_i \alpha_{t-1}(i)A_{ij}\) gives it in time \(O(TK^2)\) for \(K\) states, where \(p(x_{1:T})=\sum_j\alpha_T(j)\).
2. **Decoding**: find the most likely state sequence. The Viterbi algorithm replaces the sum in the forward recursion by a maximum and keeps back-pointers. Viterbi (1967) introduced the algorithm for decoding convolutional codes.
3. **Learning**: estimate \(A\), \(B\) and \(\pi\). The Baum–Welch procedure is an instance of expectation–maximisation. It uses the forward and backward recursions to compute posterior state probabilities. Baum et al. (1970) gave the original statistical analysis of the method.

The **forward–backward** algorithm combines the forward pass with a backward pass, \(\beta_t\), to give the posterior \(p(z_t\mid x_{1:T})\) for every time step. It is an instance of [belief propagation](belief-propagation.md) on a chain.


### Animated walkthrough: Forward sum-product inference

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="HMM teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-forward-sum-product-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-forward-sum-product-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-forward-sum-product-still.svg" width="800" height="420" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Forward recursion: probability mass travels from both predecessor states into each next-state node, yielding total observation likelihood.">
</div>
</div>

*Original instructional SVG animation, CC BY-SA 4.0.* GitHub displays the static final result; the MkDocs site provides **Play/Pause** (keyboard Tab/Enter), with a static fallback for reduced-motion preferences. At narrow widths, focus the figure and use the left/right arrow keys to scroll.

The moving dots represent **sum-product message flow**, not separately sampled state sequences. For the same synthetic two-state example used in the Viterbi animation below, use $\pi=(0.6,0.4)$, transition rows $(0.7,0.3)$ and $(0.4,0.6)$, and A/B emission likelihoods $(0.8,0.3)$, $(0.2,0.9)$, $(0.7,0.4)$. The forward recursion is

\[
\alpha_t(j)=B_j(x_t)\sum_i \alpha_{t-1}(i)A_{ij},\qquad
p(x_{1:3})=\sum_j\alpha_3(j).
\]

The exact forward messages are $\alpha_1=(0.48,0.12)$, $\alpha_2=(0.0768,0.1944)$ and $\alpha_3=(0.092064,0.055872)$. Consequently $p(x_{1:3})=0.147936$. Unlike the **max-product** Viterbi path below, these scores **sum probability mass across all hidden paths**. Values are hand-calculated teaching probabilities, **not model measurements** (Rabiner, 1989; Kschischang et al., 2001).

### Animated walkthrough: Filtering versus smoothing

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="HMM teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-filter-smooth-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-filter-smooth-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-filter-smooth-still.svg" width="800" height="420" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Filtering versus smoothing: future evidence travels backward and revises earlier state posteriors.">
</div>
</div>

*Original instructional SVG animation, CC BY-SA 4.0.* GitHub shows the final static comparison. The site's **Play/Pause** control and reduced-motion fallback use the same shared visual; the figure can be scrolled with the keyboard on small screens.

Filtering estimates $p(z_t\mid x_{1:t})$ using only observations seen **up to** time $t$. Smoothing instead uses **all** observations, including future ones:

\[
\beta_t(i)=\sum_j A_{ij}B_j(x_{t+1})\beta_{t+1}(j),\quad
p(z_t=i\mid x_{1:T})=\frac{\alpha_t(i)\beta_t(i)}{p(x_{1:T})}.
\]

For the synthetic example, the filtered probabilities of state A at $t=1,2,3$ are approximately **80.0%, 28.3%, 62.2%**. After the backward pass, the smoothed values become **73.3%, 31.7%, 62.2%**. No later observation exists after $t=3$, so the two estimates coincide at the final step. The continuous bar interpolation depicts the arrival of backward information, **not additional inference iterations or model training** (Rabiner, 1989).


### Animated walkthrough: Pairwise posterior state transitions

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="HMM pairwise posterior animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-pairwise-posterior-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-pairwise-posterior-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-pairwise-posterior-still.svg" width="800" height="420" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Three HMM state columns with posterior transition mass moving along adjacent edges; A-to-A, A-to-B, B-to-A and B-to-B bars update between the first and second transitions.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* GitHub renders the **final static state**. On MkDocs use **Play/Pause** with Tab/Enter; reduced-motion preferences show the static fallback. Focus and horizontally scroll the figure with arrow keys on smaller screens.

A state **pairwise posterior** differs from a transition probability: it conditions on the entire observed sequence and includes uncertainty about both endpoint states. With forward and backward messages computed using the same *fixed* example HMM parameters,

\[
\xi_t(i,j)=p(z_t=i,z_{t+1}=j\mid x_{1:T})
=\frac{\alpha_t(i)A_{ij}B_j(x_{t+1})\beta_{t+1}(j)}{p(x_{1:T})}.
\]

In the example the two 2-by-2 posterior tables, in row order **A,B** and column order **A,B**, are

\[
\xi_1\approx
\begin{bmatrix}0.277093&0.455548\\0.039585&0.227774\end{bmatrix},
\qquad
\xi_2\approx
\begin{bmatrix}0.254380&0.062297\\0.367943&0.315380\end{bmatrix}.
\]

Each entire table sums to one; each **row sum** equals the corresponding smoothed state posterior \(\gamma_t(i)=p(z_t=i\mid x_{1:T})\), **not** one. The animated particles indicate which adjacent-time transitions contribute to the displayed posterior masses. Bar interpolation is a visual transition between two exact tables, not an additional inference step. Values are **synthetic arithmetic, not measured model outputs** (Rabiner, 1989).

### Animated walkthrough: Baum–Welch transition M-step

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Baum-Welch transition update animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-baum-welch-transition-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-baum-welch-transition-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-baum-welch-transition-still.svg" width="800" height="420" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Expected pairwise transition counts from the E-step accumulate and are normalized separately for each previous state to form updated HMM transition rows.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* GitHub shows the static updated transition matrix; MkDocs adds keyboard-accessible **Play/Pause** and a reduced-motion fallback. On narrow viewports, focus the diagram and use the arrow keys to scroll.

Baum–Welch is **expectation–maximisation (EM)**. After the E-step computes the pairwise posterior tables above using the *old* parameters, the transition part of the M-step sums expected transition counts and normalizes **each source-state row**:

\[
N_{ij}=\sum_{t=1}^{T-1}\xi_t(i,j),\qquad
A_{ij}^{\mathrm{new}}=\frac{N_{ij}}{\sum_kN_{ik}}.
\]

The synthetic expected counts are \(N\approx\begin{bmatrix}0.531473&0.517846\\0.407528&0.543154\end{bmatrix}\). For this three-observation example, the updated transition rows are approximately **(0.5065, 0.4935)** from state A and **(0.4287, 0.5713)** from state B, compared with the original **(0.7, 0.3)** and **(0.4, 0.6)**. Counts are *expected*, not hard-counted Viterbi transitions. This animation illustrates **only the transition-parameter M-step of one EM iteration**; a complete HMM update also re-estimates initial-state and emission parameters where applicable. The gradual bar fill is presentation, not iterative optimisation or an empirical likelihood curve (Baum et al., 1970; Rabiner, 1989).

### Animated walkthrough: Viterbi decoding

![Four-stage Viterbi trellis showing max-product scores and the A–B–A traceback](../../../../assets/concept-animations/viterbi-trellis-motion.svg)

*Original teaching animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/viterbi-trellis-still.svg). On the MkDocs site, use **Play/Pause** (also accessible with Tab and Enter); reduced-motion settings show the final static path.

The example has two hidden states, A and B, and three observations. Its **illustrative** initial distribution is \(\pi=(0.6,0.4)\), transition rows are \(A=(0.7,0.3)\) and \(B=(0.4,0.6)\), and the emission likelihoods for A/B are \((0.8,0.3)\), \((0.2,0.9)\), and \((0.7,0.4)\) at \(t=1,2,3\). Viterbi computes \(\delta_t(j)=p(x_t\mid z_t=j)\max_i[\delta_{t-1}(i)A_{ij}]\) and stores the maximising predecessor, rather than summing paths as in the forward algorithm. The scores shown in the nodes are rounded: at the last step, \(\delta_3(A)=0.036288\) and \(\delta_3(B)=0.031104\). Backtracking therefore gives **A → B → A**, the most probable *joint state path*, not a sequence of separately maximised marginal states. These are hand-calculated teaching values, **not measured model outputs** (Viterbi, 1967; Rabiner, 1989).

### Animated walkthrough: Scaled forward messages

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-forward-scaling-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-forward-scaling-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-forward-scaling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Selected sequence lengths from 1 to 324: negative log likelihood grows while normalized state probabilities approach one half; the unscaled likelihood underflows in float64.">
</div>
</div>

*Original instructional SVG animation (10 seconds), CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-forward-scaling-still.svg). MkDocs provides **Play/Pause** (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

To avoid numerical underflow, normalize each forward message while retaining its normalization factor. For $t\ge2$, define $u_t(j)=B_j(x_t)\sum_i f_{t-1}(i)A_{ij}$; initialize $u_1(j)=\pi_j B_j(x_1)$. Then

$$
c_t=\sum_j u_t(j),\qquad f_t(j)=u_t(j)/c_t,
$$

$$
\log p(x_{1:T})=\sum_{t=1}^T\log c_t.
$$

This convention assumes positive $c_t$; a zero factor indicates an impossible observation prefix in exact arithmetic. The normalized message is $f_t(j)=p(z_t=j\mid x_{1:t})$, not the sequence likelihood.

For a separate synthetic example, let $\pi=(0.9,0.1)$, transition rows be $(0.75,0.25)$ and $(0.25,0.75)$, and the repeated observed symbol have likelihood 0.1 in both states. Thus $c_t=0.1$, $p(x_{1:T})=10^{-T}$, and $f_t(A)=0.5+0.4(0.5)^{t-1}$. At $T=324$ the exact positive sequence likelihood rounds to zero in IEEE binary64 (round-to-nearest), whereas the log likelihood $-324\log 10$ remains representable. The selected lengths are not uniformly spaced; bars interpolate between exact checkpoints for presentation. These are synthetic calculations, not measured model outputs (Rabiner, 1989). The remaining emission probability can be assigned to a second symbol.

### Animated walkthrough: Incompatible marginal modes

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-marginal-map-conflict-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-marginal-map-conflict-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-marginal-map-conflict-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="A joint posterior table accumulates row and column probabilities; the two marginal modes pick the zero-probability A-to-A cell, while joint MAP chooses A-to-B with probability 0.30.">
</div>
</div>

*Original instructional SVG animation (10 seconds), CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-marginal-map-conflict-still.svg). MkDocs provides **Play/Pause** (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

Viterbi maximizes the probability of the entire hidden path, whereas marginal decoding independently chooses the most probable state at each time. Consider a separate two-step, three-state example with uninformative observations, initial distribution $(0.58,0.25,0.17)$ and transition rows $(0,15/29,14/29)$, $(1,0,0)$ and $(1,0,0)$. The joint posterior, rows indexed by $z_1$ and columns by $z_2$ in A, B, C order, is

$$
J=\begin{bmatrix}0&0.30&0.28\\0.25&0&0\\0.17&0&0\end{bmatrix}.
$$

Row sums $(0.58,0.25,0.17)$ and column sums $(0.42,0.30,0.28)$ each select A, so independent marginal decoding returns A → A with **zero** joint posterior. Joint MAP instead returns A → B (0.30), the unique largest cell. Marginal modes minimize expected per-position zero-one loss without a path constraint; joint MAP minimizes expected whole-path zero-one loss. The animation reveals row sums, column sums and then the two choices; bar interpolation is visual, not inference. These are synthetic arithmetic values, not measured outputs (Rabiner, 1989).

### Animated walkthrough: Categorical emission M-step

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-emission-soft-counts-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-emission-soft-counts-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-emission-soft-counts-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="The observations X, Y, X are highlighted in turn as fractional counts accumulate for states A and B, then each state's counts are normalized into emission probabilities.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-emission-soft-counts-still.svg). MkDocs provides Play/Pause (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

For a categorical emission model, the E-step posterior responsibilities $\gamma_t(j)=p(z_t=j\mid x_{1:T})$ supply fractional counts for each observed symbol $k$:

$$
C_{jk}=\sum_{t=1}^T\gamma_t(j)\mathbf{1}[x_t=k],\qquad
B_j^{\mathrm{new}}(k)=\frac{C_{jk}}{\sum_l C_{jl}}.
$$

For a separate synthetic example with symbols X and Y, take initial probabilities $(1/2,1/2)$, transition rows $(3/4,1/4)$ and $(1/4,3/4)$, and emission rows $(4/5,1/5)$ and $(1/5,4/5)$. For the observed sequence X, Y, X, enumerating all eight hidden paths gives likelihood $73/800$ and the smoothed probabilities of A $(268,169,268)/365$. The expected emission counts for A are $(536,169)/365$ and for B are $(194,196)/365$. The new emission rows are $(536,169)/705$ and $(97,98)/195$. The animation accumulates fractional counts symbol by symbol (100 pixels per expected count on the left), then normalizes each state's row independently (250 pixels for total probability one on the right).

Unlike hard Viterbi assignments, each observation contributes to both states according to its posterior responsibilities. This is only the categorical emission part of one EM M-step, with positive expected state occupancies and no pseudocounts. Interpolated bars depict accumulation and normalization, not repeated EM iterations. All numbers are synthetic arithmetic, not measured model outputs (Baum et al., 1970; Rabiner, 1989).

### Animated walkthrough: Geometric versus explicit state duration

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-duration-survival-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-duration-survival-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-duration-survival-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="At durations one through six, geometric survival decreases gradually while the fixed-three-step duration survives through step three and drops to zero thereafter.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-duration-survival-still.svg). MkDocs provides Play/Pause (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

In a time-homogeneous HMM, a visit to state $j$ lasts a geometrically distributed number of consecutive time steps $D$ when $A_{jj}<1$. For $d\ge1$, its survival and conditional exit probability are

$$
P(D\ge d)=A_{jj}^{d-1},\qquad
P(D=d\mid D\ge d)=1-A_{jj}.
$$

Compare a synthetic state with $A_{jj}=2/3$ to an explicit-duration state that always lasts three steps. Both have mean duration three; the former has survival $(2/3)^{d-1}$ and constant exit hazard $1/3$, whereas the latter has survival one through $d=3$ and zero afterward, with exit hazards 0, 0, 1 (undefined after step three). The animation reveals survival probabilities at six successive durations; the bars are presentation, not sampled trajectories or estimates. The geometric tail continues beyond the displayed range.

This distinction motivates hidden semi-Markov models with explicit duration distributions, or HMMs with additional substates to encode duration structure. Equal means do not imply equal duration distributions. These are analytic teaching distributions, not model measurements (Rabiner, 1989).

### Animated walkthrough: Feasible posterior decoding

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-feasible-posterior-decoding-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-feasible-posterior-decoding-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-feasible-posterior-decoding-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Five feasible paths are compared by joint probability and expected number of correct positions; MAP selects B to A, while minimum expected Hamming loss selects A to B.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-feasible-posterior-decoding-still.svg). MkDocs provides Play/Pause (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

Independent marginal decoding may violate path constraints. Another decision rule minimizes expected Hamming loss subject to a positive-posterior path constraint. The expected number of correct positions is

$$
S(\hat z)=\sum_{t=1}^T\gamma_t(\hat z_t),\qquad
\mathbb E[L_{\mathrm{Hamming}}(z,\hat z)\mid x]=T-S(\hat z).
$$

For a separate four-state, two-step HMM with uninformative observations, take initial probabilities $(0.60,0.25,0.15,0)$ and nonzero transitions A to B, C, D with probabilities $(21,20,19)/60$, and B, C, D to A with probability one. The positive joint posterior masses for AB, AC, AD, BA, CA are $(0.21,0.20,0.19,0.25,0.15)$. Marginals in A–D order are $(0.60,0.25,0.15,0)$ and $(0.40,0.21,0.20,0.19)$.

Independent modes select impossible AA; joint MAP selects BA (0.25). Expected matches for AB, AC, AD, BA, CA are $(0.81,0.80,0.79,0.65,0.55)$, so constrained Hamming decoding selects AB, with expected loss 1.19 rather than 1.35 for BA. For a longer chain, dynamic programming maximizes summed posterior rewards over feasible edges instead of joint path probability. The bars use separate scales restricted to the displayed ranges; growth is visual interpolation. Values are synthetic arithmetic, not model measurements. The posteriors follow forward–backward (Rabiner, 1989); the Hamming objective follows from linearity of expectation.

### Animated walkthrough: Gaussian emission M-step

<div role="group" tabindex="0" style="max-width:100%;overflow-x:auto" aria-label="Teaching animation; use arrow keys to scroll horizontally">
<div style="width:640px">
<img data-source-asset-urls src="../../../../assets/concept-animations/hmm-gaussian-emission-update-still.svg" data-motion-src="../../../../assets/concept-animations/hmm-gaussian-emission-update-motion.svg" data-still-src="../../../../assets/concept-animations/hmm-gaussian-emission-update-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" alt="Three observations per state have circle areas proportional to responsibilities; weighted mean and one-standard-deviation interval move as observations are included.">
</div>
</div>

*Original 12-second instructional SVG animation, CC BY-SA 4.0.* [Static GitHub preview](../../../../assets/concept-animations/hmm-gaussian-emission-update-still.svg). MkDocs provides Play/Pause (Tab/Enter), a static reduced-motion fallback, and keyboard scrolling of the focused figure on narrow screens.

For scalar Gaussian emissions with positive expected occupancy, the maximum-likelihood M-step uses fixed E-step responsibilities:

$$
\mu_j^{\mathrm{new}}=\frac{\sum_t\gamma_t(j)x_t}{\sum_t\gamma_t(j)},\qquad
(\sigma_j^2)^{\mathrm{new}}=\frac{\sum_t\gamma_t(j)(x_t-\mu_j^{\mathrm{new}})^2}{\sum_t\gamma_t(j)}.
$$

For a separate synthetic example, observations are $(0,2,4)$, initial probabilities are equal, and both transition rows are $(1/2,1/2)$ (independent states). Old Gaussian means are $(0,4)$ with common variance $8/\log 3$. Responsibilities for A are $(3/4,1/2,1/4)$ and for B $(1/4,1/2,3/4)$. Both have total responsibility $3/2$. The updated means are $(4/3,8/3)$ and variances are both $20/9$.

Circle area is proportional to responsibility, not radius. The orange marker and interval show weighted mean and one standard deviation as observations are included. After the first observation, partial variance is zero: this is a partial sufficient statistic, not a fitted zero-variance Gaussian. Intermediate interpolation is visual; final values use all observations and the updated mean. No variance floor, prior or repeated EM iterations are applied. Values are synthetic calculations, not model measurements (Baum et al., 1970; Rabiner, 1989).


## Variants

- **Discrete HMMs** emit from a finite alphabet, and **Gaussian HMMs** emit continuous vectors, usually from a mixture of Gaussians per state.
- **Input–output HMMs** and **hidden semi-Markov models** extend the basic form with input-dependent transitions and explicit state durations.
- The linear-Gaussian version of a state-space model with continuous states leads to the Kalman filter (Kalman, 1960).

## Results and limits

- The three algorithms are exact and efficient for a chain. The cost grows with the square of the number of states.
- The Markov assumption is strong. The state at time \(t\) has no memory beyond its predecessor, so long-range dependence must be encoded in the state space.
- Discriminative and neural sequence models have replaced HMMs in many tasks, but the HMM remains a clear baseline for inference and interpretable probabilistic structure.
- Learning by Baum–Welch finds a local maximum of the likelihood, and the result depends on the initialisation.

## Applications

- **Speech recognition**: states model phonemes or sub-phoneme units, and observations are acoustic feature vectors (Rabiner, 1989).
- **Decoding**: Viterbi decoding of convolutional codes, from which the algorithm takes its name (Viterbi, 1967).
- **Bioinformatics**: gene and protein-domain detection from sequences, where hidden states mark functional regions.

## Open questions

- Choosing the number of hidden states is largely empirical, and model selection criteria for it are imperfect.
- Long-range structure in sequences needs more states or richer models, which increases the cost of inference.
- The gap between HMMs and neural sequence models on tasks with abundant data is well documented, but the reasons for it are only partly understood.

## References

### Seminal papers

- Baum, L. E., Petrie, T., Soules, G. & Weiss, N. (1970). A maximization technique occurring in the statistical analysis of probabilistic functions of Markov chains. *The Annals of Mathematical Statistics* 41(1), 164–171. https://doi.org/10.1214/aoms/1177697196 — Gives the expectation-maximisation style procedure for estimating hidden Markov model parameters.
- Viterbi, A. J. (1967). Error bounds for convolutional codes and an asymptotically optimum decoding algorithm. *IEEE Transactions on Information Theory* 13(2), 260–269. https://doi.org/10.1109/TIT.1967.1054010 — Introduces the Viterbi algorithm for most-likely state-sequence decoding.
- Rabiner, L. R. (1989). A tutorial on hidden Markov models and selected applications in speech recognition. *Proceedings of the IEEE* 77(2), 257–286. https://doi.org/10.1109/5.18626 — Tutorial on evaluation, decoding and learning for HMMs, with speech applications.
- Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering* 82(1), 35–45. https://doi.org/10.1115/1.3662552 — Recursive estimator for the linear-Gaussian analogue of the HMM.

### Surveys and textbooks

- Murphy, K. P. (2022). *Probabilistic Machine Learning: An Introduction*. MIT Press. https://github.com/probml/pml-book — Repository for Murphy's textbook series; chapters on HMM inference and learning.
- Kschischang, F. R., Frey, B. J. & Loeliger, H.-A. (2001). Factor graphs and the sum-product algorithm. *IEEE Transactions on Information Theory* 47(2), 498–519. https://doi.org/10.1109/18.910572 — Shows the forward–backward algorithm as sum-product message passing on a chain.
