---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/planning
tags:
  - planning
  - hierarchical planning
  - task decomposition
aliases:
  - HTN
  - Hierarchical task network
  - Hierarchical task network planning
  - 階層任務網路
  - 分層任務網路
---

# Hierarchical Task Network Planning

Hierarchical task network (HTN) planning finds a plan by repeatedly decomposing high-level tasks into subtasks, using domain-specific methods, until only primitive actions remain. Part of [Automated planning](index.md).

## Overview

Classical planners such as those in [STRIPS](strips.md) search over states using only primitive actions. HTN planners add knowledge about how a task is usually done. A domain expert writes methods, which are recipes for achieving a task, and the planner expands them. The approach is common in practical systems because the recipes make the search much smaller. Georgievski and Aiello (2015) compare HTN formalisms and planners. Ghallab et al. (2004) give a standard formulation.

## Key concepts

- **Primitive task**: an action that can be executed directly, with preconditions and effects as in STRIPS.
- **Compound task**: a task that is not executable directly and must be decomposed by a method.
- **Method**: a rule that replaces a compound task with subtasks, under stated conditions.
- **Task network**: a set of tasks with ordering constraints that every plan must respect.

## How it works

In a totally ordered forward-state HTN planner, the first pending task determines the next operation. If it is compound, choose an applicable method in the current hypothetical state and replace that task with its ordered subtasks. If it is primitive, check its preconditions, apply its effects to the hypothetical state, append the action to the tentative plan and remove the task. Continue until no tasks remain. If a branch fails, restore its choice point and try another applicable alternative. Method selection and primitive state transitions are therefore interleaved, not two separate phases.

As a schematic example, a task "transport a package from A to C" could have one method that drives directly, with subtasks load, drive from A to C and unload. A second method, used when the direct route is closed, could split the task into a transport from A to B and a transport from B to C. The planner picks whichever method applies.

SHOP2 plans actions in the order in which they will be executed, but its task networks may be partially ordered (Nau et al., 2003, sections 3.1.3 and 3.2). In a partial order, choose a task with no remaining predecessor. For example, Pack and Label may occur in either order if both must precede Dispatch: Pack → Label → Dispatch and Label → Pack → Dispatch satisfy those ordering constraints. Each action's state preconditions must still be checked; precedence alone does not guarantee executability or imply parallel execution.

### Animated walkthrough: ordered task refinement

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="Ordered task refinement: horizontally scrollable diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-ordered-decomposition-still.svg" data-motion-src="../../../../assets/concept-animations/htn-ordered-decomposition-motion.svg" data-still-src="../../../../assets/concept-animations/htn-ordered-decomposition-still.svg" alt="Deliver expands into Load, Travel and Unload; Travel expands into Drive AB and Drive BC, retaining the primitive tasks and their order." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../../assets/concept-animations/htn-ordered-decomposition-still.svg)

The blue trace follows the two compound-task replacements: **Deliver** becomes the ordered list Load, Travel, Unload, then **Travel** becomes Drive AB, Drive BC. Green boxes are primitive tasks, and dashed connectors show primitive tasks retained across the two representations. The resulting sequence is Load → Drive AB → Drive BC → Unload. In a totally ordered, SHOP2-style special case, the planner processes primitive actions in plan order and updates the hypothetical state before checking subsequent method or action conditions. This diagram shows the decomposition structure, not a claim that all method conditions are checked before any primitive action. A method specifies permitted refinements; it is not itself an executable action. For a concrete state-dependent variant of the illustration, suppose the Travel method requires the package to be loaded. Its guard is false initially at A, becomes true after simulating Load, and is checked when Travel reaches the front of the pending tasks. Rejecting Travel before simulating Load would incorrectly prune the valid refinement.

### Animated walkthrough: state-dependent method guard

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="State-dependent method guard: horizontally scrollable diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-state-dependent-guard-still.svg" data-motion-src="../../../../assets/concept-animations/htn-state-dependent-guard-motion.svg" data-still-src="../../../../assets/concept-animations/htn-state-dependent-guard-still.svg" alt="The package starts outside the truck, so Travel's loaded-cargo guard is false. Load changes the hypothetical state, the guard becomes true, and Travel refines into Drive AB followed by Drive BC." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../../assets/concept-animations/htn-state-dependent-guard-still.svg)

Follow the trace from the counterfactual early guard check to Load's state update and then the applicable method. Travel is a compound task, not an additional primitive action in the returned plan. The false guard is shown for comparison: an ordered planner does not actually attempt Travel before processing the preceding Load.

### Animated walkthrough: partial-order linearizations

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="Partial-order linearizations: horizontally scrollable diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-partial-order-still.svg" data-motion-src="../../../../assets/concept-animations/htn-partial-order-motion.svg" data-still-src="../../../../assets/concept-animations/htn-partial-order-still.svg" alt="Pack and Label each precede Dispatch, with no precedence constraint between Pack and Label. Two sequential orders are traced in turn." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../../assets/concept-animations/htn-partial-order-still.svg)

