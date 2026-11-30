---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/planning
  - theory/paradigms/symbolic-ai/search
tags:
  - planning
  - representation
  - classical planning
aliases:
  - STRIPS
  - Stanford Research Institute Problem Solver
  - 史丹福研究院問題求解器
---

# STRIPS

STRIPS is a representation for classical planning in which each action has a precondition list, an add list and a delete list. A state is a set of facts, and an action applies when its preconditions are in the state. Part of [Automated planning](index.md).

## Overview

Before STRIPS, planning systems often depended on theorem proving in logic, which was slow and hard to control. Fikes and Nilsson (1971) represented actions in a restricted form so that planning became a search over sets of facts. The representation was small enough to be efficient and clear enough to be reused, and it became the basis of later modelling languages, including PDDL.

## Key concepts

- **Precondition**: facts that must hold before the action can be applied.
- **Add list**: facts that become true after the action.
- **Delete list**: facts that become false after the action. Facts not mentioned are assumed unchanged, which is the closed-world and frame assumption.
- **Action schema**: an action with variables, instantiated by objects in the problem.

## How it works

Let \(s\) be a state, a set of facts, and let an action \(a\) have precondition \(\mathrm{pre}(a)\), add list \(\mathrm{add}(a)\) and delete list \(\mathrm{del}(a)\). The action is applicable in \(s\) when \(\mathrm{pre}(a)\subseteq s\). Its successor state is

\[
\gamma(s,a) = \left(s\setminus \mathrm{del}(a)\right)\cup \mathrm{add}(a).
\]

A plan is a sequence of applicable actions that leads from the initial state to a state containing the goal facts. A forward planner applies this rule from the initial state, and a backward planner regresses the goal through the actions. Both are usually guided by a heuristic. For example, a robot action that moves it from room 1 to room 2 might have the precondition `At(robot, room1)`, add `At(robot, room2)` and delete `At(robot, room1)`.

### Animated walkthrough: applicability, effects and persistence

<img data-source-asset-urls src="../../../../assets/concept-animations/strips-state-effects-still.svg" data-motion-src="../../../../assets/concept-animations/strips-state-effects-motion.svg" data-still-src="../../../../assets/concept-animations/strips-state-effects-still.svg" alt="STRIPS transition: checking At(A), removing that fact, adding At(B), and preserving the unchanged Charged fact. " style="width:640px;min-width:640px;max-width:none;height:auto" />

BEFORE and AFTER are fixed references. The moving marker and delete/add highlights indicate explanatory steps, not physical intermediate states: a STRIPS action remains one atomic update, and replay is not reverse robot motion.

[GitHub-readable static preview](../../../../assets/concept-animations/strips-state-effects-still.svg)

The schematic state is \(s_0=\{\mathrm{At}(A),\mathrm{Charged}\}\). **Move(A,B)** requires \(\mathrm{At}(A)\), deletes \(\mathrm{At}(A)\), and adds \(\mathrm{At}(B)\), giving \(s_1=\{\mathrm{At}(B),\mathrm{Charged}\}\). The moving marker tracks this state update; **Charged** is unchanged because it appears in neither effect list. The diagram separates *testing the precondition* from *applying the effects*: the add/delete lists are not executed if the precondition fails. The two states and travel path are **invented teaching examples, not a robot trace or benchmark**.

On MkDocs, use the keyboard-accessible **Play/Pause** button; selecting Pause shows the static overview. Readers with reduced-motion settings initially see the still. This is an original **CC BY-SA 4.0** illustration based on the STRIPS transition semantics of Fikes and Nilsson (1971), cited below.

### Interactive computation: preconditions and atomic STRIPS effects

<div class="planning-lab" data-planning-lab="strips" data-lang="en">
  <p>If scripts are disabled, the reviewed static diagram above still explains the transition.</p>
</div>

Toggle **Initial At(A)** to compare an applicable Move(A,B) with a failed precondition; toggle **Initial Charged** to inspect frame persistence. **Previous/Next, Play/Pause, seek, playback speed, and Reset** reveal precondition checking and the delete/add effect preview. The actual successor is computed only at the final step from $s'=(s\setminus\{\mathrm{At}(A)\})\cup\{\mathrm{At}(B)\}$ when At(A) is present. **STRIPS effects are atomic**: the intermediate deletion/addition highlighting is instructional sequencing, not a pair of physical intermediate world states. When the precondition fails, the action is not applied and the original state is left unchanged. All facts are constructed; no planning benchmark or robot execution is measured. Native keyboard controls, reduced-motion settings and focusable horizontal scrolling are supported.

