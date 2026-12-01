---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/theorem-proving
tags:
  - automated reasoning
  - first-order logic
  - refutation
aliases:
  - 歸結原理
  - 歸結
  - Resolution
  - Resolution principle
---

# Resolution

Resolution is an inference rule that derives a new clause from two clauses containing complementary literals. Refutation with resolution proves a statement by showing that its negation, added to the axioms, leads to the empty clause. Part of [Automated theorem proving](index.md).

## Overview

Logic statements can be converted into a normal form, a set of clauses, each a disjunction of literals. Resolution works on this set. Resolution remains the basis of many first-order provers, and clause form is still the standard input for automated reasoning. Robinson (1965) showed that a single rule, applied together with unification of variables, is refutation-complete for first-order logic: if a set of clauses is unsatisfiable, repeated resolution eventually derives the empty clause. This gave automated provers a single, mechanical inference rule.

## Key concepts

- **Literal and clause**: a literal is an atom or its negation, and a clause is a disjunction of literals. A set of clauses is understood as their conjunction.
- **Complementary literals**: two literals, one the negation of the other, such as \(p\) and \(\neg p\).
- **Unification**: finding a substitution of variables that makes two atoms identical. It lets resolution apply to first-order clauses.
- **Empty clause**: a clause with no literals, which is false. Deriving it proves the set of clauses unsatisfiable.
- **Clause normal form**: before resolution, a formula is converted to conjunctive normal form, its quantifiers are removed by skolemisation, and the result is split into clauses. This conversion is a standard preprocessing step in provers.

## How it works

From clauses \(C_1 = A\lor L\) and \(C_2 = B\lor\neg L'\), where \(\sigma\) is the most general unifier of \(L\) and \(L'\), the resolvent is

\[
(A\lor B)\sigma.
\]

Starting from the clauses of the axioms and the negated goal, the prover repeatedly adds resolvents. The proof succeeds when the empty clause is derived. A strategy controls which pairs to resolve. Set-of-support requires at least one parent to belong to the support set (initially usually the negated goal, then also its descendants); its usual completeness result assumes the clauses outside that set are satisfiable. Linear resolution uses the previous resolvent as one parent. First-order refutation completeness requires suitable search conditions and factoring (or Robinson's rule incorporating factors), rather than arbitrary repeated binary resolution.

**Example.** Take the clauses \(\neg p\lor q\) and \(p\), together with the negated goal \(\neg q\). Resolving the first two on \(p\) gives \(q\), and resolving \(q\) with \(\neg q\) gives the empty clause, so the goal \(q\) is proved. This schematic example is not from a particular system.


### Animated walkthrough: a three-step refutation

<div role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-refutation-chain-still.svg" data-still-src="../../../../assets/concept-animations/resolution-refutation-chain-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-refutation-chain-motion.svg" alt="Three rows of propositional resolution: eliminate P from P or Q and not P or R to obtain Q or R; eliminate Q with not Q to obtain R; eliminate R with not R to obtain the empty clause." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>


#### Interactive lab: derive each resolvent

<div data-aiwiki-lab="resolution" data-lang="en">
<p>Open the MkDocs site to inspect each inference; the full static refutation remains available above.</p>
</div>

The simulator **computes** each propositional resolvent by removing a complementary literal pair and collecting the remaining literals. The empty clause proves the conjunction of the four original clauses unsatisfiable. It does **not** model prover runtimes, proof-search branching, or first-order unification.

Controls: **Play/Pause, Previous/Next, seek, 0.5×/1×/2× speed and Reset**. Native controls support keyboard input; reduced-motion users start paused and can inspect steps manually.

Each row takes **two parent clauses** on the left and produces a **resolvent** on the right. The purple cursor traces the elimination: \((P\lor Q)\) and \((\neg P\lor R)\) yield \(Q\lor R\); resolving with \(\neg Q\) yields \(R\); resolving with \(\neg R\) yields the **empty clause** \(\square\). The empty clause shows that the *entire conjunction of the four starting clauses is unsatisfiable*. A derived clause is reused as a parent on the following row.

This is a **hand-constructed propositional proof**, not a prover execution, benchmark or demonstration of first-order unification. On narrow screens, focus and scroll the diagram horizontally rather than shrinking its labels.

On MkDocs use **Play/Pause** (mouse or keyboard); reduced-motion mode and GitHub display the complete static refutation. Original **CC BY-SA 4.0** illustration of Robinson's resolution rule (1965), cited below.

### Animated walkthrough: first-order unification and resolution

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="Scrollable first-order resolution diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-unification-still.svg" data-still-src="../../../../assets/concept-animations/resolution-unification-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-unification-motion.svg" alt="Match the arguments of P(x,f(y)) and P(a,f(b)), bind x to a and y to b, and apply the substitution to obtain Q(a) or R(b)." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Complete static preview](../../../../assets/concept-animations/resolution-unification-still.svg)

