---
related:
- brain-mind/memory-learning
- engineering/mlops
---

# Continual Learning

## Idea

Learn from a **sequence of tasks or a non-stationary stream** while keeping what was learned before. Also called lifelong or incremental learning. Standard neural networks suffer **catastrophic forgetting** (McCloskey & Cohen, 1989): training on task B overwrites the weights that solved task A.

## The stability–plasticity dilemma

A learner must be **plastic** enough to acquire new knowledge yet **stable** enough not to lose old knowledge. Brains manage this remarkably well; artificial networks do not by default.

## Scenarios

| Scenario | At test time the model must… |
|---|---|
| Task-incremental | Solve each task, with the task identity given |
| Domain-incremental | Solve the same task under changing input distributions |
| Class-incremental | Distinguish all classes seen so far, without task identity (hardest) |

(van de Ven, Tuytelaars & Tolias, 2022)

### Task identity changes the candidate set

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-task-mask-still.svg" data-motion-src="../../../assets/concept-animations/continual-task-mask-motion.svg" data-still-src="../../../assets/concept-animations/continual-task-mask-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Fixed logits A=2, B=3, C=4, D=1. With a known task containing A and B, B is predicted; when all four classes compete, C is predicted although the true class is B.">
</div>

In a disjoint-class example, the two tasks contain classes {A, B} and {C, D}. The same four logits (2, 3, 4, 1) are evaluated for a query whose true class is B. Given the first task's identity, a task-incremental evaluator may restrict the argmax to A and B, yielding B. A class-incremental evaluator cannot use the true task identity to select that subset; all four seen classes compete, yielding C. The grey bars marked × are excluded, not zero-valued logits. Follow the reveal of the other candidates and the resulting prediction. This is a fixed-score illustration, not a claim that separately trained task- and class-incremental models have identical scores. Domain-incremental learning instead retains the same prediction problem across changing input distributions.[^continual-scenarios]

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-task-mask-still.svg).*

### Evaluate earlier tasks after each training stage

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-accuracy-matrix-still.svg" data-motion-src="../../../assets/concept-animations/continual-accuracy-matrix-motion.svg" data-still-src="../../../assets/concept-animations/continual-accuracy-matrix-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Accuracy matrix: after A, 90%; after B, 80% and 85%; after C, 70%, 90% and 80%. Final average 80%, backward transfer minus 7.5 percentage points.">
</div>

Let $R_{i,j}$ be the test accuracy on task $j$ after training on task $i$. Following Lopez-Paz and Ranzato's average accuracy and backward transfer definitions:[^continual-gem]

$$
\mathrm{ACC}=\frac{1}{T}\sum_{j=1}^{T}R_{T,j},\qquad
\mathrm{BWT}=\frac{1}{T-1}\sum_{j=1}^{T-1}(R_{T,j}-R_{j,j}),\quad T>1.
$$

The animation reveals successive evaluation checkpoints. After A, its accuracy is 90%; after B, the A/B scores are 80% and 85%; after C, the A/B/C scores are 70%, 90% and 80%. The final task-macro average is 80%. Compared with the diagonal entries, A loses 20 percentage points and B gains 5, so BWT is −7.5 percentage points. Positive transfer on one task can partially offset forgetting on another. BWT is relative to the immediately post-training diagonal, not the best historical accuracy. Dashes mean unmeasured future tasks, not zero accuracy; this partial matrix cannot estimate forward transfer. Keep the evaluation protocol and held-out test sets fixed across checkpoints.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-accuracy-matrix-still.svg).*

See [evaluation and scenarios](evaluation-and-scenarios/index.md) for forward transfer and historical-peak forgetting, which use different reference checkpoints.

## Method families

