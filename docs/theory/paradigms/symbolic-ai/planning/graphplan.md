---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/planning
  - theory/paradigms/symbolic-ai/search
tags:
  - planning
  - planning graph
  - classical planning
aliases:
  - GraphPlan
  - 規劃圖
  - Planning graph
---

# GraphPlan

GraphPlan is a classical planner that builds a layered planning graph of possible facts and actions, with mutual-exclusion information, and then searches that graph backwards for a valid plan. Part of [Automated planning](index.md).

## Overview

Forward search in STRIPS-style planning can be slow, because the number of states grows quickly. GraphPlan avoids enumerating states. It builds a compact graph that over-approximates what could be true at each step, and it uses that graph to prune the search for a plan. Blum and Furst (1997) showed that this approach solved benchmark problems much faster than the planners of the time.

## Key concepts

- **Fact layer**: the set of facts that could be true after \(i\) steps.
- **Action layer**: the set of actions whose preconditions could all hold at step \(i\).
- **Mutual exclusion (mutex)**: a pair of facts or actions that cannot both hold, or both be executed, at the same step. Mutexes are propagated through the graph and make the backward search more efficient.
- **Leveling off**: the point at which the graph no longer changes between layers. At this point neither facts nor mutex relations change. An absent or mutex goal can be rejected; otherwise the extraction termination test also tracks failed goal sets.

## How it works

The algorithm alternates two steps.

1. **Expansion**: starting from the initial facts, add an action layer containing every action whose preconditions are in the current fact layer and not mutually exclusive, and then add the next fact layer from their effects. Mutexes are updated at each layer.
2. **Extraction**: when the goal facts appear in a layer without mutual exclusion, search backwards for a set of actions that achieves them, recursively achieving the preconditions at earlier layers. If extraction fails, expand and retry. Graph leveling off alone does not prove failure when goals are present and pairwise non-mutex; GraphPlan also checks stabilization of failed goal sets (no-goods) at the leveled-off layer.

The first extraction attempt occurs at the earliest layer containing all goals without pairwise mutex; failed extraction requires further expansion. Because each layer may contain several actions executed in parallel, the plan length counts layers and is not the same as the number of actions.

*Illustration.* Suppose one action `move(A,B)` and another `move(B,C)` are available, and the goal is `at(C)` starting from `at(A)`. The first fact layer contains `at(A)`, the next adds `at(B)`, and the third adds `at(C)`. The goal therefore appears after two action layers, and a two-step plan is extracted. This schematic example is not a benchmark result.

### Animated walkthrough: expand fact layers, then extract a plan

<img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-layer-extraction-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-layer-extraction-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-layer-extraction-still.svg" alt="Graphplan expands F0, F1 and F2 fact layers, marks a mutex pair at F1, and traces the supporting actions backward. " style="width:640px;min-width:640px;max-width:none;height:auto" />

The animation builds action and fact layers in order. Only after F₂ is complete does extraction trace support backward from At(C), finishing at F₀. Replay clears the illustrative layers rather than undoing an executed plan.

[GitHub-readable static planning graph](../../../../assets/concept-animations/graphplan-layer-extraction-still.svg)

Start from \(F_0=\{\mathrm{At}(A)\}\). **Move(A,B)** can introduce \(\mathrm{At}(B)\) at \(F_1\), while persistence (no-op) support keeps \(\mathrm{At}(A)\) available as an **alternative possibility**. The two facts are **mutex** at \(F_1\): the move deletes \(\mathrm{At}(A)\), so those supports cannot be selected together. The next expansion introduces \(\mathrm{At}(C)\) through **Move(B,C)** at \(F_2\). A backward trace first supports the goal **At(C)** with **Move(B,C)**, which requires **At(B)** in F1. It then supports **At(B)** with **Move(A,B)**, which requires **At(A)** in F0. In forward execution, the extracted plan is **Move(A,B)** followed by **Move(B,C)**. This two-step explanation deliberately separates *backward support selection* from *forward action order* and keeps each dependency readable on a narrow screen. Dotted lines schematically indicate persistence support; **not every no-op action or mutex edge is drawn**. A planning-graph fact layer is the union of *possibly true* facts, **not a single reachable world state**.

These facts, arrows and timings are **schematic, not measured planner performance**. On MkDocs the **Play/Pause** button (also keyboard accessible) switches to a static explanation; reduced-motion users receive the still by default. Original **CC BY-SA 4.0** figure based on Blum and Furst (1997), already cited below.

### Interactive computation: planning layers and mutex goals

<div class="planning-lab" data-planning-lab="graphplan" data-lang="en">
  <p>If scripts are disabled, the original GitHub static planning graph remains readable above.</p>
</div>

