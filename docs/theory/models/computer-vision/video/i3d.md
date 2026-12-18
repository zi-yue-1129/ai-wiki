---
status: draft
last_reviewed: 2026-10-28
related:
  - theory/models/computer-vision/video
tags:
  - I3D
  - action recognition
  - 3D convolution
aliases:
  - 膨脹三維卷積
  - I3D
  - Inflated 3D ConvNet
---

# I3D: inflated 3D convolutional networks

I3D is a video action recognition model that inflates two-dimensional image filters into three dimensions. Its three-dimensional filters can be initialised from the two-dimensional ones, and it is trained on the Kinetics video dataset.[^inflation] The abstract reports 80.9% accuracy on HMDB-51 and 98.0% on UCF-101 after Kinetics pretraining.

## Overview

The [video chapter](index.md) describes the task. This page covers the model: an image network's filters are inflated along time, and the pretrained weights are reused.

## Problem

Three-dimensional convolutional networks can learn motion directly, but training them from scratch on video is hard. The question is how to reuse image pretraining while still modelling motion.

## Core idea

To reuse pretrained weights, repeat each two-dimensional filter along time and divide by the temporal extent. The paper's boring-video fixed-point target is to preserve the image network's pooled activations on a video of identical frames.[^inflation] The calculation below makes the linear convolution step and its boundary conditions explicit.

### Visual walkthrough: repeat, rescale and accumulate

<div class="concept-motion-scroll" style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Horizontally scrollable video model diagram">
<div style="min-width:800px"><img data-source-asset-urls="true" src="../../../../assets/concept-animations/i3d-filter-inflation-still.svg" data-still-src="../../../../assets/concept-animations/i3d-filter-inflation-still.svg" data-motion-src="../../../../assets/concept-animations/i3d-filter-inflation-motion.svg" style="width:800px;min-width:800px;max-width:none;height:auto" alt="One signed 2D kernel inflated into three temporally repeated slices of one-third magnitude, with a final response bar recovering the original magnitude" width="800" height="440"></div>
</div>