The two incoming arrows are independent precedence constraints, not alternative branches. The first two tasks are both initially eligible by precedence; Dispatch is eligible only after both. Follow the two alternative linearizations below the graph. These are candidate sequential schedules, not a claim that every state precondition holds.

### Animated walkthrough: method backtracking and state restoration

<div class="reviewed-motion-scroll htn-motion-scroll" role="region" tabindex="0" aria-label="Method backtracking: horizontally scrollable diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/htn-method-backtrack-still.svg" data-motion-src="../../../../assets/concept-animations/htn-method-backtrack-motion.svg" data-still-src="../../../../assets/concept-animations/htn-method-backtrack-still.svg" alt="A tentative load is followed by a blocked direct route; rollback restores the empty truck at A before the alternative detour method delivers the package at C." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../../assets/concept-animations/htn-method-backtrack-still.svg)

Assume the truck and package start at A; roads AB and BC are open, AC is closed. The first method M1, whose guard does not test AC, proposes Load, Drive AC, Unload. Load succeeds in the hypothetical state, but Drive AC fails its precondition. The orange trace restores the checkpoint (truck and package at A, truck empty) and discards the tentative plan prefix. Method M2 then succeeds with Load, Drive AB, Drive BC, Unload. The middle green box groups the three pre-unloading actions for readability. Without restoring the hypothetical state, the second Load could fail incorrectly because the package is already marked as loaded. This is **search backtracking**, not physical unloading or reversing an executed robot action.

All four animations are original **CC BY-SA 4.0** teaching illustrations based on ordered HTN planning in Nau et al. (2003), already cited below. All states and routes are schematic, not measured planner performance. On MkDocs, the keyboard-accessible **Play/Pause** control switches between the motion and the complete static explanation; reduced-motion readers receive the static version initially. On narrow screens, swipe within each figure or focus its region and use the Left/Right arrow keys; the playback button remains visible while panning.

## Key methods

- [STRIPS](strips.md): the primitive action model that HTN planners build on. HTN planning does not replace it.
- [GraphPlan](graphplan.md): classical planning without decomposition, a useful contrast for how much knowledge the methods supply.

## Results and limits

- Methods encode domain knowledge, so planning can be fast on problems that match the decomposition. The cost is that the knowledge must be written and maintained (Nau et al., 2003).
- A method that is incomplete or wrong can make the planner miss solutions. Completeness depends on the method library.
- HTN formalisms differ in expressivity and computational complexity. Georgievski and Aiello (2015) compare these trade-offs, which depend on the formalism chosen.

## Applications

- **Logistics and transport**, where standard procedures for moving goods can be written as methods.
- **Game AI and robotics**, where task recipes such as "clear the room" are natural.
- **Business and industrial workflows**, where planning follows documented procedures.

## Connections

- [Automated planning](index.md) gives the wider context, including classical and uncertain planning.
- [Search algorithms](../search/index.md): HTN planners search over ways to decompose tasks.
- [Reinforcement learning](../../reinforcement-learning/index.md) shares the idea of decomposing a long task into sub-tasks, through hierarchical methods.

## Open questions

- Writing good methods is labour-intensive. Learning methods from plan traces is an active but difficult problem.
- Combining HTN decomposition with learned models and with acting in real environments remains a research question (Ghallab et al., 2016).

## References

### Seminal papers

- Nau, D. S., Au, T.-C., Ilghami, O., Kuter, U., Murdock, J. W., Wu, D. & Yaman, F. (2003). SHOP2: an HTN planning system. *Journal of Artificial Intelligence Research* 20, 379–404. https://doi.org/10.1613/jair.1141 — Describes SHOP2, an ordered HTN planner that decomposes tasks in plan order.
- Ghallab, M., Nau, D. & Traverso, P. (2004). Hierarchical task network planning. In *Automated Planning: Theory and Practice*, 229–261. https://doi.org/10.1016/b978-155860856-6/50017-x — Standard chapter on the formal definition of HTN planning.

### Surveys and textbooks

- Georgievski, I. & Aiello, M. (2015). HTN planning: overview, comparison, and beyond. *Artificial Intelligence* 222, 124–156. https://doi.org/10.1016/j.artint.2015.02.002 — Overview and comparison of HTN formalisms and planners.
- Ghallab, M., Nau, D. & Traverso, P. (2016). *Automated Planning and Acting*. Cambridge University Press. https://doi.org/10.1017/CBO9781139583923 — Textbook covering HTN planning together with acting and execution.
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson. http://aima.cs.berkeley.edu/ — Textbook background on planning and task decomposition.