| Family | Idea | Examples |
|---|---|---|
| Regularisation | Penalise changes to weights important for old tasks | EWC (Kirkpatrick et al., 2017), [Synaptic Intelligence](regularisation-based/synaptic-intelligence.md), MAS |
| Replay (rehearsal) | Mix stored or generated old examples with new data | Experience replay, iCaRL, generative replay, [dark experience replay](replay-and-memory/der.md) |
| Parameter isolation / architectural | Dedicate different parameters to different tasks | [Progressive networks](architecture-based/progressive-networks.md), [PackNet](architecture-based/packnet.md), [DEN](architecture-based/dynamically-expandable-networks.md), adapters/LoRA per task |
| Knowledge distillation | Keep new model's outputs close to old model's | [LwF (Learning without Forgetting)](regularisation-based/lwf.md) |
| Pre-trained models + prompts | Freeze a strong backbone; learn small prompts or heads | L2P, CODA-Prompt |

**Elastic Weight Consolidation** adds a quadratic penalty weighted by the Fisher information \(F_i\):

\[
L(\theta) = L_B(\theta) + \sum_i \frac{\lambda}{2} F_i\,(\theta_i - \theta^*_{A,i})^2
\]

— explicitly inspired by synaptic consolidation in the brain.

### Gradient constraints versus gradient mixing

In [replay and memory](replay-and-memory/index.md), earlier examples can supply either a constraint on the update or a term in the training objective.

#### GEM: project a conflicting gradient

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-gem-projection-still.svg" data-motion-src="../../../assets/concept-animations/continual-gem-projection-motion.svg" data-still-src="../../../assets/concept-animations/continual-gem-projection-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="The old memory gradient is (1, 0). The current gradient (-2, 1) moves horizontally to (0, 1), the nearest point in the feasible right half-plane. Its inner product with the old gradient changes from -2 to 0.">
</div>

Let $g$ be the gradient of the current loss and $m$ the gradient of a previous task's memory loss at the same parameters. Under a proposed descent update $\theta'=\theta-\eta v$, the first-order change in memory loss is $-\eta m^\top v$. The idealised single-constraint GEM projection is the closest vector to $g$ subject to $m^\top v\geq 0$.[^continual-gem]

$$
\tilde g=g-\frac{\min(0,m^\top g)}{\|m\|^2}m,\quad m\ne 0.
$$

Here $g=(-2,1)$ and $m=(1,0)$, so the dot product is −2 and the nearest feasible vector is $(0,1)$. The moving endpoint visualises the geometric projection, not a sequence of optimiser updates; the final dot product is zero. With more old tasks, GEM constrains each memory gradient simultaneously rather than projecting once onto their mean. The condition is a first-order statement about stored examples, not a guarantee that finite steps or held-out task accuracy cannot worsen.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-gem-projection-still.svg).*

#### Experience replay: changing the gradient mixture

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-replay-mixture-still.svg" data-motion-src="../../../assets/concept-animations/continual-replay-mixture-motion.svg" data-still-src="../../../assets/concept-animations/continual-replay-mixture-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A bar changes the weight on memory from zero to one while a point moves along the combined gradient from minus two to plus one; the zero crossing is at two thirds.">
</div>

Experience replay can train jointly on current examples and stored examples.[^continual-tiny-replay] To isolate the effect of loss weighting, hold the model parameters fixed and let $r$ denote the coefficient of the mean memory loss:

$$
L_r=(1-r)L_{\mathrm{new}}+rL_{\mathrm{mem}},\qquad
g_r=(1-r)g_{\mathrm{new}}+rg_{\mathrm{mem}}.
$$

In the constructed scalar example $g_{\mathrm{new}}=-2$ and $g_{\mathrm{mem}}=1$, so $g_r=-2+3r$. The marker sweeps $r$ from 0 to 1; the upper bar shows the two coefficients, not a literal count of examples. The mixture crosses zero at $r=2/3$. Under a descent step, the sign of the first-order change of the old loss is the opposite of the sign of $g_r$ in this example. At the crossing, the two gradients cancel. This is not a training trajectory or an optimal replay ratio; an actual minibatch has sampling noise, and the effective weights depend on the reduction and loss scaling. Unlike GEM, a fixed mixture does not impose a separate nonnegative inner-product constraint for every old task.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-replay-mixture-still.svg).*