Seek through **F0** (At(A)), **F1** (either At(A) or At(B)), and **F2** (At(A), At(B), or At(C)). These are alternative possible facts, not a conjunction of locations. The experiment derives each fact layer using two grounded actions, **Move(A,B)** and **Move(B,C)**, plus persistence. Select goal **At(C)** to extract Move(A,B) then Move(B,C), or select joint goal **At(A) + At(B)** to see why two individually present facts **cannot** be jointly achieved. Mutex is exact here because the toy world contains **one robot in exactly one location**; the red marker illustrates this location invariant, not a general-purpose Graphplan mutex-propagation implementation. The fact layers are unions of alternative possibilities, **not simultaneously reachable states**. The example and extracted plan are synthetic, not planning-runtime measurements. Keyboard, reduced-motion and mobile scrolling are supported.

### Animated walkthrough: competing needs

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="Mutex between facts p and q propagates to actions A and B requiring them." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-competing-needs-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-competing-needs-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-competing-needs-still.svg" alt="Mutex between facts p and q propagates to actions A and B requiring them." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: competing needs](../../../../assets/concept-animations/graphplan-competing-needs-still.svg)

If A requires p and B requires q, and p and q are mutex at this fact layer, the actions are mutex in the next action layer even if both actions are individually present. The orange marker traces the propagation of the constraint, not a world-state transition. Two other reasons for action mutex are inconsistent effects (one action deletes an add effect of another) and interference (one deletes a precondition of another).

### Animated walkthrough: inconsistent support

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="All four support pairs are mutex at an earlier layer; A2 and B2 become compatible at a later layer, removing the fact mutex." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-inconsistent-support-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg" alt="All four support pairs are mutex at an earlier layer; A2 and B2 become compatible at a later layer, removing the fact mutex." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: inconsistent support](../../../../assets/concept-animations/graphplan-inconsistent-support-still.svg)

A1 and A2 support p; B1 and B2 support q. The cells represent the action-pair mutex relation. At the earlier layer every pair is excluded; hence p and q are mutex by inconsistent support. In the later schematic layer a single compatible pair (A2, B2) suffices to remove this mutex, assuming the two facts are not direct negations. A single action adding both facts is also compatible support. Absence of a pairwise mutex is not proof that an arbitrary larger goal set is reachable: extraction must still find a consistent plan. These matrices illustrate the rule rather than a complete grounded domain.

Both figures are original CC BY-SA 4.0 illustrations based on Blum and Furst (1997), cited below. All examples and timings are schematic, not measured planner performance. On MkDocs use the keyboard-accessible Play/Pause control; reduced-motion users initially see the static preview. Focus or swipe the figure region to scroll horizontally on narrow screens.

### Animated walkthrough: pairwise compatibility is not joint feasibility

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="Three pairs of goals pass separately, but assigning A and B consumes both resources, leaving none for C in the same action layer." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-joint-goals-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-joint-goals-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-joint-goals-still.svg" alt="Three pairs of goals pass separately, but assigning A and B consumes both resources, leaving none for C in the same action layer." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: pairwise versus joint goals](../../../../assets/concept-animations/graphplan-joint-goals-still.svg)

Suppose A, B and C are initially false, and the only actions that add each goal consume one of two initially available resource facts R1 or R2 (each action requires and deletes its chosen resource and adds exactly one goal). There are six grounded achievers. Each pair of goals has two non-mutex support assignments, because its actions can consume distinct resources. Yet supporting all three goals at the first successor fact layer requires three actions and at least two must consume the same resource; these actions interfere. The orange cursor scans the pairs, then the two available slots. The failed extraction at this layer alone is not a general proof of global unsolvability. A failed goal set can be memoized as a no-good at this layer only after all support alternatives have failed, not after the first unsuccessful choice.

### Animated walkthrough: backtracking over support actions

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="Backward support selection tries A1 for p and B1 for q, rejects their mutex combination, and replaces A1 with compatible A2." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-support-backtrack-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-support-backtrack-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-support-backtrack-still.svg" alt="Backward support selection tries A1 for p and B1 for q, rejects their mutex combination, and replaces A1 with compatible A2." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: support backtracking](../../../../assets/concept-animations/graphplan-support-backtrack-still.svg)

For a different schematic extraction step, p has two candidate achievers A1 and A2, while q has B1 only. A1 and B1 are mutex; A2 and B1 are not. When the first choice A1 conflicts with B1, extraction backtracks to A2 and selects the compatible candidate set with B1. Arrows point from goals to their candidate supports (backward search, not forward effects). This only resolves the action-layer choice; the union of their preconditions must still be recursively achieved at the previous fact layer. The green outline indicates a candidate, not a complete valid plan.

These two original CC BY-SA 4.0 figures use synthetic examples based on the backward search described by Blum and Furst (1997), cited below; they are not measured planner performance. Use the existing keyboard-accessible Play/Pause control, or the static preview for reduced motion; focus or swipe the figure region to scroll horizontally.

### Animated walkthrough: layer-specific no-good cache

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="The failed goal set A, B, C at F1 is stored and prunes a repeated F1 query; F3 is a separate cache key and must be searched if otherwise eligible." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-nogood-cache-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-nogood-cache-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-nogood-cache-still.svg" alt="The failed goal set A, B, C at F1 is stored and prunes a repeated F1 query; F3 is a separate cache key and must be searched if otherwise eligible." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: no-good cache](../../../../assets/concept-animations/graphplan-nogood-cache-still.svg)