### Animated walkthrough: delete relaxation

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="The original task needs Deliver and Return to reach At A and Delivered, while ignoring delete effects preserves At A after Deliver, making one action sufficient." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-delete-relaxation-still.svg" data-motion-src="../../../../assets/concept-animations/strips-delete-relaxation-motion.svg" data-still-src="../../../../assets/concept-animations/strips-delete-relaxation-still.svg" alt="The original task needs Deliver and Return to reach At A and Delivered, while ignoring delete effects preserves At A after Deliver, making one action sufficient." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: delete relaxation](../../../../assets/concept-animations/strips-delete-relaxation-still.svg)

Consider a unit-cost task with initial state $\{\mathrm{At}(A)\}$ and goal $\{\mathrm{At}(A),\mathrm{Delivered}\}$. Deliver requires At(A), adds At(B) and Delivered, and deletes At(A). Return requires At(B), adds At(A), and deletes At(B). The original task needs Deliver followed by Return (cost 2). In the **delete relaxation**, both delete lists are empty but preconditions and add lists are unchanged. Deliver now retains At(A) and reaches the goal in one action (cost 1). The relaxed state can contain both locations; it is not a possible physical state of this robot.

For positive-precondition STRIPS and nonnegative unchanged action costs, every original plan remains applicable and achieves the goal in the relaxation, so its optimal cost $h^+$ is a lower bound on the true optimal cost. Computing $h^+$ exactly can still be hard; a cost from an arbitrary nonoptimal relaxed plan is not necessarily admissible (Bonet & Geffner, 2001, Sections 3–4, cited below).

### Animated walkthrough: goal regression and action filtering

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="Move adds At B and preserves Power, FastMove deletes Power, and Wait adds no goal. The accepted Move regresses the goal to At A and Power." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-regression-filter-still.svg" data-motion-src="../../../../assets/concept-animations/strips-regression-filter-motion.svg" data-still-src="../../../../assets/concept-animations/strips-regression-filter-still.svg" alt="Move adds At B and preserves Power, FastMove deletes Power, and Wait adds no goal. The accepted Move regresses the goal to At A and Power." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: regression filtering](../../../../assets/concept-animations/strips-regression-filter-still.svg)

For positive goals $G$ and disjoint add/delete lists, a useful regression candidate adds at least one goal, $\mathrm{add}(a)\cap G\ne\varnothing$, and does not delete any goal, $\mathrm{del}(a)\cap G=\varnothing$. Its regressed goal is

$
G'=(G\setminus\mathrm{add}(a))\cup\mathrm{pre}(a).
$

For $G=\{\mathrm{At}(B),\mathrm{Power}\}$, Move requires At(A), adds At(B), deletes At(A), and preserves Power; it yields $G'=\{\mathrm{At}(A),\mathrm{Power}\}$. FastMove also adds At(B) but deletes Power (and At(A)); it cannot be the final action for this goal. Wait adds no goal and is irrelevant as a regression candidate. This is a local action filter, not proof that the regressed goal is reachable from the initial state; search must continue.

Both figures are original **CC BY-SA 4.0** illustrations. The tasks, costs and timings are constructed teaching examples, not measured planner or robot performance. On MkDocs use the keyboard-accessible **Play/Pause** control; reduced-motion users initially see the static preview. Focus the figure region or swipe horizontally to keep the native-width labels readable on a narrow screen.

### Animated walkthrough: relaxed fact-cost propagation

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="A direct action costs 5; Prep and Finish cost 1 and 2, so the minimum candidate cost for G is 3." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg" data-motion-src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-motion.svg" data-still-src="../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg" alt="A direct action costs 5; Prep and Finish cost 1 and 2, so the minimum candidate cost for G is 3." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview](../../../../assets/concept-animations/strips-relaxed-cost-propagation-still.svg)

