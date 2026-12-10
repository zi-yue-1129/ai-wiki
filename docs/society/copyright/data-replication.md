---
status: draft
last_reviewed: 2026-10-28
aliases:
  - 資料重現
  - Data replication
---

# Data Replication in Diffusion Models

!!! info "Part of Copyright & IP"
    This method page belongs to [Copyright & IP](index.md). It explains one study in detail; the parent page compares it with others.

Somepalli et al. (2022) asked whether image diffusion models copy their training images or generalise from them. Their answer is that some models copy in specific cases, and that the amount of copying depends on training choices such as the size and duplication of the training set. The study matters for copyright because direct copying of a protected image is the clearest route to an infringing output.

## Problem

A diffusion model is trained on a large collection of image–caption pairs and learns to generate new images from a text prompt. Its training data often include copyrighted art and photographs. The question is whether the model produces new images that reflect general style and content, or whether it reproduces particular training images closely enough to be a copy.

## Core idea

Generate images from prompts that match training captions, then search the training set for images that closely resemble each generated image. A near-identical training image is candidate evidence of replication, but the retrieval score alone is not conclusive and further inspection is needed. The method turns a vague worry about copying into a measurable search problem.

## How the method works

1. **Choose prompts.** Use captions from the training data, so that the model is asked for content it was trained on.
2. **Generate.** Sample images from the model for each prompt.
3. **Retrieve.** For each generated image, find the most similar training images in a feature space, using a similarity measure.
4. **Inspect.** Review the closest matches to separate real copies from loose resemblance.
5. **Vary the setup.** Study how replication changes with the size of the training set and with how often an image is duplicated.

The abstract does not give every detail of steps 3 to 5. Read the paper before reusing the procedure.

### Visual walkthrough: similarity versus verification

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<div style="width:640px;min-width:640px">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/replication-review-evidence-still.svg" width="640" data-motion-src="../../assets/concept-animations/replication-review-evidence-motion.svg" data-still-src="../../assets/concept-animations/replication-review-evidence-still.svg" alt="Two synthetic image pairs receive similar illustrative scores, 0.91 and 0.90, but review confirms a match only for the first pair.">
</div>
</div>

*Original instructional animation, CC BY-SA 4.0.* The first pair has identical geometric shapes, while the second pair has a different spatial arrangement despite a similar assigned retrieval score. Follow the orange signal from the reference to the score and then to the separate review result. The scores (0.91 and 0.90) are **arbitrarily assigned teaching values**, not computed feature similarities or measured model outputs. A high retrieval score identifies a candidate for inspection; it does not independently establish copying, memorisation, or copyright infringement. The labels describe this constructed example, not a general decision rule or a legal conclusion.

On the MkDocs site, use **Play/Pause** to inspect the sequence; a [static SVG preview](../../assets/concept-animations/replication-review-evidence-still.svg) remains available on GitHub and for reduced motion.

## Results

The abstract reports that some diffusion models, including Stable Diffusion, "blatantly copy" from their training data in specific cases. It also says that training set size affects how often content is replicated, and the body of the paper examines duplication in the training data. The abstract does not give an overall replication rate for any model, so the study should not be read as a measure of how often copying happens in practice.

## Limitations

- **No overall rate.** The abstract does not quantify how often replication occurs, so it cannot show the scale of the problem across all outputs.
- **Limited scope.** The abstract lists the datasets used: Oxford flowers, Celeb-A, ImageNet and LAION. Results may not extend to other models, datasets or prompting styles.
- **Matching is a judgement.** Deciding that two images are copies depends on a similarity threshold and on manual inspection, which can disagree with a legal test for copying.

## Connections

- The companion method, extraction of training images from a trained model, is on the [Extracting training data from diffusion models](diffusion-extraction.md) page.
- Memorisation of training data is the same mechanism that raises privacy questions. See [Privacy and Data Protection](../privacy/index.md).
- Replication also bears on the legal questions about training and output in [Law, Policy & Governance](../governance/index.md).

## Open questions

- How should a replication rate be measured so that results compare across models?
- Does replication of a training image always count as copying in law, or do the facts of each case matter?
- Can deduplication of training data reduce replication without lowering the quality of the model?

## References

### Seminal papers

- Somepalli, G., Singla, V., Goldblum, M., Geiping, J. & Goldstein, T. (2022). Diffusion art or digital forgery? Investigating data replication in diffusion models. arXiv:2212.03860. https://arxiv.org/abs/2212.03860 — The study described on this page, with examples of direct copying and the effect of training set size and duplication.
- Carlini, N. et al. (2023). Extracting training data from diffusion models. arXiv:2301.13188. https://arxiv.org/abs/2301.13188 — A companion study showing that training images can be extracted from trained diffusion models.
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P. & Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. *CVPR*. https://arxiv.org/abs/2112.10752 — The latent diffusion method behind Stable Diffusion, which runs diffusion on compressed image representations.
- Ho, J., Jain, A. & Abbeel, P. (2020). Denoising diffusion probabilistic models. arXiv:2006.11239. https://arxiv.org/abs/2006.11239 — The denoising diffusion formulation that most image diffusion models build on.
- Schuhmann, C. et al. (2022). LAION-5B: An open large-scale dataset for training next generation image-text models. arXiv:2210.08402. https://arxiv.org/abs/2210.08402 — A public dataset of 5.85 billion image-text pairs, one of the sources used to train image models.

### Articles and documentation

- EUR-Lex. *Directive (EU) 2019/790 on copyright and related rights in the Digital Single Market*. https://eur-lex.europa.eu/eli/dir/2019/790/oj/eng — Sets out the text and data mining exceptions and the reservation of rights in Articles 3 and 4, which frame when training copies are allowed.