After exhaustive failure for a set of goals at F1, GraphPlan records the pair (F1, {A, B, C}). A later branch requesting the same set at F1 can backtrack immediately. The same goal set requested at F3 does not match that key: if the ordinary presence and mutex checks pass, search is still required. A cache miss is not a proof of feasibility. This example isolates the exact-key lookup rule; it does not assert that the earlier resource example becomes solvable at F3. Blum and Furst (1997), Section 3.2.1, describe this layer-specific memoization.

### Animated walkthrough: regress a shared precondition

<div class="reviewed-motion-scroll graphplan-mutex-scroll" role="region" tabindex="0" aria-label="Backward arrows select A and B for p and q, then trace their preconditions to a single shared v and distinct u and w at the preceding fact layer." style="max-width:100%;overflow-x:auto;overscroll-behavior-inline:contain">
  <img data-source-asset-urls src="../../../../assets/concept-animations/graphplan-goal-regression-still.svg" data-motion-src="../../../../assets/concept-animations/graphplan-goal-regression-motion.svg" data-still-src="../../../../assets/concept-animations/graphplan-goal-regression-still.svg" alt="Backward arrows select A and B for p and q, then trace their preconditions to a single shared v and distinct u and w at the preceding fact layer." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub static preview: shared precondition regression](../../../../assets/concept-animations/graphplan-goal-regression-still.svg)

Suppose the selected non-mutex actions A and B add p and q, respectively, and require the sets {u, v} and {v, w}. Neither action deletes a precondition or add-effect of the other. The earlier goal set is the union {u, v, w}, not a four-element multiset: both actions require the same proposition v. The animation traces the dependencies backward and highlights the shared fact. It does not show that these three facts are jointly reachable: recursive extraction must establish their conjunction, and failure requires reconsidering the selected action set. See Blum and Furst (1997), Section 3.2.

Both original CC BY-SA 4.0 figures are schematic, not measured planner performance. Use the keyboard-accessible Play/Pause control on MkDocs; reduced-motion users initially see the static preview. Focus or swipe the figure region to scroll horizontally on narrow screens.

## Variants

- **Parallel plans**: the standard GraphPlan finds a plan with the fewest parallel steps, not the fewest actions.
- **Graph-based heuristics**: the same planning graph can give estimates of the distance to the goal for heuristic search, as in relaxed-plan heuristics (Bonet & Geffner, 2001; Hoffmann & Nebel, 2001).
- **Later planning-graph planners** reuse the same idea with improved mutex reasoning and extraction.

## Results and limits

- The planning graph is polynomial in size for a fixed number of layers, which avoids enumerating the full state space.
- Blum and Furst (1997) report that GraphPlan solved benchmark problems much faster than the planners it was compared with.
- The planning graph can still grow large in domains with many objects, and mutex computation is costly.
- Plan optimality in terms of total actions is not guaranteed, because extraction minimises parallel steps.

## Applications

- **Benchmark planning**: GraphPlan was among the first planners to solve many standard benchmark problems quickly, and it set the agenda for later planners.
- **Heuristics for search**: the planning graph supplies distance estimates to search-based planners (Blum & Furst, 1997).
- **Education**: a clear example of how a relaxed view of a problem can drive a practical algorithm.

## Open questions

- The mutex information is only approximate, and better mutex reasoning can improve performance but adds cost.
- Finding good plans in terms of total action cost, not parallel steps, requires different extraction methods.

## References

### Seminal papers

- Blum, A. L. & Furst, M. L. (1997). Fast planning through planning graph analysis. *Artificial Intelligence* 90(1–2), 281–300. https://doi.org/10.1016/S0004-3702(96)00047-1 — Introduces GraphPlan and reports its performance on benchmarks.
- Fikes, R. E. & Nilsson, N. J. (1971). STRIPS: A new approach to the application of theorem proving to problem solving. *Artificial Intelligence* 2(3–4), 189–208. https://doi.org/10.1016/0004-3702(71)90010-5 — The STRIPS problems that GraphPlan solves.
- Bonet, B. & Geffner, H. (2001). Planning as heuristic search. *Artificial Intelligence* 129(1–2), 5–33. https://doi.org/10.1016/S0004-3702(01)00108-4 — Relates graph-based relaxations to heuristics for planning.

### Surveys and textbooks

- Helmert, M. (2006). The Fast Downward planning system. *Journal of Artificial Intelligence Research* 26, 191–246. https://doi.org/10.1613/jair.1705 — Describes heuristics from relaxed problems, which are closely related to the relaxation a planning graph encodes.
- Hoffmann, J. & Nebel, B. (2001). The FF planning system: fast plan generation through heuristic search. *Journal of Artificial Intelligence Research* 14, 253–302. https://doi.org/10.1613/jair.855 — Builds a relaxed planning graph to estimate distances to the goal, the same structure GraphPlan builds.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook introduction to planning graphs and GraphPlan.
