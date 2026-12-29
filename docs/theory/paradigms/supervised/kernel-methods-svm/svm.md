---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/paradigms/supervised/kernel-methods-svm
  - theory/paradigms/supervised/linear-models
  - theory/paradigms/supervised/loss-functions-and-optimization
  - theory/paradigms/supervised/generalization-theory
  - theory/paradigms/supervised/trees-and-ensembles
tags:
  - supervised learning
  - kernels
  - classification
aliases:
  - SVM
  - Support vector machine
  - Support-vector networks
  - 支援向量機
  - 支持向量機
---

# Support Vector Machines

A support vector machine (SVM) learns a decision score by balancing a wide margin against penalties for margin violations. It can draw non-linear boundaries by working with a kernel instead of explicit features. The family-level picture of kernel methods is on the [Support Vector Machines and Kernel Methods](index.md) page.

## Overview

The SVM combines two ideas. The first is the maximum-margin principle: among the boundaries that separate the training data, pick the one farthest from the nearest points. Cortes and Vapnik (1995) state that the special properties of the resulting decision surface give high generalization ability. The second is the kernel trick. The training problem depends on the data only through inner products, so replacing those products with a kernel gives a linear rule in a high-dimensional feature space without building that space.

Boser, Guyon and Vapnik (1992) gave a training algorithm that maximises the margin, whose solution is a linear combination of supporting patterns, and whose form can use kernels. Cortes and Vapnik (1995) extended the method to non-separable training data. That is the version most people mean today by "SVM".

## Key concepts

