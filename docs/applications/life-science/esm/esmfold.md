---
status: complete
last_reviewed: 2026-10-28
related:
  - theory/models/transformer
aliases:
  - ESMFold
  - ESM Metagenomic Atlas
  - 單序列結構預測
---

# ESMFold (Lin et al., 2023)

ESMFold predicts a protein's three-dimensional structure from a single amino-acid sequence. It adds a folding head to [ESM-2](esm-2.md), so the language model's representations feed directly into a structure predictor. It needs no alignment of related sequences, which makes it the fast, sequence-only option in the [Life Sciences](../index.md) overview.

## Overview

Structure predictors such as [AlphaFold 2](../alphafold-2.md) search sequence databases to build a multiple sequence alignment before they predict. That search takes time and fails when a protein has few relatives. ESMFold takes one sequence as input and returns coordinates and confidence scores after iterative refinement, without searching for related sequences at inference time.

## Key concepts

- **Single-sequence prediction**: the input is one sequence, with no alignment.
- **Folding block**: a block that alternates between updating a sequence representation and a pairwise representation of residues.
- **Recycling**: the output is fed back into the blocks. The preprint uses three recycling steps.
- **Confidence**: the model outputs a predicted confidence for the structure along with the coordinates.
- **Atlas**: a database of predicted structures, built by running the model over a large set of sequences.

## Algorithm

1. Encode the sequence with [ESM-2](esm-2.md), which gives a representation for each residue.
2. Pass the representations through a stack of folding blocks. Each block updates the sequence representation and the pairwise representation.
3. Pass the output to an equivariant transformer structure module, which produces atomic coordinates.
4. Repeat the trunk and structure steps for three recycling steps, then output the structure and its predicted confidences.

## Visual walkthrough: sequence and pair feature exchange

<div class="concept-motion-scroll" role="region" tabindex="0" aria-label="Complete diagram; focus and use arrow keys to scroll horizontally" style="max-width:100%;overflow-x:auto">
<img data-source-asset-urls src="../../../assets/concept-animations/esmfold-sequence-pair-exchange-still.svg" data-motion-src="../../../assets/concept-animations/esmfold-sequence-pair-exchange-motion.svg" data-still-src="../../../assets/concept-animations/esmfold-sequence-pair-exchange-still.svg" alt="ESMFold folding block: pair features bias sequence attention, sequence features update the pair state, and two highlighted pair entries contribute to a third in an illustrative triangle update" width="640" height="360" style="width:640px;min-width:640px;max-width:none;height:auto;display:block" />
</div>

*Original instructional animation (CC BY-SA 4.0).* Even without an input MSA, the folding trunk maintains one feature vector per residue and one feature vector per ordered residue pair. The first moving marker depicts the pair-derived attention bias; the next depicts the sequence-to-pair update. In the illustrative outgoing triangular update, the two teal cells (row 1, column 3 and row 2, column 3) contribute to the orange cell (row 1, column 2), via the shared third residue. The two contributions are shown separately for visibility, not as the implementation's execution schedule. The full operation aggregates across intermediate residues and includes learned projections and gates; the block also performs other pair updates and transitions. The four residues and coloured cells represent tensor structure and dependency only, not measured features, distances, contact probabilities or a folded protein. See Fig. 2 of [Lin et al. (2023)](https://doi.org/10.1126/science.ade2574).

Use the MkDocs Play/Pause control; scroll horizontally on phones to inspect the full canvas, or open the [GitHub-readable static preview](../../../assets/concept-animations/esmfold-sequence-pair-exchange-still.svg).

## Results

- **Speed**: the preprint reports that ESMFold runs about 6 times faster than one AlphaFold2 model on a 384-residue protein, and up to about 60 times faster on shorter sequences.
- **Atlas**: the authors fold more than 617 million sequences from the MGnify90 database. About 225 million of the predictions pass a high-confidence threshold (pLDDT and pTM both above 0.7).
- Accuracy numbers on benchmark test sets are reported in the paper and are not restated here.

## Limitations

- The speed and accuracy figures come from the preprint. The published *Science* version should be checked for the final numbers.
- Atlas entries are computational predictions. High confidence means the model is confident, not that the structure has been confirmed experimentally.
- Accuracy depends on how much the language model has learned about the protein. Proteins with few relatives in the training data are the hardest case (an inference, not a claim from the paper).

## Connections

- [ESM-2](esm-2.md): the language model that ESMFold is built on.
- [AlphaFold 2](../alphafold-2.md): the alignment-based predictor that ESMFold is compared with on speed.
- [RFdiffusion](../rfdiffusion/index.md): a design tool that uses a structure predictor, RoseTTAFold, rather than a language model.
- Brain and mind: no direct connection. The method works on sequences and structures, not on neural data.

## Applications

- **Metagenomic structure atlas**: ESMFold made it possible to predict structures for many proteins from environmental sequences that have no experimental structures.
- **Rapid screening**: a fast single-sequence predictor suits settings where many sequences need a first structural estimate before a slower method or an experiment.

## Open questions

- How accurate single-sequence prediction is for proteins with few relatives, and for complexes of several chains.
- How to judge which atlas predictions are reliable enough for experimental follow-up.

## References

### Seminal papers

- Lin et al. (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model. *Science*. https://doi.org/10.1126/science.ade2574 — The published version, introducing ESMFold and the ESM Metagenomic Atlas.
- Lin et al. (2022). Evolutionary-scale prediction of atomic level protein structure with a language model. *bioRxiv*. https://doi.org/10.1101/2022.07.20.500902 — The preprint behind the speed and atlas figures summarised on this page.
- Jumper et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature*. https://doi.org/10.1038/s41586-021-03819-2 — AlphaFold 2, the alignment-based predictor ESMFold is compared with.
- Rives et al. (2021). Biological structure and function emerge from scaling unsupervised learning to 250 million protein sequences. *PNAS*. https://doi.org/10.1073/pnas.2016239118 — The earlier ESM work on language models trained on protein sequences.
- Vaswani et al. (2017). Attention Is All You Need. NeurIPS 2017. https://proceedings.neurips.cc/paper/7181-attention-is-all-you-need — Introduces the transformer architecture behind the language model.
