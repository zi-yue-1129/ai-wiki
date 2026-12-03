---
related:
  - engineering/evaluation
  - reference/datasets
tags:
  - evaluation
  - benchmarks
  - vision
---

# COCO

COCO (Common Objects in Context) is a benchmark for object detection and instance segmentation in everyday scenes. Its aim is to place object recognition in the broader setting of scene understanding (Lin et al., 2014).

## Task and data

The dataset contains photos of 91 object types, with 2.5 million labelled instances in 328,000 images. Each object has a per-instance segmentation mask, so a model must localise each instance and also delineate it (Lin et al., 2014).

## Protocol and metric

Detection and segmentation are scored with **average precision (AP)** computed over several intersection-over-union thresholds, from 0.5 to 0.95 in steps of 0.05. The overlap measure is [IoU](../../metrics/segmentation/iou.md). PASCAL VOC used a single threshold of 0.5 (Everingham et al., 2010), so COCO's averaged score is stricter about localisation quality. COCO also reports separate scores for small, medium and large objects.

### Visual walkthrough: IoU threshold sweep

<div role="region" tabindex="0" aria-label="Keyboard-focusable horizontally scrollable instructional figure" style="max-width:100%;overflow-x:auto;">
  <img data-source-asset-urls src="../../../../assets/concept-animations/coco-iou-threshold-ap-still.svg" data-motion-src="../../../../assets/concept-animations/coco-iou-threshold-ap-motion.svg" data-still-src="../../../../assets/concept-animations/coco-iou-threshold-ap-still.svg" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" alt="One ground-truth box and one predicted box with IoU 0.75; six thresholds yield AP 1 and four yield AP 0.">
</div>

Consider one category, one non-ignored ground-truth box and one prediction, with no other detections. The boxes have equal height and widths 140, with a horizontal offset of 20, so their IoU is $120/160=0.75$ (the common height cancels). Scan the ten thresholds 0.50 through 0.95: the prediction matches at the first six, including equality at 0.75. At each of those thresholds precision and recall reach one, hence interpolated AP is 1; otherwise AP is 0. The mean is $6/10=0.60$. This special case illustrates threshold averaging; in general COCO AP is computed from confidence-ranked matches and interpolated precision at 101 recall levels, then averaged over valid categories and IoU thresholds, not simply a fraction of detections that match.[^coco-eval] Constructed values, not model measurements. On the site use Play/Pause (Enter/Space); narrow screens can scroll horizontally.

[GitHub-readable still](../../../../assets/concept-animations/coco-iou-threshold-ap-still.svg) · [Full animated SVG](../../../../assets/concept-animations/coco-iou-threshold-ap-motion.svg). *Original instructional figure, CC BY-SA 4.0.*

## What it shows

Because AP is averaged over thresholds, a model cannot score well by finding objects roughly. Detection results on COCO became a common reference for detector design, for example Faster R-CNN (Ren et al., 2015).

## Limitations

- **Boundary quality.** At high thresholds, a few pixels of mask error can lower AP, so scores depend on the annotation protocol as well as the model.
- **Small objects.** Small instances have low AP in most systems, which makes the overall average sensitive to how many small objects the test set contains.
- **Hidden test labels.** Test results come from an evaluation server, which limits how often and how finely a team can probe the test set.

## Variants

Panoptic and long-tailed extensions of COCO change either the label set or the task. Compare scores only when the same annotation release, split and AP definition are used.

## Related

- [IoU](../../metrics/segmentation/iou.md) is the overlap measure behind AP.
- [ImageNet](imagenet.md) is the classification benchmark that most vision backbones are first evaluated on.
- [Vision family overview](index.md) compares the vision benchmarks.

## References

### Seminal papers

- Lin, T.-Y. et al. (2014). *Microsoft COCO: Common Objects in Context*. ECCV. https://doi.org/10.1007/978-3-319-10602-1_48 — Introduces the dataset, its per-instance masks and its baseline analysis.
- Everingham, M. et al. (2010). *The PASCAL Visual Object Classes (VOC) Challenge*. International Journal of Computer Vision. https://doi.org/10.1007/s11263-009-0275-4 — Defines the VOC evaluation, including the single 0.5 overlap threshold for detection.

### Articles and documentation

- COCO. *Detection evaluation*. https://cocodataset.org/dataset/detection-eval.htm — Defines the official IoU and recall grids and evaluation settings.

- Ren, S. et al. (2015). *Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks*. arXiv. https://arxiv.org/abs/1506.01497 — A detector whose results on COCO became a common reference point.
- Lin, T.-Y. et al. (2014). *Microsoft COCO: Common Objects in Context*. arXiv. https://arxiv.org/abs/1405.0312 — Preprint with the full statistical analysis of the dataset.

### Additional sources

- Russakovsky, O. et al. (2015). *ImageNet Large Scale Visual Recognition Challenge*. International Journal of Computer Vision. https://doi.org/10.1007/s11263-015-0816-y — Describes the earlier large-scale benchmark that COCO is often compared with.

[^coco-eval]: COCO. *Detection evaluation*. https://cocodataset.org/dataset/detection-eval.htm — Defines the official intersection-over-union thresholds and interpolated precision recall evaluation settings.
