---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/theorem-proving
tags:
  - automated reasoning
  - SAT
  - backtracking
aliases:
  - DPLL
  - DPLL 演算法
  - SAT solving
  - Boolean satisfiability
---

# DPLL

The DPLL procedure decides whether a propositional formula in conjunctive normal form is satisfiable. It searches over truth assignments by backtracking, and it uses unit propagation and pure-literal elimination to prune the search. Part of [Automated theorem proving](index.md).

## Overview

Satisfiability (SAT) is the basic decision problem of propositional logic, and many verification and planning problems reduce to it. A naive search over all assignments takes exponential time in the number of variables. DPLL reduces the search by propagating the consequences of each choice. The procedure is named after Davis, Putnam, Logemann and Loveland, whose papers introduced its ideas in 1960 and 1962.

## Key concepts

- **Conjunctive normal form (CNF)**: a conjunction of clauses, each a disjunction of literals. Each clause is a constraint.
- **Unit clause**: a clause with exactly one unassigned literal and all other literals false. It forces that literal to be true.
- **Unit propagation**: repeatedly assigning forced literals and simplifying the clauses. A conflict, an empty clause, signals that the current assignment fails.
- **Pure literal**: a literal that appears with only one sign in the remaining clauses. It can be set to true without losing satisfiability.

## How it works

At each node of the search, the procedure does three things.

1. Apply unit propagation until there are no unit clauses left, or a conflict is found.
2. Apply the pure-literal rule, if it is used.
3. If all clauses are satisfied, return satisfiable. If a conflict is found, backtrack. Otherwise pick an unassigned variable, assign it true, and recurse. If that fails, assign it false and recurse.

If no branch leads to a solution, the formula is unsatisfiable. The branching variable choice and the backtracking strategy strongly affect performance. Davis, Logemann and Loveland (1962) proposed the splitting rule, and later work added heuristics for variable choice.

### Animated walkthrough: propagate, conflict, backtrack

![DPLL animation: decide A true, propagate B, detect a conflict, backtrack to A false and satisfy the clauses with C true.](../../../../assets/concept-animations/dpll-backtrack-motion.svg)

[Static backtracking outcome for GitHub](../../../../assets/concept-animations/dpll-backtrack-still.svg)

Consider the illustrative CNF \((\neg A\lor B)\land(\neg A\lor\neg B)\land(A\lor C)\). In this trace the **optional pure-literal rule is not applied**. First decide \(A=\mathrm{true}\). The first clause forces \(B=\mathrm{true}\), while the second requires \(B=\mathrm{false}\), so the branch conflicts. DPLL **backtracks and discards B's branch-local assignment**. With \(A=\mathrm{false}\), the first two clauses are satisfied and the third becomes the unit clause \(C\), forcing \(C=\mathrm{true}\). The result is **SAT**; B can remain unassigned. This is a deliberately small logical example, **not a measured solver trace**, and does not depict CDCL learning or backjumping.

On MkDocs, use **Play/Pause** or keyboard activation; GitHub readers can open the static outcome. This original **CC BY-SA 4.0** illustration follows the DPLL splitting and propagation procedure described by Davis, Logemann and Loveland (1962), cited below.

## Variants

- **Conflict-driven clause learning (CDCL)** analyses each conflict, learns a new clause that prevents the same conflict, and backjumps (Marques-Silva & Sakallah, 1999; Moskewicz et al., 2001). Modern SAT solvers are built on it.
- **Restarts** discard the search tree and start again with learned information, which helps against heavy-tailed search times.
- **Watched literals** is a data structure that accelerates unit propagation by monitoring two literals per non-unit clause (Moskewicz et al., 2001).

### Animated walkthrough: two-watched-literal relocation

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-watch-relocation-still.svg" data-still-src="../../../../assets/concept-animations/dpll-watch-relocation-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-watch-relocation-motion.svg" alt="Watches start on A and B; after A becomes false, its watch moves to C. B then becomes false and C is forced true." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static watch relocation preview](../../../../assets/concept-animations/dpll-watch-relocation-still.svg)

For the illustrative clause $A\lor B\lor C$, start with A and B watched. A decision or implication setting A false triggers inspection of this clause. C is not false, so the watch on A moves to C, leaving B watched. When B subsequently becomes false, no other non-false replacement exists and the remaining watched literal C is unassigned: the clause is unit, forcing C true. A false watched literal can remain watched when the other watch is true. The arrows show watch relocation followed by unit propagation, not a change in the clause itself.

In general, when a watched literal becomes false, the solver can skip a clause if its other watch is already true; otherwise it searches for a non-false replacement. If none exists, the other watch determines whether to propagate a unit or report a conflict. Watches avoid revisiting unrelated clauses, not all inspections of their remaining literals. This is the technique described by Moskewicz et al. (2001), cited below.