#### A-GEM: one pooled constraint versus per-task constraints

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-agem-constraints-still.svg" data-motion-src="../../../assets/concept-animations/continual-agem-constraints-motion.svg" data-still-src="../../../assets/concept-animations/continual-agem-constraints-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Two gradient-space panels show the same current vector (1, -2). GEM projects to (1, 0), satisfying both constraints. A-GEM projects to (1.5, -1.5), satisfying the pooled constraint but violating constraint 2.">
</div>

A-GEM replaces GEM's per-task gradient constraints with one reference gradient computed on a randomly sampled batch of pooled memory examples.[^continual-agem] At a fixed parameter position, take two old memory gradients $m_1=(1,0)$ and $m_2=(0,1)$ and current gradient $g=(1,-2)$. The left panel's shaded region is $v_1\geq 0,\ v_2\geq 0$, whose nearest point to $g$ is $(1,0)$. For the right panel, construct a reference batch with equal contributions from both tasks, so $m=(m_1+m_2)/2=(0.5,0.5)$ and the pooled feasible region is $v_1+v_2\geq 0$. The single-constraint projection above gives $(1.5,-1.5)$. Its pooled inner product is zero but $m_2^\top v=-1.5$. Thus the first-order change of the second memory loss under descent is $+1.5\eta$ even though the pooled first-order change is zero. The moving endpoints are geometric projections, not parameter trajectories. A real A-GEM batch need not weight tasks equally; neither constraint is a finite-step or held-out accuracy guarantee.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-agem-constraints-still.svg).*

#### Reservoir sampling: bounded memory in a stream

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/continual-reservoir-sampling-still.svg" data-motion-src="../../../assets/concept-animations/continual-reservoir-sampling-motion.svg" data-still-src="../../../assets/concept-animations/continual-reservoir-sampling-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A capacity-three buffer starts with items 1, 2, 3. Draws 2, 5, 1 for arrivals 4, 5, 6 replace slot 2, skip, and replace slot 1, respectively. Each processed item has inclusion probability 3/t after t arrivals.">
</div>

Reservoir sampling maintains a uniform subset of a stream without knowing its final length.[^continual-reservoir] For capacity $K$, store the first $K$ arrivals. At arrival $t>K$, draw an integer $j$ uniformly from $1,\ldots,t$; replace slot $j$ with item $t$ if $j\leq K$, otherwise discard the arriving item. In the constructed path, $K=3$: arrival 4 draws 2, replacing item 2; arrival 5 draws 5 and is skipped; arrival 6 draws 1, replacing item 1. The animation reveals the draw and the old slot before committing a replacement. The small numbers at left are slot indices, the larger numbers are arrival identities.

At every completed step $t\geq K$, each processed item has marginal inclusion probability $K/t$. The new item enters with probability $K/t$; an older item that was included at $t-1$ survives the next draw with conditional probability $1-1/t$, giving $(K/(t-1))(1-1/t)=K/t$. This is a distribution over random draws, not the empirical frequency of the fixed animated path, and uniformity over items does not guarantee equal representation of classes or tasks.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/continual-reservoir-sampling-still.svg).*

### iCaRL: bounded exemplars and distillation

#### Keep the prefix when new classes arrive

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-exemplar-budget-still.svg" data-motion-src="../../../assets/concept-animations/icarl-exemplar-budget-motion.svg" data-still-src="../../../assets/concept-animations/icarl-exemplar-budget-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="A fixed capacity of 12 holds six exemplars for each of A and B. Remove ranks six and five from each class, then fill four positions for C. The total changes from 12 to 8 and returns to 12.">
</div>

iCaRL maintains a prioritised list of exemplar images for each observed class, rather than an unordered reservoir. With a total budget $K$ and $t$ classes, a conservative integer allocation is $m=\lfloor K/t\rfloor$ per class. Herding selects each new exemplar to approximate the full class mean in feature space using the accumulated prefix; when the budget shrinks, Algorithm 5 keeps the first $m$ examples without needing the discarded original dataset.[^continual-icarl]

