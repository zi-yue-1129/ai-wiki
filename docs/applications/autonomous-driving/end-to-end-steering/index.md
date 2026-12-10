---
status: draft
last_reviewed: 2026-10-28
aliases:
  - 端到端駕駛
  - End-to-end driving
---

# End-to-End Steering from Pixels (Bojarski et al. 2016)

Bojarski and colleagues at NVIDIA trained a convolutional network to map pixels from one front-facing camera directly to steering commands. The network learned from recordings of human driving, without hand-designed perception or planning modules. This page covers one paper; the parent topic is [Autonomous Driving & Transport](../index.md).

## Problem

Self-driving systems were usually built as separate modules for perception, planning and control, each designed by hand. The question was whether one network could learn the whole mapping from raw camera pixels to steering, using human driving as its only supervision.

## Core idea

A convolutional network takes the image from one front-facing camera and outputs a steering command. Because it is trained on a human driver's recordings, the link between the scene and the steering is learned rather than programmed. The authors argue that optimising all the processing steps together should outperform pipelines that handle lane detection, path planning and control separately.

## Procedure

1. Record images from three front-facing cameras with the corresponding human steering command.
2. Augment with shifted and rotated views and adjusted recovery labels; train a convolutional network to predict the steering command from each image.
3. Run the trained network in the car, setting steering from the live camera feed.

## Visual walkthrough: shifted views and recovery labels

<div tabindex="0" role="region" aria-label="Horizontally scrollable instructional diagram" style="max-width:100%;overflow-x:auto">
<img data-source-asset-urls src="../../../assets/concept-animations/steering-recovery-label-still.svg" data-motion-src="../../../assets/concept-animations/steering-recovery-label-motion.svg" data-still-src="../../../assets/concept-animations/steering-recovery-label-still.svg" alt="A centered recorded road view with a straight target, then a right-offset view with the lane shifted left relative to the camera center and an adjusted leftward target." width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-safe static preview](../../../assets/concept-animations/steering-recovery-label-still.svg) · On MkDocs, use the keyboard-accessible Play/Pause control; scroll horizontally inside the figure on narrow screens. Original instructional animation (CC BY-SA 4.0).

Bojarski et al. used three cameras during data collection and approximate viewpoint transformations to augment the training set with off-centre and rotated views. Crucially, the steering target is adjusted as well, to guide the vehicle back toward the desired position and orientation (Sections 2 and 5.2 of [the paper](https://arxiv.org/abs/1604.07316)). The animation holds the orange camera-centre marker fixed as the schematic road shifts left relative to a right-offset camera, then reveals a leftward recovery target instead of reusing the original straight target. The moving road is an illustration of changed viewpoint, not a simulated vehicle trajectory or the paper's projective transformation. The original system represents steering by inverse turning radius; no physical curvature, controller gain, or measured model output is implied by these arrows. In deployment the trained network uses a single centre camera. Recovery augmentation does not guarantee safe driving.

## Results

The paper reports that the system drove on local roads with or without lane markings, on highways, and in unclear settings such as parking lots and unpaved roads. It ran at 30 frames per second on an in-car computer. The summary of the paper that we checked gives no safety or error-rate figures, so those need the full paper.

## Limitations

- The network is trained only to copy the steering of human drivers, so it can also copy their errors.
- The paper does not explain why the network chooses a given steering command, which limits how it can be checked.
- The network maps a single camera view. Route commands, learning by trial and error, and testing in simulation are handled by the later work in the references.

## Connections

- The same end-to-end idea is applied to robotic manipulation in [Hand-eye coordination for grasping](../../robotics/hand-eye-grasping/index.md).
- Imitation from human demonstrations is covered in [Imitation Learning](../../../theory/paradigms/imitation/index.md).

## References

### Seminal papers

- Bojarski, M. et al. (2016). End to End Learning for Self-Driving Cars. arXiv. https://arxiv.org/abs/1604.07316 — A convolutional network maps pixels from one front camera to steering commands, trained on human driving data.
- Codevilla, F. et al. (2018). End-to-end Driving via Conditional Imitation Learning. arXiv. https://arxiv.org/abs/1710.02410 — Conditions an imitation-learned driving policy on high-level commands, such as which turn to take at an intersection.
- Kendall, A. et al. (2018). Learning to Drive in a Day. arXiv. https://arxiv.org/abs/1807.00412 — Deep reinforcement learning for lane following, learning on a real vehicle from a single camera within a few training episodes.
- Bansal, M., Krizhevsky, A. & Ogale, A. (2018). ChauffeurNet: Learning to Drive by Imitating the Best and Synthesizing the Worst. arXiv. https://arxiv.org/abs/1812.03079 — Imitation learning made more robust with synthesised perturbations and penalties for undesirable events.

### Articles and documentation

- Dosovitskiy, A. et al. (2017). CARLA: An Open Urban Driving Simulator. arXiv. https://arxiv.org/abs/1711.03938 — An open simulator with city layouts, vehicles and configurable sensors, for training and testing driving systems.