### Animated walkthrough: conflict learning and backjumping

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg" data-still-src="../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-cdcl-backjump-motion.svg" alt="A at level 1 and B at level 3 imply D; B implies C. C and D conflict; resolving their reasons learns not A or not B, backjumps to level 1 and forces B false." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static conflict analysis preview](../../../../assets/concept-animations/dpll-cdcl-backjump-still.svg)

Consider the clauses $(\neg B\lor C)$, $(\neg A\lor\neg B\lor D)$ and $(\neg C\lor\neg D)$. Decide A true at level 1, an unrelated X true at level 2 (not drawn), and B true at level 3. One possible propagation order enqueues C and D as true before processing their consequences; the last clause then conflicts. The animated markers trace the implication edges and then their causes in reverse.

Resolving the conflicting clause with C's reason gives $\neg B\lor\neg D$. Resolving with D's reason gives $\neg A\lor\neg B$. B is the first unique implication point in this example and the learned clause has exactly one literal at level 3. The solver backjumps to level 1 (discarding X, B, C and D's higher-level assignments); A remains true, so the learned clause is unit and immediately forces B false at level 1. The learned clause is entailed by the original formula, not an arbitrary ban on a decision. Conflict analysis and non-chronological backtracking are described by Marques-Silva and Sakallah (1999), cited below.

Both animations are original **CC BY-SA 4.0** illustrations of hand-constructed logical examples, not solver traces or performance measurements. On MkDocs use Play/Pause (including keyboard activation); reduced-motion mode and GitHub show the complete still. On narrow screens focus the diagram and scroll horizontally.

### Animated walkthrough: propagation queue and trail

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-propagation-queue-still.svg" data-still-src="../../../../assets/concept-animations/dpll-propagation-queue-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-propagation-queue-motion.svg" alt="A true triggers B true, then B triggers C true. The queue head moves through the trail to its end." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static propagation queue preview](../../../../assets/concept-animations/dpll-propagation-queue-still.svg)

For clauses $(\neg A\lor B)$ and $(\neg B\lor C)$, decide A true at level 1. A trail stores assigned literals in order, and a queue head separates processed assignments from pending ones. Processing A checks the clause containing its now-false literal $\neg A$, forcing B true and appending B to the trail. Processing B forces C true; processing C adds nothing. The head reaches the end of the trail: unit propagation has reached a conflict-free fixed point. All three assignments remain on the trail at level 1; advancing the head does not undo them. In a watched-literal implementation only relevant watch lists need processing. A conflict would instead terminate this propagation pass.

### Animated walkthrough: restart with retained learned clause

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-restart-memory-still.svg" data-still-src="../../../../assets/concept-animations/dpll-restart-memory-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-restart-memory-motion.svg" alt="A restart discards the previous positive-level assignments A, B and X, keeps the learned clause not A or not B, and a new decision A forces B false." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static restart preview](../../../../assets/concept-animations/dpll-restart-memory-still.svg)

Reuse the learned clause $\neg A\lor\neg B$ from the conflict analysis above. Suppose the current trail contains A true and B false at level 1, and the unrelated X true at level 2. A full restart backtracks to decision level 0, discarding the positive-level assignments. The root trail is empty in this example because there are no root-level implications. A retained learned clause is not discarded with the trail: choosing A true again forces B false immediately. In practice root-level assignments remain, learned clauses may be removed by separate database-reduction policies, and the next decisions need not repeat the old ones. This is why a restart is not equivalent to forgetting all earlier search information (Moskewicz et al., 2001, below).

These original **CC BY-SA 4.0** animations use schematic logical examples, not measured solver traces. On MkDocs use Play/Pause or keyboard activation; reduced-motion mode and GitHub show the complete still. On narrow screens focus the diagram and scroll horizontally.

### Animated walkthrough: an implied first UIP

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-first-uip-still.svg" data-still-src="../../../../assets/concept-animations/dpll-first-uip-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-first-uip-motion.svg" alt="B at level 3 implies U, which leads to C and D; A also supports C. A cut after U learns not A or not U, then backjumps to level 1." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static first-UIP cut preview](../../../../assets/concept-animations/dpll-first-uip-still.svg)

Consider $(\neg B\lor U)$, $(\neg A\lor\neg U\lor C)$, $(\neg U\lor D)$ and $(\neg C\lor\neg D)$. Decide A true at level 1, an unrelated X at level 2 (not shown), and B true at level 3. B forces U; U together with A forces C, and U forces D. If C and D are enqueued before their consequences are processed, the final clause conflicts. Unlike the preceding example, the first unique implication point (UIP) is an **implied** literal U, not the decision B: all paths from B to the conflict pass through U, and neither C nor D alone has this property.

Resolve the conflict with D's reason to obtain $\neg C\lor\neg U$, then with C's reason to obtain $\neg A\lor\neg U$. The dashed cut separates A and U from the conflict side. There is exactly one current-level literal in the learned clause, so first-UIP analysis stops without resolving U's reason. Backjump to level 1; A remains true, making the learned clause assert U false (which subsequently also forces B false). This is an illustrative conflict analysis, following the conflict-learning framework of Marques-Silva and Sakallah (1999) and Chaff (2001), cited below.

### Animated walkthrough: root-level contradiction

<div class="dpll-source-scroll" role="region" tabindex="0" aria-label="Scrollable SAT teaching diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/dpll-root-conflict-still.svg" data-still-src="../../../../assets/concept-animations/dpll-root-conflict-still.svg" data-motion-src="../../../../assets/concept-animations/dpll-root-conflict-motion.svg" alt="Root units A and not B falsify not A or B. Two resolution steps derive not A and then the empty clause, proving UNSAT." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

[Static root-conflict proof preview](../../../../assets/concept-animations/dpll-root-conflict-still.svg)

For $A\land(\neg A\lor B)\land\neg B$, the original unit clauses force A true and B false at decision level 0. The middle clause is false without any decision. Unlike a conflict above level 0, no alternative decision can remove this contradiction. A complete SAT solver can return UNSAT here.

For an explicit resolution certificate, resolve $(\neg A\lor B)$ with $\neg B$ on B to derive $\neg A$, then resolve with A to derive the empty clause $\square$. The animation shows this small proof, rather than claiming that every solver constructs or emits the same proof trace (see Robinson, 1965, below).

Both illustrations are original **CC BY-SA 4.0** hand-constructed logical examples, not measured solver traces. On MkDocs use Play/Pause or keyboard activation; reduced-motion mode and GitHub show the complete still. On narrow screens focus the diagram and scroll horizontally.

## Results and limits

- The procedure is complete and terminates, since the search tree is finite.
- The worst case is exponential in the number of variables, as expected for an NP-complete problem.
- The gap between worst-case theory and practice is large: modern solvers handle industrial instances with millions of clauses, while random hard instances remain difficult.
- DPLL proves unsatisfiability by exhausting the search, so proofs can be long; proof-producing variants record the resolution steps.

## Applications

- **Hardware and software verification**: checking that circuits and programs satisfy their properties by encoding them in SAT.
- **Planning**: encoding bounded planning problems as SAT instances, so that a solver finds a plan of a given length.
- **Scheduling and configuration**: combinatorial constraints encoded as SAT.

## Open questions

- Why CDCL solvers work so well on structured instances, while failing on random ones, is only partly understood.
- Better variable-selection and learning heuristics can change performance by orders of magnitude, and their design is largely empirical.

## References

### Seminal papers

- Davis, M. & Putnam, H. (1960). A computing procedure for quantification theory. *Journal of the ACM* 7(3), 201–215. https://doi.org/10.1145/321033.321034 — Introduces the resolution-based procedure from which DPLL descends.
- Davis, M., Logemann, G. & Loveland, D. (1962). A machine program for theorem-proving. *Communications of the ACM* 5(7), 394–397. https://doi.org/10.1145/368273.368557 — Gives the backtracking procedure with unit propagation, the DPLL algorithm.
- Marques-Silva, J. P. & Sakallah, K. A. (1999). GRASP: a search algorithm for propositional satisfiability. *IEEE Transactions on Computers* 48(5), 506–521. https://doi.org/10.1109/12.769433 — Introduces conflict-driven clause learning with non-chronological backtracking.
- Moskewicz, M. W., Madigan, C. F., Zhao, Y., Zhang, L. & Malik, S. (2001). Chaff: engineering an efficient SAT solver. In *Proceedings of the 38th Design Automation Conference*, 530–535. https://doi.org/10.1145/378239.379017 — Describes the Chaff solver, which made the two-watched-literal scheme and clause learning efficient in practice.
- Robinson, J. A. (1965). A machine-oriented logic based on the resolution principle. *Journal of the ACM* 12(1), 23–41. https://doi.org/10.1145/321250.321253 — Introduces resolution, the rule on which resolution-based proof traces are built.

### Surveys and textbooks

- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook account of SAT and the DPLL algorithm.
- de Moura, L. et al. (2015). The Lean theorem prover (system description). In *Automated Deduction — CADE-25*, Lecture Notes in Computer Science, 378–388. https://doi.org/10.1007/978-3-319-21401-6_26 — Describes a prover that combines interactive proof with automation.
- Hales, T. et al. (2017). A formal proof of the Kepler conjecture. *Forum of Mathematics, Pi* 5. https://doi.org/10.1017/fmp.2017.1 — A large formal development that relies on mechanised proof checking.