In the animation $K=12$: A and B initially keep six images each. When C arrives, remove ranks 6 and 5 of both old classes, leaving eight images, then add four prioritised C exemplars one at a time. The three panels are successive views of the same memory, not three simultaneous buffers. The animation separates bookkeeping from the representation update; in iCaRL Algorithm 2, the representation is updated before reducing old lists and constructing new ones. Ranks represent selection order, not confidence scores. If $K$ is not divisible by $t$, flooring can leave unused capacity; the illustration assumes at least one exemplar per class. Prefix retention does not guarantee unchanged prototypes or accuracy after the feature extractor changes.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/icarl-exemplar-budget-still.svg).*

#### Distil old scores, supervise new classes

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-distillation-targets-still.svg" data-motion-src="../../../assets/concept-animations/icarl-distillation-targets-motion.svg" data-still-src="../../../assets/concept-animations/icarl-distillation-targets-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="On a class C image, current sigmoid probabilities for A B C are 0.4, 0.6, 0.3. Old frozen targets are 0.8 and 0.2; new class target is 1. Logit gradients are minus 0.4, plus 0.4 and minus 0.7.">
</div>

iCaRL's representation update uses stored old-class sigmoid scores as targets for old outputs, and class indicators for new outputs (Algorithm 3).[^continual-icarl] For a constructed new-class C image, let the current probabilities be $p=(0.4,0.6,0.3)$ and the targets $q=(0.8,0.2,1)$. With independent logits $z_i$ and summed binary cross-entropy,

$$
L=-\sum_i[q_i\log p_i+(1-q_i)\log(1-p_i)],\qquad p_i=\sigma(z_i),\qquad \frac{\partial L}{\partial z_i}=p_i-q_i.
$$

The old targets are revealed first, then the new indicator, then each signed logit derivative: $(-0.4,+0.4,-0.7)$. The arrows show the sign of the derivative, not the descent step (which has opposite sign), and not a trajectory of shared network weights. The old scores are held fixed during this update; they are not forced to zero just because the image is labelled C. This is independent sigmoid supervision, not a single softmax distribution. At inference iCaRL uses nearest mean of exemplars, not necessarily the output head used for training.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/icarl-distillation-targets-still.svg).*

#### Herding: select a representative prefix

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-herding-prefix-still.svg" data-motion-src="../../../assets/concept-animations/icarl-herding-prefix-motion.svg" data-still-src="../../../assets/concept-animations/icarl-herding-prefix-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Five unit feature vectors A through E. The normalized full mean has direction 11.845 degrees. Compare the candidate mean errors at each step, select C, B, then D, and update the normalized prefix direction.">
</div>

Algorithm 4 of iCaRL greedily chooses the next distinct exemplar by minimizing the distance between the full class mean and the mean of the enlarged prefix. The paper uses unit feature vectors and renormalizes averages.[^continual-icarl] Write $N(v)=v/\|v\|_2$ for nonzero $v$, let $\mu=N(\sum_{x\in X}\varphi(x))$, and let $S_{k-1}=\sum_{j<k}\varphi(p_j)$. Then the normalized candidate comparison in this example is

$$
p_k=\arg\min_{x\in X\setminus P_{k-1}}\|\mu-N(S_{k-1}+\varphi(x))\|_2.
$$

