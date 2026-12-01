---
last_reviewed: 2026-11-04
related:
  - theory/paradigms/symbolic-ai/knowledge-graphs
tags:
  - knowledge graphs
  - embeddings
  - link prediction
aliases:
  - TransE
  - Translating embeddings
  - 翻譯嵌入
---

# TransE

TransE is a knowledge graph embedding model that represents each relation as a translation vector. A triple (h, r, t) is plausible when the head embedding plus the relation embedding lands near the tail embedding. Part of [Knowledge graphs and knowledge representation](index.md).

## Overview

Knowledge graphs are incomplete, and the missing facts are predicted from the rest of the graph. TransE treats this as learning vectors. Every entity and relation gets a point in a vector space, and a triple is scored by how well the relation acts as a shift from the head to the tail. The model is simple, has few parameters, and scales to large graphs (Bordes et al., 2013).

## Key concepts

- **Embedding**: a learned vector for each entity and each relation.
- **Translation**: the idea that a relation moves the head vector to the tail vector, \(\mathbf{h}+\mathbf{r}\approx\mathbf{t}\).
- **Corrupted triple**: a negative example made by replacing the head or tail of a true triple with a random entity.
- **Link prediction**: ranking candidate tails for a given head and relation, or the reverse, and measuring the rank of the true entity.

## How it works

For a triple \((h,r,t)\), the score is the distance \(d(\mathbf{h}+\mathbf{r},\mathbf{t})\), usually the L1 or L2 norm. Training minimises a margin-based ranking loss,

\[
\mathcal{L}=\sum_{(h,r,t)\in S}\sum_{(h',r,t')\in S'}\big[\gamma+d(\mathbf{h}+\mathbf{r},\mathbf{t})-d(\mathbf{h}'+\mathbf{r},\mathbf{t}')\big]_+,
\]

where \(S\) contains true triples, \(S'\) contains corrupted triples, \(\gamma\) is a margin and \([x]_+=\max(0,x)\). Embeddings are normalised during training, and the loss pushes true triples to score closer than corrupted ones by at least \(\gamma\). In practice, training uses stochastic gradient descent on small batches. Each true triple is paired with a corrupted one, and the entity vectors are renormalised to unit length at every iteration.

### Animated walkthrough: translation and margin ranking

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-translation-margin-still.svg" data-still-src="../../../../assets/concept-animations/transe-translation-margin-still.svg" data-motion-src="../../../../assets/concept-animations/transe-translation-margin-motion.svg" alt="A vector from h to h plus r, with dashed distances 1 to the positive tail and square root of 8 to the corrupted tail; unit-margin loss is zero." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

Start with $h=(0,0)$ and $r=(3,1)$. The blue arrow grows from $h$ to the translated query $h+r=(3,1)$. The green positive tail $t^+=(3,2)$ and red corrupted tail $t^-=(1,3)$ remain fixed while their Euclidean residuals are revealed. With the same relation and head, $d^+=1$ and $d^-=\sqrt{8}$. For a unit margin, the pairwise hinge term is

$
[1+d^+-d^-]_+=[2-\sqrt{8}]_+=0.
$

The shorter distance ranks the positive tail higher; zero loss means the margin is already satisfied, not that the positive residual vanishes. The coordinates deliberately omit entity normalization to make the geometry easy to inspect; they are schematic, not learned vectors, an SGD trajectory or benchmark measurements. This is an original illustration of the translation and ranking objective of Bordes et al. (2013), cited below.

On MkDocs use **Play/Pause** (mouse or keyboard); on narrow screens focus and scroll the diagram horizontally. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/transe-translation-margin-still.svg). Original art, **CC BY-SA 4.0**.

## Variants

- **Relation-specific projections** give each relation its own space, so that one entity can have different representations under different relations.
- **Complex-valued relations** offer a more flexible treatment of symmetric and asymmetric relations; see [ComplEx](complex-embeddings.md) (Trouillon et al., 2016).

## Results and limits

- TransE is competitive on standard link-prediction benchmarks, and it is fast to train (Bordes et al., 2013).
- It cannot represent symmetric relations well, because \(\mathbf{h}+\mathbf{r}\approx\mathbf{t}\) and \(\mathbf{t}+\mathbf{r}\approx\mathbf{h}\) together force \(\mathbf{r}\approx\mathbf{0}\).
- For one-to-many and many-to-many relations, distinct tails for the same head and relation are pushed toward the same point, which hurts ranking. The 2013 paper analyses these relation types.
- The model is a single translation, so it cannot capture composition or hierarchy without extension.

### Animated walkthrough: one-to-many geometry

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-one-to-many-still.svg" data-still-src="../../../../assets/concept-animations/transe-one-to-many-still.svg" data-motion-src="../../../../assets/concept-animations/transe-one-to-many-motion.svg" alt="Two fixed tails at minus one and plus one; moving the translated query trades off the two residuals. At the midpoint both distances are one." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

For one fixed head and relation, write $q=h+r$. Two true tails $t_1=-1$ and $t_2=1$ are held fixed in this one-dimensional example. As the blue query marker moves, the two red residual lengths $d_j=|q-t_j|$ change continuously. The triangle inequality gives $d_1+d_2\geq |t_1-t_2|=2$, hence $\max(d_1,d_2)\geq1$. The midpoint $q=0$ attains that lower bound. Making either residual zero necessarily makes the other two. This is a geometric constraint on fixed separated tails, not a claim that TransE cannot rank both true triples above negatives: learned tail embeddings can also move or cluster, and the ranking objective does not require zero residual. The coordinates are schematic, not a training trajectory or benchmark result; see the relation-type analysis of Bordes et al. (2013) below.

On MkDocs use **Play/Pause** (mouse or keyboard); on narrow screens focus and scroll the diagram horizontally. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/transe-one-to-many-still.svg). Original art, **CC BY-SA 4.0**.