Take $P(x,f(y))\lor Q(x)$ and $\neg P(a,f(b))\lor R(b)$, where $a,b$ are constants, $f$ is a unary function symbol, and $x,y$ are variables. In general, rename variables in different parent clauses apart before matching. The complementary atoms generate the simultaneous equations $x=a$ and $f(y)=f(b)$; decomposing the second yields $y=b$. The most general unifier (MGU) is $\sigma=\{x\mapsto a,y\mapsto b\}$.

Apply $\sigma$ to the **whole** parent clauses, not merely the selected literals. Remove the now-complementary $P$ literals and retain $Q(a)\lor R(b)$. The result is a logical consequence of the parents, not a claim that either disjunct is individually true.

### Animated walkthrough: the occurs check

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="Scrollable first-order resolution diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-occurs-check-still.svg" data-still-src="../../../../assets/concept-animations/resolution-occurs-check-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-occurs-check-motion.svg" alt="Matching P(x,x) and P(y,f(y)) gives x equals y and x equals f(y); substitution exposes y equals f(y), rejected by the occurs check." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Complete static preview](../../../../assets/concept-animations/resolution-occurs-check-still.svg)

For the complementary unit clauses $P(x,x)$ and $\neg P(y,f(y))$, the argument equations are $x=y$ and $x=f(y)$. Substituting $x\mapsto y$ into the second yields $y=f(y)$. The occurs check rejects this binding: a finite syntactic term cannot equal a proper term containing itself. This is a failure of first-order syntactic unification, not a proof of unsatisfiability or a statement about the interpretation of equality in an arbitrary model. In contrast, replacing the second atom with $P(y,y)$ permits the unifier $\{x\mapsto y\}$.

The two hand-constructed examples illustrate Robinson's unification and resolution rule (1965, cited below); they are not measurements or execution traces of a theorem prover. On MkDocs use Play/Pause (mouse or keyboard); on narrow screens focus the diagram and scroll horizontally. Reduced-motion mode and GitHub provide complete static fallbacks. Original illustrations, **CC BY-SA 4.0**.

### Animated walkthrough: factoring within a clause

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="Scrollable first-order resolution diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-factoring-still.svg" data-still-src="../../../../assets/concept-animations/resolution-factoring-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-factoring-motion.svg" alt="Within one clause, unify P(x) and P(a), substitute a for x throughout the clause including Q(x), then merge the duplicate P(a) literals." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Complete static preview](../../../../assets/concept-animations/resolution-factoring-still.svg)

For the universally quantified clause $P(x)\lor P(a)\lor Q(x)$, the same-polarity literals $P(x)$ and $P(a)$ have MGU $\{x\mapsto a\}$. Apply it to **every** literal to obtain $P(a)\lor P(a)\lor Q(a)$, then remove the duplicate to obtain the factor $P(a)\lor Q(a)$. Factoring is a sound inference (the factor is a consequence of the parent), not necessarily an equivalent replacement for the universally quantified parent.