- **Margin**: for a nonzero linear weight vector $w$, the decision boundary is $w^\top x+b=0$ and the two unit-level hyperplanes are $w^\top x+b=\pm1$. Their gap is $2/\lVert w\rVert$; soft-margin training points may lie inside this gap.
- **Support vectors**: training points with nonzero dual weights $\alpha_i$. At an optimum, a point with $y_i f(x_i)>1$ has zero weight.
- **Slack and soft margin**: slack variables $\xi_i \ge 0$ let some points violate the margin, and a constant $C$ sets the cost of those violations.
- **Hinge loss**: the penalty $\max(0, 1 - y f(x))$ that the soft-margin objective applies to each point.
- **Kernel**: a function $k(x, x') = \langle \phi(x), \phi(x') \rangle$ that equals an inner product in a feature space $\phi$, which is never computed directly. A valid kernel is symmetric and positive semi-definite (Mercer's condition).

## How it works

For binary labels $y_i\in\{-1,+1\}$ and $C>0$, the soft-margin problem in primal form is[^svm-score]

$$
\min_{w, b, \xi}\ \tfrac12\lVert w\rVert^2 + C\sum_{i=1}^{n}\xi_i \quad \text{subject to}\quad y_i\big(w^\top\phi(x_i) + b\big) \ge 1 - \xi_i,\ \ \xi_i \ge 0
$$

Its dual depends on the data only through kernel values:

$$
\max_{\alpha}\ \sum_{i}\alpha_i - \tfrac12\sum_{i,j}\alpha_i\alpha_j\,y_i y_j\,k(x_i,x_j) \quad \text{subject to}\quad 0 \le \alpha_i \le C,\ \ \sum_i \alpha_i y_i = 0
$$

Prediction computes a real-valued decision score from the support vectors, the points with $\alpha_i>0$, then takes its sign for the label:[^svm-score]

$$
f(x)=\sum_i\alpha_i y_i k(x_i,x)+b,\qquad \hat y(x)=\operatorname{sign}(f(x)).
$$

The usual kernels are linear, polynomial and Gaussian (RBF):

- Linear: $k(x, x') = x^\top x'$.
- Polynomial: $k(x, x') = (x^\top x' + c)^p$.
- Gaussian (RBF): $k(x, x') = \exp(-\gamma\lVert x - x'\rVert^2)$.

## What the support-vector weights mean

For the displayed binary C-SVC problem, put $m_i=y_i f(x_i)$. At an optimum with $C>0$, each slack is the hinge loss:

$$\xi_i=\max(0,1-m_i).$$

The Karush–Kuhn–Tucker (KKT) complementarity conditions include[^svm-kkt]

$$\alpha_i(m_i-1+\xi_i)=0,\qquad (C-\alpha_i)\xi_i=0.$$

Together with primal and dual feasibility, these imply:

| Dual weight at an optimum | Functional margin | Slack / hinge loss |
| --- | --- | --- |
| $\alpha_i=0$ | $m_i\ge1$ | $0$ |
| $0<\alpha_i<C$ | $m_i=1$ | $0$ |
| $\alpha_i=C$ | $m_i\le1$ | $1-m_i$ |

The equality cases matter: a point at $m_i=1$ need not have a nonzero weight, and a weight at $C$ need not indicate a classification error. Points with $0<m_i<1$ are correctly classified but violate the unit margin. A negative margin indicates an incorrect sign; at zero, the score is tied.

### An exact soft-margin example

These six one-dimensional training points form an **invented, analytically checked example**. Use the linear kernel, $C=1/2$, $w=1$ and $b=0$, so $f(x)=x$.

| $x_i$ | $y_i$ | $m_i=y_i f(x_i)$ | $\alpha_i$ | $\xi_i$ |
| --- | --- | --- | --- | --- |
| $-2$ | $-1$ | $2$ | $0$ | $0$ |
| $-1$ | $-1$ | $1$ | $1/4$ | $0$ |
| $-1/2$ | $-1$ | $1/2$ | $1/2$ | $1/2$ |
| $1/2$ | $1$ | $1/2$ | $1/2$ | $1/2$ |
| $1$ | $1$ | $1$ | $1/4$ | $0$ |
| $2$ | $1$ | $2$ | $0$ | $0$ |

The table satisfies both sets of constraints and both complementarity equations. It also gives $\sum_i\alpha_i y_i=0$ and $\sum_i\alpha_i y_i x_i=1=w$. The primal and dual objective values agree:

$$P=\tfrac12 w^2+C\sum_i\xi_i=1,\qquad D=\sum_i\alpha_i-\tfrac12\left(\sum_i\alpha_i y_i x_i\right)^2=1.$$

Primal feasibility, dual feasibility and equal objective values certify optimality for this convex linear-kernel problem. This is an exact constructed solution, not a solver benchmark or a claim that the optimum is unique.

All six labels are predicted correctly. Nevertheless, the two points at $x=\pm1/2$ have hinge loss $1/2$ and weights at $C$. Replacing the real-valued $f(x)$ by its predicted sign inside the hinge loss would incorrectly report zero loss for these points. Soft-margin SVM can therefore accept margin violations even on a separable dataset.

## Margin-to-hinge visual walkthrough

<div role="region" tabindex="0" aria-label="Scrollable teaching figure" style="width:100%;overflow-x:auto">
  <img data-source-asset-urls src="../../../../assets/concept-animations/svm-margin-hinge-still.svg" data-motion-src="../../../../assets/concept-animations/svm-margin-hinge-motion.svg" data-still-src="../../../../assets/concept-animations/svm-margin-hinge-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="Animated SVM margin example with a positive point crossing the unit-margin and a linked hinge-loss cursor.">
</div>

[View original continuously animated SVG](../../../../assets/concept-animations/svm-margin-hinge-motion.svg)

The blue and teal points are **fixed, synthetic examples**. Only the orange positive-class point moves, while the classifier and its supporting hyperplanes remain fixed. Its *signed functional margin* is illustrated by $yf(x)=(x-164)/45$ in diagram coordinates; the hinge penalty $\max(0,1-yf(x))$ stays zero at or beyond the positive-class unit margin, then grows linearly when that margin is violated. This is a **what-if sweep of an input sample**, not an SVM training trajectory or a measured dataset. The MkDocs Play/Pause control supports keyboard activation. On phones, scroll the figure horizontally.

[Open GitHub-readable static fallback](../../../../assets/concept-animations/svm-margin-hinge-still.svg). *Original instructional figure, CC BY-SA 4.0.*

## Key methods

### A training algorithm for optimal margin classifiers (Boser, Guyon & Vapnik, 1992)

- **Problem:** A maximum-margin classifier generalises well, but it needs a non-linear boundary. Computing a high-dimensional feature map explicitly is expensive, so the method must work without it.
- **Core idea:** Train the maximum-margin classifier through its dual form, where the data appear only as inner products. Replacing each inner product with a kernel evaluates the classifier in a feature space without constructing it. The solution is a linear combination of the supporting patterns.
- **Equation or algorithm:** the hard-margin dual. It is the soft-margin dual above with the upper bound $C$ removed and $\alpha_i \ge 0$:

$$
\max_{\alpha}\ \sum_{i}\alpha_i - \tfrac12\sum_{i,j}\alpha_i\alpha_j\,y_i y_j\,k(x_i,x_j) \quad \text{subject to}\quad \alpha_i \ge 0,\ \ \sum_i \alpha_i y_i = 0
$$

- **Results:** The paper reports experiments on handwritten digit databases. The abstract gives no error figures, and the paper's tables were not checked in this pass, so no values are stated here.
- **Limitations:** The hard-margin form requires separable data. Training solves a quadratic programme over all training points, so the cost grows quickly with the number of examples.

### Support-vector networks (Cortes & Vapnik, 1995)

- **Problem:** Real training data are rarely separable, so the hard-margin problem may have no solution. The method needs to allow some errors while keeping the margin idea.
- **Core idea:** Extend the margin method to non-separable data. Inputs are mapped into a very high-dimensional feature space, where a linear decision surface is built. Each violation is charged through slack variables and the constant $C$.
- **Equation or algorithm:** the soft-margin primal and dual, and the kernel decision function, as given in How it works.
- **Results:** The abstract mentions a benchmark on optical character recognition but gives no error rates, so none are stated here.
- **Limitations:** The constant $C$ and the kernel parameters, such as $\gamma$ for the RBF kernel, must be tuned, usually by cross-validation. On noisy data the number of support vectors, and with it the prediction cost, can grow. Training cost still rises quickly with the number of examples.

## Connections

- The family view and the comparison of kernels is on [Support Vector Machines and Kernel Methods](index.md).
- The decision function is linear in feature space, so the method sits beside [Linear Models](../linear-models/index.md).
- The hinge loss links SVM training to the [loss functions](../loss-functions-and-optimization/index.md) view of classification.
- The margin is the central quantity in margin-based bounds in [Generalization Theory](../generalization-theory/index.md).
- On tabular data, the usual alternatives are [Random Forests](../trees-and-ensembles/random-forests.md) and [Gradient Boosting](../trees-and-ensembles/gradient-boosting.md).
- Kernel-based Bayesian models such as Gaussian processes are covered in [Instance-Based and Probabilistic Methods](../instance-based-and-probabilistic/index.md).

## Open questions

- Learned deep features can replace hand-chosen kernels. When is a fixed kernel still the better choice, especially with little data?
- How should $C$ and the kernel width be set when the data are too large for repeated cross-validation?

[^svm-score]: Chang & Lin, *LIBSVM* (below), §2.1 gives the binary C-SVC primal, dual and prediction formulas. https://www.csie.ntu.edu.tw/~cjlin/papers/libsvm.pdf
[^svm-kkt]: Schölkopf & Smola (2003, below), §4, especially equations (37)–(41), covers soft margins, dual bounds and complementarity; the table follows from these conditions. https://alex.smola.org/papers/2003/SchSmo03c.pdf

## References

### Seminal papers

- Boser, B. E., Guyon, I. M. & Vapnik, V. N. (1992). A training algorithm for optimal margin classifiers. COLT 1992, pp. 144–152. https://doi.org/10.1145/130385.130401 — Introduces the maximum-margin training algorithm in its dual form, which lets kernels replace inner products.
- Cortes, C. & Vapnik, V. (1995). Support-vector networks. *Machine Learning*, 20(3), 273–297. https://doi.org/10.1007/BF00994018 — Extends the margin classifier to non-separable training data by allowing violations at a cost.

### Surveys and textbooks

- Schölkopf, B. & Smola, A. J. (2003). *A Short Introduction to Learning with Kernels*. In *Advanced Lectures on Machine Learning*. https://alex.smola.org/papers/2003/SchSmo03c.pdf — Author-hosted tutorial deriving margin classifiers, soft-margin dual bounds and complementarity.

- Vapnik, V. N. (1995). *The Nature of Statistical Learning Theory*. Springer. https://doi.org/10.1007/978-1-4757-2440-0 — The statistical learning theory behind margin-based generalisation.
- Schölkopf, B. & Smola, A. J. (2002). *Learning with Kernels*. MIT Press. https://mitpress.mit.edu/9780262194754/learning-with-kernels/ — Standard text on kernels, support vector machines and their theory and algorithms.

### Articles and documentation

- Chang, C.-C. & Lin, C.-J. (2011). LIBSVM: A library for support vector machines. *ACM Transactions on Intelligent Systems and Technology*, 2(3), Article 27. https://www.csie.ntu.edu.tw/~cjlin/papers/libsvm.pdf — The widely used SVM library and its solver.
