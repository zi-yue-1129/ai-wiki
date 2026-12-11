---
related:
- theory/paradigms/unsupervised/density-and-generative-models/generative-models
- theory/models/multimodal
- theory/models/speech
- society/governance
- society/economics
aliases:
  - 藝術
  - 創意
---

# Art, Media & Creativity

## Tools by medium

| Medium | Capabilities | Examples |
|---|---|---|
| Images | Text-to-image, editing, inpainting, style transfer, upscaling | Midjourney, DALL·E / GPT image generation, Stable Diffusion, Flux, Adobe Firefly, Imagen |
| Video | Text/image-to-video, editing, lip-sync, avatars | Sora, Veo, Kling, Runway, Pika |
| Music and audio | Song generation, stem separation, mastering, voice | Suno, Udio, MusicGen, ElevenLabs |
| Writing | Drafting, editing, brainstorming, interactive fiction | LLM assistants |
| 3D and games | Asset generation, texturing, animation | 3D generative models, motion-capture-from-video |
| Design | Layouts, logos, UI mock-ups | Design tools with generative features |
| Film and VFX | Rotoscoping, de-ageing, previsualisation, dubbing | Studio pipelines |

## Image inpainting with diffusion

RePaint (Lugmayr et al., 2022) adapts a pretrained unconditional DDPM at inference time rather than training a new model for a particular mask.[^repaint] Two operations explain how it uses the observed image and why sampling need not be a strictly decreasing sequence of noise indices.

### Merge the known and missing regions

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/repaint-mask-merge-still.svg" width="640" data-motion-src="../../assets/concept-animations/repaint-mask-merge-motion.svg" data-still-src="../../assets/concept-animations/repaint-mask-merge-still.svg" alt="At a common noise level, the mask retains the known region from the noised observation and the missing region from a DDPM reverse sample. Two moving markers lead to a merged sample with both regions.">
</div>

*Original instructional animation, CC BY-SA 4.0.* At each illustrated reverse step, the known pixels are sampled from the forward-noised observation at the appropriate destination noise level, and the missing region is sampled from the DDPM reverse transition. The mask selects complementary regions, producing one sample for the next operation. The known region is not pasted in clean at every noisy intermediate step. Green and orange represent the source of each region, not actual pixel intensities; the diagram is schematic, not a model output. The selected missing-region content is a plausible completion, not a verified recovery of the original.

Notice that matching the noise level does not make the two regions independent of one another in subsequent steps. The next reverse-model call reads the entire merged sample, so the known region can influence the generated region through the network's spatial context. The mask determines which sampled values are retained, not which pixels the denoising network is allowed to read.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/repaint-mask-merge-still.svg).

### Resampling: revisit a noise level

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" role="region" aria-label="Horizontally scrollable instructional diagram" tabindex="0">
<img data-source-asset-urls style="width:640px;min-width:640px;max-width:none;height:auto" src="../../assets/concept-animations/repaint-resampling-path-still.svg" width="640" data-motion-src="../../assets/concept-animations/repaint-resampling-path-motion.svg" data-still-src="../../assets/concept-animations/repaint-resampling-path-still.svg" alt="A toy noise-index schedule visits 4, 3, 2, 3, 2, 1, 0. A dashed upward segment adds noise from index 2 to 3 before repeating a reverse step. The remaining segments denoise.">
</div>

*Original instructional animation, CC BY-SA 4.0.* The progressively revealed trace follows a simplified schedule: 4 → 3 → 2 → 3 → 2 → 1 → 0. The dashed upward segment is a forward diffusion transition that adds noise; the repeated reverse step then conditions on the observation again. RePaint uses such resampling to give the model more opportunity to harmonise the generated region with known content. This can require additional model evaluations. The indices and equal horizontal spacing are illustrative, not the paper's default jump schedule, measured runtime or evidence of improved quality in this particular example. The line between discrete points represents playback, not continuous-time sampling.