### Animated walkthrough: standardizing variables apart

<div class="resolution-source-scroll" role="region" tabindex="0" aria-label="Scrollable first-order resolution diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/resolution-standardize-apart-still.svg" data-still-src="../../../../assets/concept-animations/resolution-standardize-apart-still.svg" data-motion-src="../../../../assets/concept-animations/resolution-standardize-apart-motion.svg" alt="Rename x in the right parent to y, unify x with f(y), then resolve to obtain Q(f(y)) or R(y)." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Complete static preview](../../../../assets/concept-animations/resolution-standardize-apart-still.svg)

Each parent clause has its own implicit universal quantifier scope. For $P(x)\lor Q(x)$ and $\neg P(f(x))\lor R(x)$, rename the second clause's variable to a fresh $y$ before matching. The resulting equation $x=f(y)$ has MGU $\{x\mapsto f(y)\}$, giving $Q(f(y))\lor R(y)$. Treating the two printed occurrences of $x$ as the same variable across parents would instead produce the spurious occurs-check failure $x=f(x)$.

Both are schematic examples of first-order resolution and factoring (Robinson, 1965, cited below), not prover traces or measurements. Use Play/Pause on the MkDocs site; focus and scroll horizontally on narrow screens. Reduced-motion mode and GitHub provide complete static previews. Original artwork, **CC BY-SA 4.0**.

## Variants

- **Factoring** merges literals that are identical after unification within a single clause.
- **Ordered resolution** restricts which literals can be resolved, which reduces the search space.
- **Paramodulation and superposition** add rules for equality, which are needed for many mathematical problems.

## Results and limits

- Resolution with unification is refutation-complete for first-order logic, which is the central result of Robinson (1965).
- The search can grow quickly, because many irrelevant clauses are derived. Strategies control this but do not remove it.
- First-order validity is undecidable in general, so provers may run forever on satisfiable inputs without a proof of satisfiability.
- For propositional problems, resolution is one option, and the DPLL search is often more efficient in practice (Davis, Logemann & Loveland, 1962).

## Applications

- **Logic programming**: Prolog's evaluation is based on a restricted form of resolution.
- **Automated proof search**: many first-order provers implement resolution with search strategies.
- **Knowledge base queries**: answering questions over logical facts by refutation.

## Open questions

- Strategies that reliably find short proofs for large problems are still largely heuristic.
- Combining resolution with learned guidance and with equality reasoning is an active area.

## References

### Seminal papers

- Robinson, J. A. (1965). A machine-oriented logic based on the resolution principle. *Journal of the ACM* 12(1), 23–41. https://doi.org/10.1145/321250.321253 — Introduces resolution with unification and proves its refutation completeness.
- Davis, M. & Putnam, H. (1960). A computing procedure for quantification theory. *Journal of the ACM* 7(3), 201–215. https://doi.org/10.1145/321033.321034 — An early procedure for quantified logic whose propositional core is related to resolution.
- Davis, M., Logemann, G. & Loveland, D. (1962). A machine program for theorem-proving. *Communications of the ACM* 5(7), 394–397. https://doi.org/10.1145/368273.368557 — Gives the backtracking alternative to resolution for propositional problems.

### Surveys and textbooks

- de Moura, L. et al. (2015). The Lean theorem prover (system description). In *Automated Deduction — CADE-25*, Lecture Notes in Computer Science, 378–388. https://doi.org/10.1007/978-3-319-21401-6_26 — Describes a modern prover that combines interactive proof with automation.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook account of resolution and first-order inference.
- Kovács, L. & Voronkov, A. (2013). First-order theorem proving and Vampire. In *Computer Aided Verification*, Lecture Notes in Computer Science, 1–35. https://doi.org/10.1007/978-3-642-39799-8_1 — Describes a resolution-based first-order prover and the search strategies that make it efficient.