For a delete-free task with nonnegative action costs, initialize the cost of facts in the current state to zero and all others to infinity. For each achiever \(a\) of fact \(p\), propagate \(c(a)+H(\mathrm{pre}(a))\) and retain the minimum candidate cost. Repeat cost improvements until stable. In the diagram S is initially true; Direct achieves G from S at cost 5, Prep achieves P from S at cost 1, and Finish achieves G from P at cost 2. The marker traces candidate evaluation (fixed node labels are reference costs): the direct candidate is 5, and the alternative reduces it to 3. This is a constructed example, not a planner trace.

### Animated walkthrough: max versus additive heuristics

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="One shared preparation reaches P at cost 1; Q and R each cost 2 individually. Max is 2, sum is 4 and the optimal relaxed plan costs 3." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg" data-motion-src="../../../../assets/concept-animations/strips-heuristic-shared-cost-motion.svg" data-still-src="../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg" alt="One shared preparation reaches P at cost 1; Q and R each cost 2 individually. Max is 2, sum is 4 and the optimal relaxed plan costs 3." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview](../../../../assets/concept-animations/strips-heuristic-shared-cost-still.svg)

Bonet and Geffner (2001, Section 4, cited below) describe the max and additive aggregations. For a set of facts \(C\), use \(H_{\max}(C)=\max_{p\in C}d_{\max}(p)\) or \(H_{\mathrm{add}}(C)=\sum_{p\in C}d_{\mathrm{add}}(p)\), with empty-set cost zero. Each fact estimate \(d\) uses the corresponding aggregation for action preconditions and minimizes over achievers as above.

In this unit-cost example S is initially true, Prep adds P, and two separate actions require P and add Q and R respectively. All delete lists are empty. Each individual goal costs 2, but the optimal joint relaxed plan uses Prep once and both goal actions, costing 3. Thus \(h_{\max}=2\), \(h_{\mathrm{add}}=4\), and \(h^+=3\). The additive estimate double-counts the shared preparation, so it is not generally admissible. The max estimate is admissible under the positive-precondition, nonnegative-cost assumptions but can ignore the cost of additional goals.

Both original CC BY-SA 4.0 illustrations use synthetic costs and timings, not measured performance. Use the keyboard-accessible Play/Pause control on MkDocs; reduced-motion users initially see the static summary. Focus or swipe the figure region on narrow screens.

### Animated walkthrough: FF relaxed-plan extraction

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="Backward extraction selects Make Q and Make R for the two goals, merges their common prerequisite P and selects Prep once, yielding three actions." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg" data-motion-src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-motion.svg" data-still-src="../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg" alt="Backward extraction selects Make Q and Make R for the two goals, merges their common prerequisite P and selects Prep once, yielding three actions." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: relaxed-plan extraction](../../../../assets/concept-animations/strips-ff-relaxed-extraction-still.svg)

In the same unit-cost task, the relaxed planning graph first reaches P at fact layer F1 and Q and R at F2. Extract a plan backwards: select Make Q and Make R at A1, merge their prerequisites into the single subgoal P at F1, and select Prep at A0 (its prerequisite S is already true at F0, omitted from the figure). Arrows show extraction, not execution. Executing Prep before both goal actions reaches the relaxed goal. The FF estimate counts the extracted non-persistence action occurrences, so $h_{FF}=3$ here. It need not equal the optimal relaxed cost in general, and is not generally admissible.[^ff-planning]

### Animated walkthrough: helpful action filtering

<div class="reviewed-motion-scroll strips-search-scroll" role="region" tabindex="0" aria-label="Prep A and Prep B are applicable and add P; Inspect is applicable but adds X; Finish is not applicable. Two of the three applicable actions are helpful." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg" data-motion-src="../../../../assets/concept-animations/strips-ff-helpful-actions-motion.svg" data-still-src="../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg" alt="Prep A and Prep B are applicable and add P; Inspect is applicable but adds X; Finish is not applicable. Two of the three applicable actions are helpful." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: helpful action filtering](../../../../assets/concept-animations/strips-ff-helpful-actions-still.svg)