The five constructed unit vectors A–E have angles −60°, −20°, 10°, 50°, 75°. The full mean direction is approximately 11.845°. The animation displays the candidate errors, then highlights the minimum and commits the new exemplar and prefix mean. At the first step C wins (error 0.032); at the second step B wins (0.293, rather than D's 0.316); at the third step D wins (0.022). The resulting ordered prefix is C, B, D. The prefix error need not decrease monotonically: here it increases at step two. This greedy rule neither guarantees a globally optimal subset of a given size nor keeps the mean fixed after an encoder update. All displayed averages are normalized; no zero sum occurs in the example.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/icarl-herding-prefix-still.svg).*

#### Refresh exemplar prototypes after the representation changes

<div tabindex="0" role="region" style="max-width:100%;overflow-x:auto;" aria-label="Horizontally scrollable teaching animation">
  <img data-source-asset-urls src="../../../assets/concept-animations/icarl-refresh-prototypes-still.svg" data-motion-src="../../../assets/concept-animations/icarl-refresh-prototypes-motion.svg" data-still-src="../../../assets/concept-animations/icarl-refresh-prototypes-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;" alt="Both panels rotate the query from 20 to 100 degrees. The left keeps the original prototypes at 0 and 90 degrees and predicts B; the right rotates the prototypes to 80 and 170 degrees and predicts A. The final cosine scores are shown.">
</div>

iCaRL stores exemplar images, not just their former embeddings, so the current feature extractor can recompute their class prototypes for nearest-mean-of-exemplars inference (Algorithm 1 and section 2.2).[^continual-icarl] With unit-normalized means $\mu_y$ and query $q$, minimizing $\|q-\mu_y\|_2$ is equivalent to maximizing $q^\top\mu_y$.

Construct a two-dimensional example in which the old A and B means point at 0° and 90°, respectively, and an A query points at 20°. Let an encoder change rotate every feature by 80°. The query now points at 100°. If one incorrectly uses cached old means, the cosine scores for A and B are approximately −0.174 and 0.985, predicting B. Recompute the means in the current feature space (80° and 170°) and the scores become 0.940 and 0.342, predicting A. The right panel rotates both class means with the query; the left rotates the query alone. The rotation is a schematic representation change, not a training trajectory or a general guarantee of accuracy preservation. Actual representation changes may distort within- and between-class geometry rather than act as an isometry.

*Original teaching animation, CC BY-SA 4.0. Use Play/Pause on the website (Tab to focus, then Enter or Space). Constructed values, not model measurements. [GitHub-readable still](../../../assets/concept-animations/icarl-refresh-prototypes-still.svg).*

## Continual learning for LLMs

- Continued pre-training on new domains or fresher data, mixed with replay of general data to avoid forgetting
- Knowledge editing (ROME, MEMIT) for targeted fact updates — brittle at scale
- Retrieval and external memory as a way to "learn" without changing weights
- Fine-tuning can erode safety behaviour or general skills — a practical form of forgetting

## How the brain avoids catastrophic forgetting

- **Complementary learning systems** (McClelland, McNaughton & O'Reilly, 1995): the hippocampus learns fast and sparsely; the neocortex learns slowly and is trained by **interleaved replay** of hippocampal memories, especially during sleep. This is the theoretical origin of experience replay.
- **Synaptic consolidation**: dendritic spines formed during learning can persist for months; selectively stabilised synapses resemble EWC's protected weights.
- **Sparse, context-dependent coding** reduces interference (like parameter isolation); neuromodulators gate when plasticity is allowed.
- **Metaplasticity**: synapses change how plastic they are based on history (Benna & Fusi's cascade models).

See [Memory & Learning in the Brain](../../../brain-mind/memory-learning/index.md).

## Subtopics

- [Regularisation-based methods](regularisation-based/index.md): EWC, synaptic intelligence and learning without forgetting.
- [Replay and memory](replay-and-memory/index.md): exemplar replay, gradient episodic memory and generative replay.
- [Architecture-based methods](architecture-based/index.md): progressive networks, PackNet and [DEN](architecture-based/dynamically-expandable-networks.md).
- [Evaluation and scenarios](evaluation-and-scenarios/index.md): task-, domain- and class-incremental settings and forgetting metrics.
- [Neuroscience and continual learning](neuroscience-and-continual-learning/index.md): complementary learning systems and synaptic consolidation.

## Further reading

- Parisi et al. (2019), "Continual lifelong learning with neural networks: A review". https://arxiv.org/abs/1802.07569
- Kudithipudi et al. (2022), "Biological underpinnings for lifelong learning machines", *Nature Machine Intelligence*. https://www.nature.com/articles/s42256-022-00452-0
- Wang et al. (2024), "A Comprehensive Survey of Continual Learning", *IEEE TPAMI*. https://arxiv.org/abs/2302.00487
- [Avalanche](https://avalanche.continualai.org/) library (ContinualAI)

## References

### Seminal papers

- Kirkpatrick et al. (2017), "Overcoming catastrophic forgetting in neural networks", PNAS, [arXiv:1612.00796](https://arxiv.org/abs/1612.00796) — EWC, the influential penalty-based method for protecting old knowledge.
- Li & Hoiem (2016), "Learning without forgetting", ECCV, [arXiv:1606.09282](https://arxiv.org/abs/1606.09282) — Distils earlier outputs to keep old behaviour without storing old data.
- Rebuffi et al. (2017), "iCaRL: incremental classifier and representation learning", CVPR, [arXiv:1611.07725](https://arxiv.org/abs/1611.07725) — Exemplar replay with distillation for class-incremental learning.
- Rusu et al. (2016), "Progressive neural networks", [arXiv:1606.04671](https://arxiv.org/abs/1606.04671) — Adds a frozen-plus-new column per task, which avoids forgetting by design.
- Van de Ven & Tolias (2019), "Three scenarios for continual learning", [arXiv:1904.07734](https://arxiv.org/abs/1904.07734) — Defines the scenarios that most continual learning work is evaluated under.

- Lopez-Paz, D. & Ranzato, M. (2017). Gradient Episodic Memory for Continual Learning. NeurIPS. https://proceedings.neurips.cc/paper/2017/hash/f87522788a2be2d171666752f97ddebb-Abstract.html — Defines the accuracy matrix and forward and backward transfer metrics.
- van de Ven, G. M., Tuytelaars, T. & Tolias, A. S. (2022). Three types of incremental learning. Nature Machine Intelligence. https://www.nature.com/articles/s42256-022-00568-3 — Formalises evaluation scenarios with different context and class information.

- Chaudhry, A. et al. (2019). On Tiny Episodic Memories in Continual Learning. https://arxiv.org/abs/1902.10486 — Studies simple joint training on current examples and stored examples under small memory budgets.

- Chaudhry, A. et al. (2019). Efficient Lifelong Learning with A-GEM. ICLR. https://arxiv.org/abs/1812.00420 — Introduces a sampled pooled-memory gradient constraint instead of per-task constraints.
- Vitter, J. S. (1985). Random Sampling with a Reservoir. ACM Transactions on Mathematical Software 11(1), 37–57. https://ittc.ku.edu/~jsv/Papers/Vit85.Reservoir.pdf — Describes uniform sampling from streams of unknown length, including Algorithm R.

### Surveys and textbooks

- De Lange et al. (2021), "A continual learning survey: defying forgetting in classification tasks", IEEE TPAMI, [arXiv:1909.08383](https://arxiv.org/abs/1909.08383) — Survey and comparison of the main families of methods under one protocol.
- Parisi, Kemker, Part, Kanan & Wermter (2019), "Continual lifelong learning with neural networks: a review", Neural Networks, [arXiv:1802.07569](https://arxiv.org/abs/1802.07569) — Review that links continual learning to biological learning.

[^continual-gem]: Lopez-Paz and Ranzato (2017), [Gradient Episodic Memory for Continual Learning](https://proceedings.neurips.cc/paper/2017/hash/f87522788a2be2d171666752f97ddebb-Abstract.html) — Defines average accuracy and backward transfer over task checkpoints.
[^continual-scenarios]: van de Ven et al. (2022), [Three types of incremental learning](https://www.nature.com/articles/s42256-022-00568-3) — Distinguishes task identity access and class prediction requirements.
[^continual-tiny-replay]: Chaudhry et al. (2019), [On Tiny Episodic Memories in Continual Learning](https://arxiv.org/abs/1902.10486) — Studies joint training on current and stored examples.
[^continual-agem]: Chaudhry et al. (2019), [Efficient Lifelong Learning with A-GEM](https://arxiv.org/abs/1812.00420) — Replaces individual task constraints with one sampled reference gradient.
[^continual-reservoir]: Vitter (1985), [Random Sampling with a Reservoir](https://ittc.ku.edu/~jsv/Papers/Vit85.Reservoir.pdf) — Describes uniform subset sampling with bounded memory in a stream.

[^continual-icarl]: Rebuffi et al. (2017), [iCaRL: Incremental Classifier and Representation Learning](https://openaccess.thecvf.com/content_cvpr_2017/html/Rebuffi_iCaRL_Incremental_Classifier_CVPR_2017_paper.html) — Specifies exemplar list construction, reduction and old-class distillation targets.