*Original teaching visual (CC BY-SA 4.0).* A schematic signed spatial filter \(W\) is copied into three temporal slices, each scaled by \(1/3\). For **three identical input frames**, the three linear convolution contributions sum to the original 2D response \(R\), away from temporal padding boundaries: \(3(R/3)=R\). The moving border introduces each contribution; at its peak the accumulation bar adds exactly **one third of the total response**. The three steps show the **three conceptual contributions**, not a measured activation time series or training trajectory. Learned 3D weights can subsequently diverge across temporal positions. MkDocs provides Play/Pause, keyboard control and a static reduced-motion view. [Open the animated SVG](../../../../assets/concept-animations/i3d-filter-inflation-motion.svg). See [Carreira and Zisserman (2017)](https://arxiv.org/abs/1705.07750).

### Interactive lab: when the constant-video fixed point breaks

This **constructed, single-position linear convolution** uses a two-by-two spatial kernel \(W=[1,-1,0.5,0.5]\) and reference input \(X=[2,1,3,2]\). Its 2D response is \(W\cdot X=3.5\). Each of three temporal taps is initialised to \(W/3\), so identical frames produce \(3.5\). Change only the first pixel of the middle frame by \(\Delta\), and the inflated 3D response becomes \(3.5+\Delta/3\). Step through the per-frame weighted contributions and observe how the final sum changes.

<div class="video-arch-lab" data-lab="i3d" data-lang="en"></div>

Use **Previous / Next, Play / Pause, Seek, Speed, Reset**, or arrow keys on the range controls. These small grids and response values are **illustrative arithmetic, not real I3D activations or model measurements**. They omit padding boundaries, learned temporal adaptation and network nonlinearities; the fixed-point equality here applies to the interior linear operation on an identical-frame clip.

## Equation

### Separate temporal extent from spatial size

The paper describes turning an $N\times N$ filter into a cube and dividing each temporal copy by $N$.[^inflation] More generally, write the spatial size as $h\times w$ and choose $K$ temporal taps. At initialisation, use

$$
\begin{aligned}
W_{\mathrm{3D}}(r,i,j)&=\frac{W(i,j)}{K},\\
r&=0,\ldots,K-1.
\end{aligned}
$$

The divisor is the number of temporal copies, $K$, rather than the spatial area $hw$. This notation also covers the lab's two-by-two filter repeated three times. It describes weight initialisation; the copies can change independently during training.

### What the fixed point preserves

Let $X_s$ be the spatial input at time $s$, and let $*$ denote spatial convolution, evaluated at one output position. Omit bias and channel indices. By linearity, the initialised 3D layer averages the corresponding 2D responses:[^inflation]

$$
\begin{aligned}
R_s&=W*X_s,\\
Y_t&=\frac{1}{K}\sum_{r=0}^{K-1}R_{t+r},\\
R_{t+r}=R\ \text{for all }r&\implies Y_t=R.
\end{aligned}
$$

Thus identical inputs across a full temporal window preserve the **2D output response**, not the filter $W$ itself. Simply repeating the weights without dividing would give $KR$. If a bias is included, add the copied bias once after the temporal sum.

### A temporal boundary counterexample

For a **constructed zero-padding example**, suppose only $q$ of the $K$ taps contain the identical real input; the rest see zeros. The bias-free output is then $(q/K)R$. With the lab's $K=3$ and $R=3.5$:

| Temporal inputs | Real taps $q$ | Output |
|---|---|---|
| $X,X,X$ | 3 | $3.5$ |
| $0,X,X$ | 2 | $7/3$ |
| $0,X,0$ | 1 | $7/6$ |

The zero in this table denotes a zero-valued input, not another copy of $X$. These values follow from the linear example; they are not measured I3D activations. The equality requires a full window of identical inputs, or a boundary treatment that supplies them. This calculation explains the interior-window assumption in the animation and lab; it does not establish equality for every padded layer of a complete network.

[^inflation]: Carreira and Zisserman (2017), listed in References; see §2.4, especially “Bootstrapping 3D filters from 2D Filters”, in the [full paper](https://arxiv.org/pdf/1705.07750). The equations and boundary values here spell out the linear convolution calculation.

## Results

The abstract reports 80.9% on HMDB-51 and 98.0% on UCF-101 after pretraining on Kinetics. The paper's tables give the full comparisons.

## Limitations

- The reported accuracies follow Kinetics pretraining, and the abstract does not report results without it.
- The fixed-point calculation concerns initialised weights and matching inputs. Changed temporal inputs, boundary padding and later weight updates can change the response; other layers require their own analysis.

## Connections

The image network that is inflated is a convolutional backbone covered in [Computer vision](../index.md). For an attention-only video model, see [ViViT](vivit.md).

## Applications

Action recognition on video benchmarks such as HMDB-51 and UCF-101, as reported in the paper.

## Open questions

- How does the inflation rule apply to architectures other than the one the paper uses?
- How much of the accuracy comes from Kinetics pretraining, and how much from the inflated architecture?

## References

### Seminal papers

- Carreira and Zisserman, *Quo Vadis, Action Recognition? A New Model and the Kinetics Dataset* (2017). https://arxiv.org/abs/1705.07750 — Introduces I3D and the Kinetics dataset.
- Szegedy et al., *Going deeper with convolutions*, IEEE Conference on Computer Vision and Pattern Recognition (2015). https://doi.org/10.1109/CVPR.2015.7298594 — The Inception architecture, the image network whose filters I3D inflates.
- Kay, Carreira, Simonyan, Zhang, Hillier, Vijayanarasimhan, Viola, Green, Back, Natsev, Suleyman and Zisserman, *The Kinetics Human Action Video Dataset* (2017). https://arxiv.org/abs/1705.06950 — Introduces the Kinetics dataset on which I3D is pretrained.
- Simonyan and Zisserman, *Two-Stream Convolutional Networks for Action Recognition in Videos* (2014). https://arxiv.org/abs/1406.2199 — Introduces a two-stream convolutional design for action recognition in video.
- Tran, Bourdev, Fergus, Torresani and Paluri, *Learning Spatiotemporal Features with 3D Convolutional Networks* (2015). https://arxiv.org/abs/1412.0767 — Introduces C3D, an early three-dimensional convolutional model for video.