In a second task with initial fact S and goal G, Prep A and Prep B each require S and add P; Inspect requires S and adds X; Finish requires P and adds G. Suppose extraction selects Prep A and Finish, so the first-layer subgoal set is $G_1=\{P\}$. FF marks any applicable action whose add list intersects $G_1$ as helpful, not merely the selected action. Both preparations qualify; Inspect does not, and Finish cannot yet be applied. Helpful-action pruning can discard necessary real-world alternatives in other tasks; FF disables it during the fallback best-first search.[^ff-planning]

Both figures are original CC BY-SA 4.0 illustrations with invented facts and timings, not planner benchmarks. On MkDocs use keyboard-accessible Play/Pause; reduced-motion users initially see the still. Focus or swipe the figure region on narrow screens.

## Variants

- **Propositional STRIPS** uses ground facts only. It is the simplest form.
- **ADL** (Action Description Language) allows conditional effects and quantified preconditions, and it is more expressive than STRIPS.
- **PDDL** extends the STRIPS idea with typed objects, numeric fluents and durative actions, and it is used in planning competitions. Later planning languages keep the same action model with richer features.

## Results and limits

- The representation is simple to read and to implement, and it supports general-purpose heuristics derived from relaxed versions of the problem (Bonet & Geffner, 2001).
- The closed-world assumption means that every fact not in the state is false, which fits some domains but not those with incomplete knowledge.
- Negative preconditions and conditional effects are not part of basic STRIPS, so some domains need extensions.
- Propositional STRIPS planning is PSPACE-complete (Bylander, 1994), and the search cost depends on the heuristic used.

## Applications

- **Robot task planning**: Shakey, the robot for which STRIPS was developed, planned sequences of movements and pushes between rooms.
- **Planning benchmarks**: most planning competitions use PDDL, which descends from STRIPS, and planners such as Fast Downward solve these benchmarks with heuristic search (Helmert, 2006).
- **Teaching**: a standard first representation for planning in AI courses.

## Open questions

- Extending STRIPS to uncertainty, numbers and time keeps the representation tractable only in some cases.
- Automatically learning action models from observations, so that the representation does not have to be written by hand, is still hard to do reliably.

[^ff-planning]: Hoffmann & Nebel (2001), §§4, 6.1. https://arxiv.org/abs/1106.0675 — Section 4 explains relaxed plan extraction; Section 6.1 defines helpful actions.

## References

### Seminal papers

- Hoffmann, J. & Nebel, B. (2001). The FF planning system: Fast plan generation through heuristic search. *Journal of Artificial Intelligence Research* 14, 253–302. https://arxiv.org/abs/1106.0675 — Describes relaxed-plan extraction and helpful-action pruning (Sections 4 and 6.1).

- Fikes, R. E. & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. *Artificial Intelligence* 2(3–4), 189–208. https://doi.org/10.1016/0004-3702(71)90010-5 — Introduces the STRIPS representation and its planner.
- Bonet, B. & Geffner, H. (2001). Planning as heuristic search. *Artificial Intelligence* 129(1–2), 5–33. https://doi.org/10.1016/S0004-3702(01)00108-4 — Shows how heuristics for STRIPS-style problems can be computed from relaxed problems.
- Blum, A. L. & Furst, M. L. (1997). Fast planning through planning graph analysis. *Artificial Intelligence* 90(1–2), 281–300. https://doi.org/10.1016/S0004-3702(96)00047-1 — Plans for STRIPS-style problems with a planning graph, as an alternative to forward search.
- Bylander, T. (1994). The computational complexity of propositional STRIPS planning. *Artificial Intelligence* 69, 165–204. https://doi.org/10.1016/0004-3702(94)90081-7 — Proves that propositional STRIPS planning is PSPACE-complete, so plan existence is hard in general.

### Surveys and textbooks

- Helmert, M. (2006). The Fast Downward planning system. *Journal of Artificial Intelligence Research* 26, 191–246. https://doi.org/10.1613/jair.1705 — Planner for STRIPS-style and PDDL problems, built on heuristic search.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook account of STRIPS actions and the planning problem.
- Kaelbling, L. P., Littman, M. L. & Cassandra, A. R. (1998). Planning and acting in partially observable stochastic domains. *Artificial Intelligence* 101(1–2), 99–134. https://doi.org/10.1016/S0004-3702(98)00023-X — Shows what changes when STRIPS-style actions must be planned under partial observability.