## Evaluation

TransE is judged by link prediction. For each test triple, the head (or the tail) is replaced by every candidate entity, and the rank of the true entity among the candidates is recorded. Two summaries are common: the mean rank of the true entity, and Hits@10, the proportion of test triples whose true entity is ranked in the top ten. Bordes et al. (2013) introduced the *filtered* setting, which removes from the candidate list any entity that forms another true triple in the dataset, so that a correct alternative is not counted as an error. The experiments in the paper use FB15k, a subset of the Freebase knowledge base, and WordNet-based datasets.

Because the scores depend on the benchmark and the protocol, results are compared only within a fixed setting. Later work has shown that some benchmarks contain inverse relations that make the task easier than it looks (Dettmers et al., 2018), which is why the open questions below matter.

### Animated walkthrough: filtered candidate ranking

<div class="kg-source-scroll" role="region" tabindex="0" aria-label="Scrollable concept diagram" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
<img data-source-asset-urls src="../../../../assets/concept-animations/transe-filtered-ranking-still.svg" data-still-src="../../../../assets/concept-animations/transe-filtered-ranking-still.svg" data-motion-src="../../../../assets/concept-animations/transe-filtered-ranking-motion.svg" alt="Four tails sorted by distance; removing known alternative A moves target C from rank 3 to rank 2 without changing scores." width="640" height="360" loading="lazy" style="display:block;width:640px;min-width:640px;max-width:none;">
</div>

For a fixed query $(h,r,?)$, let the target be C and another known true tail be A. The distances for A, B, C and D are 0.2, 0.4, 0.6 and 0.9. The raw rank of C is 3. Filtered evaluation removes other known true triples (from the dataset's train, validation and test facts under the standard protocol), but never the target triple itself. A fades out and the remaining candidates move up; C becomes rank 2. The scores do not change. Unobserved true facts may still be treated as negatives. This tie-free numerical example is schematic, not a benchmark measurement; the protocol is described by Bordes et al. (2013), cited below.

On MkDocs use **Play/Pause** (mouse or keyboard); on narrow screens focus and scroll horizontally. Reduced-motion mode and GitHub use the complete static diagram. [Static preview](../../../../assets/concept-animations/transe-filtered-ranking-still.svg). Original art, **CC BY-SA 4.0**.

## Applications

- **Completing knowledge graphs**: predicting missing facts for large public and enterprise graphs.
- **Question answering**: retrieving entities that match a query by vector arithmetic.
- **Recommendation**: scoring user–item links in graphs that include relation types.

## Open questions

- Whether translation is the right inductive bias for many relation types is unsettled, and richer models have not uniformly beaten it.
- Evaluation depends on benchmark splits that leak inverse relations, so reported gains need careful checking (Dettmers et al., 2018).

## References

### Seminal papers

- Bordes, A., Usunier, N., Garcia-Duran, A., Weston, J. & Yakhnenko, O. (2013). Translating embeddings for modeling multi-relational data. In *Advances in Neural Information Processing Systems* 26. https://proceedings.neurips.cc/paper/2013/hash/1cecc7a77928ca8133fa24680a88d2f9-Abstract.html — Introduces TransE, its margin-based training, the analysis of relation types and the filtered evaluation protocol.
- Trouillon, T., Welbl, J., Riedel, S., Gaussier, É. & Bouchard, G. (2016). Complex embeddings for simple link prediction. In *Proceedings of the 33rd International Conference on Machine Learning*, PMLR 48. https://proceedings.mlr.press/v48/trouillon16.html — Models symmetric and asymmetric relations with a complex-valued score.

### Surveys and textbooks

- Nickel, M., Murphy, K., Tresp, V. & Gabrilovich, E. (2016). A review of relational machine learning for knowledge graphs. *Proceedings of the IEEE* 104(1), 11–33. https://doi.org/10.1109/JPROC.2015.2483592 — Reviews translation and other relational embedding models.
- Wang, Q., Mao, Z., Wang, B. & Guo, L. (2017). Knowledge graph embedding: a survey of approaches and applications. *IEEE Transactions on Knowledge and Data Engineering* 29(12), 2724–2743. https://doi.org/10.1109/TKDE.2017.2754499 — Surveys TransE and its extensions across knowledge graph tasks.
- Dettmers, T., Minervini, P., Stenetorp, P. & Riedel, S. (2018). Convolutional 2D knowledge graph embeddings. In *Proceedings of the AAAI Conference on Artificial Intelligence* 32. https://arxiv.org/abs/1707.01476 — Points out that widely used benchmarks contain inverse relations that leak between training and test triples, which inflates link-prediction scores.
- Hogan, A. et al. (2021). Knowledge graphs. *ACM Computing Surveys* 54(4), 1–37. https://doi.org/10.1145/3447772 — Places embedding models within knowledge graph research.