In the toy trace, the first 3 → 2 transition and the second 3 → 2 transition use different sampled states at index 3. The intervening 2 → 3 operation adds fresh noise to the current sample; it is not an undo operation that restores the previous state at index 3. Counting transitions gives five reverse steps and one forward step, compared with four reverse steps for 4 → 3 → 2 → 1 → 0.

On the MkDocs site, use **Play/Pause** and scroll horizontally on narrow screens. GitHub has a [static SVG preview](../../assets/concept-animations/repaint-resampling-path-still.svg).

## Creativity research

- **Is AI creative?** Boden distinguishes combinational, exploratory and transformational creativity (Boden, 2009); most generative AI excels at the first two
- **Human–AI co-creation**: studies find AI ideas can raise individual creativity ratings while reducing the **diversity** of outputs across people (Doshi & Hauser, 2024, *Science Advances*)
- **Computational creativity** is a long-standing research field (AARON, EMI/David Cope)

## Copyright and ownership

Training data and the ownership of AI outputs are being contested in courts and legislatures in several countries, and the rules are still unsettled. Check current rulings and official guidance before relying on any specific position.

## Provenance and misinformation

- Deepfakes in politics and non-consensual intimate imagery
- **Content credentials** (C2PA), invisible watermarks (SynthID), and platform labelling
- Detection is an arms race and unreliable on its own

## Economic impact on creative work

Demand for some freelance writing and illustration work fell after generative AI releases (Hui et al., 2024), while other creators use AI to expand output. See [Economics & Work](../../society/economics/index.md).

## Key methods

Three methods underlie most image and video generators. Each links to the page that explains it.

- [Denoising diffusion](../../theory/paradigms/unsupervised/density-and-generative-models/diffusion/ddpm.md): a model learns to reverse a gradual noising process (Ho et al., 2020).
- [Latent diffusion](../../theory/paradigms/unsupervised/density-and-generative-models/diffusion/latent-diffusion.md): runs diffusion in a compressed latent space, which makes high-resolution image generation practical (Rombach et al., 2022).
- [Classifier-free guidance](../../theory/paradigms/unsupervised/density-and-generative-models/diffusion/classifier-free-guidance.md): steers samples toward a text prompt without a separate classifier (Ho & Salimans, 2022).

## References

### Seminal papers

- Ho, J., Jain, A. & Abbeel, P. (2020). Denoising Diffusion Probabilistic Models. NeurIPS. https://arxiv.org/abs/2006.11239 — The DDPM paper behind the diffusion method page linked above.
- Rombach et al. (2022). High-Resolution Image Synthesis with Latent Diffusion Models. arXiv. https://arxiv.org/abs/2112.10752 — Latent diffusion, which runs diffusion in a compressed space.
- Ho & Salimans (2022). Classifier-Free Diffusion Guidance. arXiv. https://arxiv.org/abs/2207.12598 — Steers diffusion samples toward a prompt without a separate classifier.
- Doshi & Hauser (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*. https://doi.org/10.1126/sciadv.adn5290 — Finds AI ideas raise individual creativity but reduce diversity across writers.
- Boden (2009). Computer Models of Creativity. *AI Magazine*. https://doi.org/10.1609/aimag.v30i3.2254 — Review of computational creativity, including the three kinds of creativity.
- Epstein et al. (2023). Art and the science of generative AI. *Science*. https://doi.org/10.1126/science.adh4451 — Overview of generative AI in art and what it changes for creators.

- Lugmayr, A. et al. (2022). RePaint: Inpainting using Denoising Diffusion Probabilistic Models. CVPR. https://arxiv.org/abs/2201.09865 — Conditions a pretrained unconditional DDPM on known pixels during sampling and uses forward-noise jumps to revisit reverse steps.

### Articles and documentation

- Hui et al. (2024). The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market. *Organization Science*. https://doi.org/10.1287/orsc.2023.18441 — Online labour market study of how generative AI affected freelance demand.

[^repaint]: Lugmayr et al. (2022), [RePaint](https://arxiv.org/abs/2201.09865), Sections 4.1–4.2 — Derives the known-region sampling and mask merge, then describes forward diffusion and repeated reverse sampling to reconcile the regions.
