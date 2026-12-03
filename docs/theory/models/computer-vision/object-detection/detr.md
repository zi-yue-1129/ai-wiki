---
status: draft
last_reviewed: 2026-11-14
tags:
  - computer vision
  - object detection
  - transformer
aliases:
  - DETR
  - Detection Transformer
  - Deformable DETR
  - 檢測 Transformer
  - 偵測 Transformer
---

# DETR (Detection Transformer)

DETR treats object detection as direct set prediction. A transformer outputs a fixed set of object predictions in one pass, and a bipartite matching during training assigns each prediction to at most one ground-truth object. The design removes the anchors and the non-maximum suppression that most detectors use (Carion et al., 2020).[^detr]

This page is part of [Object Detection](index.md).

## Overview

Most detectors before DETR were built from hand-designed parts: anchors that define candidate boxes, a proposal or assignment rule that matches candidates to objects, and non-maximum suppression (NMS) that removes duplicates afterwards. Each part encodes assumptions about object sizes and overlaps. DETR asks whether detection can instead be trained as one prediction problem, with a fixed matching algorithm providing supervision for a learned set of predictions.[^detr]

## Key concepts

- **Object queries**: a fixed set of learned embeddings. Each query is decoded into one prediction for a box and a class, or for "no object".
- **Bipartite matching**: a one-to-one assignment between the predicted set and the ground-truth set, found with the Hungarian algorithm.
- **Set loss**: the training loss computed on the matched pairs, which makes duplicates costly and so removes the need for NMS.
- **Parallel decoding**: all queries are decoded together at each layer, rather than one object after another as in autoregressive decoding.

## How it works

A convolutional backbone extracts image features. A transformer encoder refines them, and a transformer decoder takes the **N = 100** object queries and attends to the image features. Each query produces one class and one box. Unlike the autoregressive decoder in the original Transformer, the paper decodes all N objects in parallel at each decoder layer.

During training, the Hungarian algorithm matches the N predictions to the ground-truth objects, and the loss is applied to each matched pair. Unmatched predictions are trained toward "no object". The paper adds prediction feed-forward networks and the Hungarian loss after every decoder layer. The layer-wise results show that accuracy improves at each depth. The ablation model uses six encoder and six decoder layers with width 256.[^detr]

### Matching cost and training loss

Let $M\le N$ be the number of real objects. Object $i$ has class $c_i$ and box $b_i$; query $j$ predicts class probabilities $\hat p_j$ and box $\hat b_j$. The paper combines coordinate error with a generalised intersection-over-union (GIoU) loss:[^detr-matching]

$$
\begin{aligned}
B_{ij}&=\lambda_{L1}\|b_i-\hat b_j\|_1\\
&\quad{}+\lambda_{\mathrm{GIoU}}L_{\mathrm{GIoU}}(b_i,\hat b_j),\\
C_{ij}&=-\hat p_j(c_i)+B_{ij}.
\end{aligned}
$$

An assignment $\sigma$ maps each real object to a distinct query. Let $\mathcal A$ contain all such one-to-one assignments. The Hungarian algorithm finds

$$
\hat\sigma=\arg\min_{\sigma\in\mathcal A}
\sum_{i=1}^{M}C_{i,\sigma(i)}.
$$

The classification term used to select this assignment is the negative probability, $-\hat p_j(c_i)$. The classification training loss uses the negative **log** probability. Padded "no object" targets contribute zero matching cost, but still receive classification supervision.[^detr-matching]

Let $U$ be the indices of queries left unmatched to real objects. The per-layer training terms can be written as

$$
\begin{aligned}
L_{\mathrm{objects}}
&=\sum_{i=1}^{M}\big[-\log\hat p_{\hat\sigma(i)}(c_i)\\
&\qquad\qquad{}+B_{i,\hat\sigma(i)}\big],\\
L_{\varnothing}
&=-\lambda_{\varnothing}\sum_{j\in U}\log\hat p_j(\varnothing),\\
L&=L_{\mathrm{objects}}+L_{\varnothing}.
\end{aligned}
$$

These are per-image sums before loss normalisation across a training batch. Training also adds the auxiliary decoder-layer losses. The paper uses $\lambda_{\varnothing}=0.1$ to down-weight "no object" classification. Box regression applies only to real objects; every unused query is trained to predict $\varnothing$.[^detr-matching]

### A small assignment example

Suppose two ground-truth objects, A and B, and three queries have the following **constructed, precomputed matching costs**:

| Ground-truth object | Query 1 | Query 2 | Query 3 |
| --- | --- | --- | --- |
| A | 0.2 | 1.0 | 1.1 |
| B | 0.1 | 2.0 | 2.1 |

Both rows prefer query 1. Greedily giving A its cheapest query leaves query 2 as B's cheapest available choice, for total cost $0.2+2.0=2.2$. The global optimum assigns A to query 2 and B to query 1, costing $1.0+0.1=1.1$. Query 3 receives the "no object" target.

Enumerating all six assignments to distinct queries verifies the optimum. Reordering the ground-truth rows or query columns preserves the optimal cost, although ties can permit different optimal pairings. The numbers illustrate assignment, not detector measurements. The value $1.1$ is a matching cost; computing the training loss also requires the class probabilities, box losses and query 3's "no object" probability.

## Key methods

This page is the detail for one of the landmark methods in the [Object Detection](index.md) overview. Its closest relatives are:

- **Faster R-CNN**: the two-stage design with an explicit proposal stage and NMS-style post-processing ([Faster R-CNN](faster-r-cnn.md)).
- **YOLO**: a one-stage grid design ([YOLO](yolo.md)).
- **RetinaNet**: a one-stage detector with an anchor scheme and the focal loss ([RetinaNet](retinanet.md)).

## Results

On COCO validation, the paper reports **42.0 AP** and **62.4 AP50** for DETR with a ResNet-50 backbone, using a 500-epoch schedule. Its Faster R-CNN-FPN baseline, trained with the Detectron2 3× schedule, reaches 40.2 AP. A stronger Faster R-CNN-FPN baseline, trained for 9× (109 epochs) with generalized-IoU loss and random-crop augmentation, reaches 42.0 AP. The authors conclude that DETR is competitive with Faster R-CNN at similar parameter counts; the training budgets and recipes are not identical.[^detr]

Small objects are the weak point. The paper reports APS of 20.5 for DETR, against 24.2 for the 3× Faster R-CNN baseline and 26.6 for the 9× one. These Table 1 values give gaps of **3.7** and **6.1** points, respectively. The paper's prose mentions 5.5 points, which does not match either of these table comparisons.[^detr]

## Limitations

- **Small objects.** The paper itself reports lower performance on small objects.
- **Training length.** The paper states that the new model "requires extra-long training schedule", at 500 epochs against about 109 for the stronger Faster R-CNN baseline.[^detr]

Deformable DETR (Zhu et al., 2020) targets both points. Its abstract reports better performance than DETR with **10 times fewer training epochs**, and better results on small objects. It attends only to a small set of key sampling points around each reference point, rather than to every position.[^deformable]

## Connections

The encoder and decoder of DETR are transformers, described on the [Transformer](../../transformer/index.md) page. Its backbone is a convolutional network, as on the [Convolutional Networks](../../cnn/index.md) page.

[^detr-matching]: Carion et al. (below), §3.1, equations (1)–(2) and the bounding-box-loss paragraph distinguish assignment from supervision, including the no-object weight. https://arxiv.org/pdf/2005.12872

## References

### Seminal papers

[^detr]: Carion, N., Massa, F., Synnaeve, G., Usunier, N., Kirillov, A. & Zagoruyko, S. (2020). *End-to-End Object Detection with Transformers*. arXiv. https://arxiv.org/abs/2005.12872 — Introduces DETR, with the object queries, bipartite matching and the COCO results used above.

[^deformable]: Zhu, X., Su, W., Lu, L., Li, B., Wang, X. & Dai, J. (2020). *Deformable DETR: Deformable Transformers for End-to-End Object Detection*. arXiv. https://arxiv.org/abs/2010.04159 — Replaces full attention with deformable attention over a few sampling points, reporting 10 times fewer training epochs than DETR.

- Ren, S., He, K., Girshick, R. & Sun, J. (2015). *Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks*. arXiv. https://arxiv.org/abs/1506.01497 — The two-stage baseline that DETR's COCO results are compared with.
- Girshick, R. (2015). *Fast R-CNN*. arXiv. https://arxiv.org/abs/1504.08083 — The detector head used inside the Faster R-CNN baseline.

### Surveys and benchmarks

- Lin, T.-Y., Maire, M., Belongie, S., Bourdev, L., Girshick, R., Hays, J., Perona, P., Ramanan, D., Zitnick, C. L. & Dollár, P. (2014). *Microsoft COCO: Common Objects in Context*. arXiv. https://arxiv.org/abs/1405.0312 — The COCO benchmark and the AP metric in which the DETR results are reported.
