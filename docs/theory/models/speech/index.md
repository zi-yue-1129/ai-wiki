---
related:
- brain-mind/bci
- theory/models/multimodal
---

# Speech & Audio

## Tasks

| Task | Description | Models / tools |
|---|---|---|
| Automatic speech recognition (ASR) | Speech → text | Whisper, wav2vec 2.0, Conformer, Paraformer |
| Text-to-speech (TTS) | Text → speech | Tacotron, FastSpeech, VITS, neural-codec language models (VALL-E style) |
| Voice conversion / cloning | Change speaker identity | RVC, zero-shot TTS |
| Speaker recognition and diarisation | Who spoke when | pyannote |
| Speech enhancement | Denoising, dereverberation | Demucs and others |
| Music generation | Text or melody → music | MusicLM, MusicGen, Suno, Udio, etc. |
| Source separation | Isolate vocals, instruments | Demucs |
| Sound event detection | Gunshots, glass breaking, birdsong | PANNs, BirdNET |
| Spoken dialogue models | Real-time end-to-end voice conversation | GPT-4o-style omni models, Moshi |

## Key techniques

- **Features**: mel spectrograms, MFCCs — or learn directly from waveforms (wav2vec)
- **Neural audio codecs**: EnCodec and SoundStream compress audio into discrete tokens so language models can "speak" and "compose"
- **End-to-end speech LLMs**: process speech tokens directly, preserving prosody and emotion with lower latency
- **Vocoders**: WaveNet → HiFi-GAN → codec decoders

## Frame alignments in speech recognition

Connectionist temporal classification (CTC) assigns probabilities to transcripts without requiring a label for every encoder frame. A path uses the label alphabet plus a special blank symbol (∅); the collapse map first merges consecutive repeated symbols, then removes blanks.[^ctc]

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-collapse-scan-still.svg" data-motion-src="../../../assets/concept-animations/ctc-collapse-scan-motion.svg" data-still-src="../../../assets/concept-animations/ctc-collapse-scan-still.svg" alt="The frame path A, A, blank, A, B is scanned from left to right. Only frames one, four and five emit labels, giving AAB." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-collapse-scan-still.svg)

The moving marker carries emitted labels into the transcript. The second frame repeats A, so it emits nothing; the blank at frame three separates the next A from the previous run. Removing blanks before merging repeats would incorrectly produce AB. The blank is not a word separator or a literal output character.

### Why greedy decoding can disagree with the best transcript

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-path-mass-still.svg" data-motion-src="../../../assets/concept-animations/ctc-path-mass-motion.svg" data-still-src="../../../assets/concept-animations/ctc-path-mass-still.svg" alt="Four two-frame paths route their probability masses to two collapsed transcripts. The greedy blank-blank path has mass 36 percent; the three paths for A sum to 64 percent." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-path-mass-still.svg)

For two frames, let each frame give blank probability 0.6 and label A probability 0.4. Given the input, CTC multiplies frame probabilities along a path and sums over all paths that collapse to the same transcript.[^ctc] The four paths have masses 0.36, 0.24, 0.24 and 0.16. Greedy framewise decoding selects blank-blank, hence an empty transcript. The three paths for A instead sum to 0.64, exceeding the empty transcript's 0.36. The animation accumulates exact path masses upon arrival; its intermediate sums are not a normalized transcript distribution. Practical CTC training uses forward-backward dynamic programming rather than enumerating paths, and decoding may use prefix beam search.

Both are constructed teaching examples, **not recognizer measurements**. On MkDocs, use the existing Play/Pause control and focus the diagram to scroll horizontally on narrow screens. GitHub and reduced-motion users have a static fallback. Original CC BY-SA 4.0 artwork.

### Forward recursion: sum compatible alignments without enumeration

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-forward-lattice-still.svg" data-motion-src="../../../assets/concept-animations/ctc-forward-lattice-motion.svg" data-still-src="../../../assets/concept-animations/ctc-forward-lattice-still.svg" alt="Three forward-lattice columns propagate mass over the leading blank, A and trailing blank states. The terminal A and trailing blank masses sum to 0.688." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-forward-lattice-still.svg)

For target A, expand the state sequence to (blank, A, blank). With each frame assigning probabilities 0.6 to blank and 0.4 to A, initialize the forward masses to (0.6, 0.4, 0). In this example a transition can stay in its state or advance by one. With zero-based state indices, each new mass is[^ctc]

$
\alpha_t(s)=p_t(l'_s)\big(\alpha_{t-1}(s)+\alpha_{t-1}(s-1)\big).
$

Out-of-range states contribute zero. For example, at frame three the A state receives $(0.36+0.4)0.4=0.304$; the trailing blank receives $(0.4+0.24)0.6=0.384$. The leading blank represents an unfinished alignment, so it does not contribute to the final target probability: $P(A\mid x)=0.304+0.384=0.688$. The moving dots indicate predecessor contributions, not equally weighted paths; numerical cells update after the contributions arrive. These unpruned prefix masses need not sum to one because paths incompatible with the target are excluded.

### Repeated labels and the skip transition

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-repeat-skip-still.svg" data-motion-src="../../../assets/concept-animations/ctc-repeat-skip-motion.svg" data-still-src="../../../assets/concept-animations/ctc-repeat-skip-still.svg" alt="The AB target allows a direct transition from A to B across the intervening blank. The AA target blocks that skip, so a third frame is needed to emit the second A." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-repeat-skip-still.svg)

For longer targets, the forward recursion also permits advancing by two states when the destination is nonblank and differs from the label two states earlier. The additional predecessor term is then $\alpha_{t-1}(s-2)$.[^ctc] The diagram isolates this local transition, omitting self-loops and the leading and trailing blanks. AB can be aligned in two frames, but AA needs at least three (A, blank, A); skipping the blank would merge both A labels. For a nonempty target of length $U$, the minimum feasible frame count is $U$ plus the number of adjacent equal label pairs. This is a feasibility condition, not a decoding heuristic.

Both animations use constructed examples rather than model measurements. Use the site's Play/Pause control and focus the diagram to scroll on narrow screens. Static previews preserve the final states. Original CC BY-SA 4.0 artwork.

### Forward-backward alignment posterior

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-alignment-posterior-still.svg" data-motion-src="../../../assets/concept-animations/ctc-alignment-posterior-motion.svg" data-still-src="../../../assets/concept-animations/ctc-alignment-posterior-still.svg" alt="At frame two, three forward masses multiply their suffix probabilities. The two blank state masses combine to 41.86 percent; A has posterior 58.14 percent." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-alignment-posterior-still.svg)

Training needs the distribution over alignments compatible with the target, not merely the framewise prediction. Let $\beta^+_t(s)$ be the suffix probability after frame $t$ given state $s$ (excluding the current emission). Then $\alpha_t(s)\beta^+_t(s)$ is the joint mass of compatible paths passing through that state. This convention excludes the duplicated current emission in the original paper's backward variable.[^ctc]

For the preceding three-frame target A example, frame two has forward masses $(0.36,0.40,0.24)$ and suffix probabilities $(0.4,1,0.6)$. Their products are $(0.144,0.400,0.144)$, summing to $P(A\mid x)=0.688$. Normalize by this total and sum over states emitting the same symbol: the posterior occupancy of A is $0.400/0.688\approx0.5814$ and blank is $0.288/0.688\approx0.4186$. The original frame probabilities were 0.4 and 0.6 respectively. For softmax logits, the gradient of the negative log-likelihood is frame probability minus posterior occupancy, so the A logit gradient here is about −0.1814. This is a soft alignment signal, not a hard frame label.

### Prefix decoding: repeated emissions have two destinations

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-prefix-repeat-still.svg" data-motion-src="../../../assets/concept-animations/ctc-prefix-repeat-motion.svg" data-still-src="../../../assets/concept-animations/ctc-prefix-repeat-still.svg" alt="The blank-ending mass 0.24 for prefix A sends 0.096 to AA when emitting A; the nonblank-ending mass 0.40 sends 0.160 to the unchanged A." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-prefix-repeat-still.svg)

Prefix search groups paths by collapsed prefix but must distinguish their blank-ending and nonblank-ending masses. For the two-frame prefix A, these are 0.24 (A, blank) and 0.40 (blank, A or A, A). Appending A with probability 0.4 adds 0.096 to prefix AA from the blank-ending paths, but 0.160 to unchanged prefix A from the nonblank-ending paths. The same emitted label therefore has two distinct destinations. The diagram isolates these contributions, not the complete beam update: appending blank and extending the empty prefix also contribute to the next frame. Without pruning, the full third-frame masses are empty 0.216, A 0.688 and AA 0.096. Beam search merges contributions before ranking and pruning; the finite beam need not preserve all probability mass.[^ctc-prefix]

These are constructed examples, not recognizer measurements. On MkDocs use Play/Pause; focus the diagram to scroll on narrow screens. Static fallbacks show the final states. Original CC BY-SA 4.0 artwork.

[^ctc-prefix]: Hannun, A. Y., Maas, A. L., Jurafsky, D. & Ng, A. Y. (2014). First-pass large vocabulary continuous speech recognition using bi-directional recurrent DNNs. https://arxiv.org/abs/1408.2873

[^ctc]: Graves, A., Fernández, S., Gomez, F. & Schmidhuber, J. (2006). Connectionist temporal classification. ICML, section 3.1 and 4.1. https://doi.org/10.1145/1143844.1143891

### Log-space forward update: avoid probability underflow

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-logsumexp-step-still.svg" data-motion-src="../../../assets/concept-animations/ctc-logsumexp-step-motion.svg" data-still-src="../../../assets/concept-animations/ctc-logsumexp-step-still.svg" alt="Log predecessor masses minus 1000 and minus 1002 are shifted to zero and minus two; stable summation and log emission give minus 1000.873." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-logsumexp-step-still.svg)

For numerical stability, the [PyTorch CPU CTC implementation](https://github.com/pytorch/pytorch/blob/main/aten/src/ATen/native/LossCTC.cpp) evaluates the forward recurrence in log space. With two allowed predecessor log masses $a,b$ and current emission log probability $q$, the updated log mass is $q+m+\log(\exp(a-m)+\exp(b-m))$, where $m=\max(a,b)$. For a constructed $a=-1000,b=-1002,q=-1$, direct exponentiation underflows to zero in binary64, but the shifted exponentials are $1$ and approximately $0.1353$. The predecessor log-sum is approximately $-999.8731$; adding the emission gives $-1000.8731$. The animation reveals the shifted terms before restoring the maximum and applying the emission. When every allowed predecessor has log mass $-\infty$, the result remains $-\infty$; handle this case before subtracting the maximum. This is a numerical implementation of summing compatible paths, not a change to the CTC objective or the only valid stabilization method.

### Prefix beam pruning: discarded mass cannot return

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-beam-pruning-still.svg" data-motion-src="../../../assets/concept-animations/ctc-beam-pruning-motion.svg" data-still-src="../../../assets/concept-animations/ctc-beam-pruning-still.svg" alt="Width one discards A after frame one, leaving candidate masses 0.33 for empty and 0.22 for A at frame two; width two accumulates 0.67 for A and returns A." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-beam-pruning-still.svg)

Consider acoustic-only prefix search with alphabet consisting of blank and A, no language model or length bonus.[^ctc-prefix] The blank probabilities are 0.55 and 0.60 at frames one and two. With width one, the first-frame prefix A (mass 0.45) is pruned; extending the empty prefix yields empty with mass $0.55\times0.60=0.33$ and A with mass $0.55\times0.40=0.22$. Their total mass before the second pruning is 0.55, so empty wins. With width two, both first-frame prefixes survive; the colored segments for A at frame two accumulate 0.22 (blank then A), 0.27 (A then blank) and 0.18 (A then A). Thus A wins with mass 0.67 versus empty at 0.33. The displayed mass totals refer to candidates before final pruning, not a renormalized distribution. Width two is exact for this tiny example, not a universal guarantee; a larger beam retains more candidates but may still discard probability mass. Unlike greedy decoding, the prefix search merges compatible extensions before pruning.

Both animations are original CC BY-SA 4.0 artwork with constructed numbers, not model measurements. Use Play/Pause on MkDocs and focus the diagram to scroll horizontally on narrow screens. The static previews retain the completed computation and both beam outcomes.

### Impossible alignments: zeroing infinite losses

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-zero-infinity-still.svg" data-motion-src="../../../assets/concept-animations/ctc-zero-infinity-motion.svg" data-still-src="../../../assets/concept-animations/ctc-zero-infinity-still.svg" alt="With two frames AA has zero compatible path mass and infinite loss, while A has mass 0.75. The zero-infinity option replaces the impossible sample's loss and gradient with zero." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-zero-infinity-still.svg)

With two frames and blank/A probabilities of 0.5 at each frame, target AA cannot be aligned (it needs at least three frames, including a separating blank). Its probability is zero and its negative log-likelihood is infinite. Target A has three compatible paths with total mass 0.75, giving loss $-\log(0.75)\approx0.288$. PyTorch's [CTCLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CTCLoss.html) with `zero_infinity=True` replaces infinite losses and their associated gradients with zero, leaving the finite example unchanged before reduction. This is not a repair of the alignment, nor does it remove the invalid sample from the batch mean. Inspect effective input lengths after subsampling and repeated target labels rather than treating zero loss as success.

### Batch reduction: divide by target length before averaging

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-loss-reduction-still.svg" data-motion-src="../../../assets/concept-animations/ctc-loss-reduction-motion.svg" data-still-src="../../../assets/concept-animations/ctc-loss-reduction-still.svg" alt="Two raw losses 2 and 6 with target lengths 1 and 2 become 2 and 3 after division. Their batch mean is 2.5, unlike the raw sum 8 or global ratio 8/3." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-loss-reduction-still.svg)

For positive target lengths $U_b$ and per-sample negative log-likelihoods $L_b$, PyTorch's default `reduction='mean'` first divides each loss by its own target length, then averages over the batch: $B^{-1}\sum_b L_b/U_b$. This is distinct from `sum` ($\sum_b L_b$), `none` (the vector of losses), and a global token-normalized ratio $\sum_b L_b/\sum_b U_b$. The constructed losses 2 and 6 with lengths 1 and 2 yield normalized values 2 and 3, mean 2.5, sum 8 and global ratio $8/3$. The mean scales each sample's raw loss gradient by $1/(BU_b)$ in this positive-length case. The example does not cover empty targets. See the [PyTorch API documentation](https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CTCLoss.html).

Both animations use artificial probabilities or losses, not model measurements. Original CC BY-SA 4.0 artwork; use the site's Play/Pause control and focus the diagram to scroll horizontally on narrow screens. Static previews preserve the final calculations.

### Forced alignment: maximize a path instead of summing all paths

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-max-sum-alignment-still.svg" data-motion-src="../../../assets/concept-animations/ctc-max-sum-alignment-motion.svg" data-still-src="../../../assets/concept-animations/ctc-max-sum-alignment-still.svg" alt="Six compatible paths for target A enter a running maximum and sum. The maximum is 0.336 for blank A blank, but the total mass is 0.832." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-max-sum-alignment-still.svg)

For a fixed transcript, a maximum-probability forced alignment chooses one compatible frame path, whereas CTC training sums the probabilities of all compatible paths.[^ctc] With probabilities of A equal to 0.2, 0.7 and 0.4 at the three frames (the remaining probability is blank), the six compatible paths for A contribute 0.036, 0.084, 0.056, 0.096, 0.336 and 0.224 in the displayed order. The best path is blank, A, blank with mass 0.336; the transcript probability is 0.832. Even the best alignment accounts for only about 40.4% of the conditional alignment mass. The left bars use their own common scale; both right bars share a probability scale. The bars grow after each contribution is revealed; the numbers update at the end of each growth. The enumeration illustrates the distinction, not an efficient implementation: a max-product dynamic program over the CTC state graph can recover a best path by keeping backpointers instead of summing predecessors. See the [TorchAudio forced alignment tutorial](https://docs.pytorch.org/audio/2.7.0/tutorials/forced_alignment_tutorial.html) for a trellis/backtracking example. A best path is not the soft posterior used by the training loss and is conditional on the supplied transcript, not unconstrained decoding.

### Valid input lengths: exclude padded frames from the CTC objective

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/ctc-input-length-mask-still.svg" data-motion-src="../../../assets/concept-animations/ctc-input-length-mask-motion.svg" data-still-src="../../../assets/concept-animations/ctc-input-length-mask-still.svg" alt="Two batch items padded to three frames have valid lengths two and three. Their CTC losses are 0.4463 and 0.3740, with third-frame A logit gradients zero and minus 0.0419." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/ctc-input-length-mask-still.svg)

The [PyTorch CTCLoss API](https://docs.pytorch.org/docs/stable/generated/torch.nn.CTCLoss.html) accepts per-sample `input_lengths` to exclude trailing padded frames. These are lengths at the CTC input (after any encoder subsampling), not raw waveform sample counts. Consider two batch items both stored with three frames, target A, and blank/A probabilities 0.6/0.4 at every frame. For valid lengths two and three, the compatible masses are 0.64 and 0.688, with losses approximately 0.4463 and 0.3740. The green scan stops at each valid boundary. The direct gradient of the unreduced loss with respect to the third-frame A logit is zero for the short item, but $0.4-0.304/0.688\approx-0.0419$ for the long item. Padding is excluded, not treated as an obligatory blank emission. This statement concerns the CTC input logits; it does not guarantee that earlier encoder activations at padded positions cannot influence valid frames through other operations.

Both diagrams use constructed probabilities, not model measurements. Original CC BY-SA 4.0 artwork; use Play/Pause on MkDocs and focus the diagram to scroll on narrow screens. Static previews preserve the final calculations.

## Self-supervised speech representations: wav2vec 2.0

### Masked context and unmasked targets

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-mask-target-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-mask-target-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-mask-target-still.svg" alt="A four-position latent sequence splits into two branches. The context input replaces positions two and three with the same learned mask vector, while the quantizer receives the original sequence. The context output c2 and quantized target q2 meet for comparison." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-mask-target-still.svg)

The convolutional feature encoder produces latent vectors $z_t$. During pre-training, spans of these vectors are replaced by a shared learned mask vector before the Transformer context network, but the quantizer receives the original, unmasked vectors. In the illustrated example, positions two and three are masked in the context input, while the positive target $q_2$ still comes from $z_2$. The context representation $c_2$ is trained to distinguish its positive quantized target from distractors using cosine similarity and a contrastive loss. In the original paper, distractors are sampled from other masked positions of the same utterance; the diagram shows only the positive comparison, not all candidates or the diversity loss.[^wav2vec]

The split is at the feature-encoder output, not at raw waveform samples. Masking does not mean replacing the target with the mask vector. Both branches participate in the self-supervised training objective; this diagram is not a stop-gradient prescription. After pre-training, speech recognition fine-tuning uses the context network with a task-specific output projection and CTC loss.[^wav2vec]

### Product quantization: select, concatenate, project

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-product-quantization-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-product-quantization-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-product-quantization-still.svg" alt="Two three-entry codebooks select their second and third entries respectively, yielding vectors [1, 0] and [0, 2]. The vectors concatenate into four coordinates and a linear projection produces q." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-product-quantization-still.svg)

The quantizer selects one entry from each of $G$ learned codebooks, each containing $V$ entries, using hard Gumbel-softmax with a straight-through estimator during pre-training. It concatenates the selected vectors and applies a learned linear projection to obtain $q_t$. The schematic uses two codebooks with three entries each: selecting indices 2 and 3 (one-based) yields $(1,0)$ and $(0,2)$, hence the concatenated vector $(1,0,0,2)$. The projection output is not assigned a numeric value because no projection weights are specified.[^wav2vec]

There are $V^G$ possible index tuples (nine in the toy example). This is a combinatorial capacity, not the number of distinct projected vectors guaranteed by training or the number of observed speech units. Different tuples may coincide after projection; the diversity objective encourages codebook usage, but does not guarantee uniform usage of the joint tuples. The animation depicts hard selections and concatenation, not the Gumbel sampling or surrogate backward gradient.

Both diagrams use constructed examples, not model measurements. Use the site's Play/Pause control; focus the diagram to scroll on narrow screens. The static fallback shows the completed computation. Original CC BY-SA 4.0 artwork.

[^wav2vec]: Baevski, A., Zhou, H., Mohamed, A. & Auli, M. (2020). *wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations*. NeurIPS, sections 2 and 3. https://arxiv.org/abs/2006.11477

### Contrastive loss: normalize over the candidate set

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-contrastive-normalization-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg" alt="Three candidate logits 2, 1 and 0 become exponential weights, then probabilities 66.5%, 24.5% and 9.0%. The positive negative log-probability is 0.408." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-contrastive-normalization-still.svg)

For a masked position, the context representation is compared with its quantized positive and sampled distractors. For a toy cosine-similarity vector $(0.6,0.3,0)$ and contrastive temperature $\kappa=0.3$, the logits are $(2,1,0)$. Exponentiating and dividing by the shared sum gives $(0.6652,0.2447,0.0900)$ (rounded). The positive loss is $-\log(0.6652)\approx0.408$. The denominator includes the positive as well as both negatives. These are candidate probabilities at one masked position, not a distribution over the codebook or vocabulary. The contrastive temperature is distinct from the Gumbel-softmax temperature used in quantization.[^wav2vec]

### Diversity loss: entropy of the mean, not mean entropy

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-diversity-mean-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-diversity-mean-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-diversity-mean-still.svg" alt="Two batches have equally confident per-frame selection distributions. Averaging two identical 90/10 distributions gives entropy 0.325; averaging opposite 90/10 and 10/90 distributions gives entropy 0.693." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-diversity-mean-still.svg)

The diversity objective encourages use of each codebook's entries by maximizing the entropy of its batch-averaged selection probabilities, computed from ordinary softmax logits without Gumbel noise or temperature scaling. For one codebook with two entries, compare two frames with probabilities $(0.9,0.1)$ and $(0.9,0.1)$ against two frames with $(0.9,0.1)$ and $(0.1,0.9)$. Both batches have identical per-frame entropy, but their means are $(0.9,0.1)$ and $(0.5,0.5)$, whose entropies are 0.325 and 0.693 nats respectively. The original paper's equation (4) minimizes negative entropy of the mean; its implementation instead uses a normalized perplexity deficit (footnote 2). The two forms favor uniform usage but are not numerically identical objectives. The diagram shows soft marginal probabilities, not counts of hard Gumbel selections or joint codebook combinations.[^wav2vec]

Both are constructed numerical examples, not model measurements. The moving dots represent complete row contributions, not individual sampled entries. Use Play/Pause on MkDocs; focus the diagram to scroll on narrow screens. Static fallbacks show completed computations. Original CC BY-SA 4.0 artwork.

### Feature encoder: receptive field versus hop

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-window-hop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-window-hop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-window-hop-still.svg" alt="Three 400-sample convolutional windows start at 0, 320 and 640 samples; adjacent windows overlap by 80 samples and produce three latent frames." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-window-hop-still.svg)

The original seven convolutional layers use strides (5, 2, 2, 2, 2, 2, 2) and kernel widths (10, 3, 3, 3, 3, 2, 2). Their cumulative stride is 320 samples and their geometric convolutional receptive field is 400 samples, or 20 ms and 25 ms at 16 kHz respectively.[^wav2vec] Without padding or dilation, the illustrated 1,040-sample input yields three outputs with half-open support intervals [0,400), [320,720), [640,1040). Adjacent windows overlap by 80 samples. The scan reveals support geometry, not serial execution, streaming latency, or the full dependency of contextual representations; normalization may also couple positions. The waveform is synthetic.

### Span masking: overlap is counted once

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-mask-overlap-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-mask-overlap-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-mask-overlap-still.svg" alt="Two four-frame spans mask positions 2 through 5 and 4 through 7; the overlapping positions 4 and 5 are counted once, leaving six of eight frames masked." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-mask-overlap-still.svg)

The original method samples distinct start indices without replacement and masks consecutive latent time steps; spans may overlap.[^wav2vec] In this constructed eight-frame example, length-four spans start at positions 2 and 4 (one-based). Their intersection is positions 4 and 5; the union contains six frames rather than eight. The shared learned mask vector replaces each covered position once in the context input, while the quantizer input stays unmasked. The toy 75% coverage is not the original model's measured masking rate; the paper uses span length 10 and start proportion 0.065. The scanning order is illustrative, not an implementation constraint.

Both are schematic teaching examples, not model measurements. Use Play/Pause on MkDocs and focus the diagram for horizontal scrolling; the static fallback shows the completed state. Original CC BY-SA 4.0 artwork.

### Gumbel-softmax: hard selection and the soft temperature

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-gumbel-temperature-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg" alt="Fixed perturbed scores 2, 1, 0 select A at both temperatures. Soft weights change from 50.6%, 30.7%, 18.6% to 86.7%, 11.7%, 1.6%." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-gumbel-temperature-still.svg)

During pre-training, the [Fairseq quantizer](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/gumbel_vector_quantizer.py) uses Gumbel-softmax with a temperature and hard selection. For one group, let $z_i=\ell_i+g_i$ be logits plus a fixed draw of Gumbel noise. The relaxed weights are $p_i=\operatorname{softmax}(z/\tau)_i$ for $\tau>0$, and the hard choice $h$ is the one-hot argmax. The straight-through construction $h-\operatorname{stopgrad}(p)+p$ uses $h$ in the forward pass but differentiates through $p$ in the backward pass.[^wav2vec]

For illustrative perturbed scores (2,1,0), at temperature 2 the relaxed weights are approximately (0.5065,0.3072,0.1863); at 0.5 they are (0.8668,0.1173,0.0159). The hard output stays (1,0,0) because positive temperature scaling preserves the argmax for a fixed draw. The moving bars interpolate between these two computed endpoints; they are not a continuous temperature schedule or measured training gradients. A different noise draw can change the selected entry. The soft weights are not the categorical frequencies of hard samples, and this temperature is distinct from the contrastive logit temperature.

### Contrastive candidates: mask exact positive collisions

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-negative-collision-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-negative-collision-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-negative-collision-still.svg" alt="A positive and an identical negative each have initial probability 46.8%; masking the duplicate gives probabilities 88.1%, 0%, 11.9%." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-negative-collision-still.svg)

Different sampled time indices can produce the same quantized target vector. The [Fairseq wav2vec 2.0 prediction implementation](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) compares each negative vector against the positive elementwise. When all coordinates are equal, it masks the corresponding negative logit (negative infinity in the standard path; a large negative sentinel in the XLA path). It does not mask all negatives with similar meanings or merely high cosine similarity.

For a synthetic candidate set consisting of the positive, one exactly identical negative, and one other negative, suppose the temperature-scaled logits are (2,2,0). The unmasked probability of the positive is $e^2/(2e^2+1)\approx0.4683$. After masking the identical vector the logits become $(2,-\infty,0)$, giving $e^2/(e^2+1)\approx0.8808$ for the positive and zero for the duplicate. The remaining negative receives about 0.1192. The bar transitions are visual interpolation of the probability redistribution, not soft masking in the actual implementation. Pos, Dup and Neg denote the positive, exact duplicate and other negative. This is an artificial example, not observed collision frequency or model performance.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the figure to scroll horizontally at narrow widths. The static previews show the final states.

### Negative sampling: skip the positive index without rejection

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-negative-index-skip-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg" alt="Four raw draws 0, 1, 2 and 3 map to candidate indices 0, 1, 3 and 4; positive index 2 is excluded." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-negative-index-skip-still.svg)

In the [Fairseq within-utterance sampler](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py), consider one unpadded candidate sequence with $N$ entries, $N>1$, and a positive at zero-based index $p$. Draw $u$ uniformly from $\{0,\ldots,N-2\}$ and set $j=u+\mathbb{1}[u\ge p]$. This is a bijection onto the $N-1$ indices other than $p$, so each has probability $1/(N-1)$ per draw. For $N=5$, $p=2$, the diagram reveals the four possible mappings: $0\to0$, $1\to1$, $2\to3$, $3\to4$. The animation enumerates possibilities, not four sequential random draws; independent draws may repeat an index. It does not cover padding, cross-utterance sampling or other candidate configurations.

Excluding an index is not the same as excluding an identical quantized vector at another index. That separate collision mask is illustrated above. The candidate count and indices are schematic, not measurements.[^wav2vec]

### Feature extractor: scale gradients without scaling features

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg" alt="A feature value of 3 passes unchanged from encoder to loss side; an incoming gradient of 4 is multiplied by 0.25 and returns to the encoder as 1." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-feature-gradient-scale-still.svg)

Fairseq applies [GradMultiply](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/grad_multiply.py) after the convolutional feature extractor when its positive feature-gradient multiplier differs from one ([model forward path](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py)). Its custom autograd forward returns the same feature value, $y=x$, but backward returns $\bar x=\alpha\bar y$, where $\bar y$ is the incoming gradient and $\alpha$ is the multiplier. With artificial $x=3$, $\bar y=4$ and $\alpha=0.25$, forward still gives $y=3$ while the gradient reaching the encoder side is $1$. This is a custom backward rule, not the ordinary derivative of an identity operation. The zero-multiplier model path instead runs the feature extractor under no-grad; the figure depicts only a positive multiplier.

Scaling the gradient at this boundary does not scale the downstream features or every downstream parameter gradient. The encoder's parameter gradients also involve its own Jacobian, and its eventual optimizer update need not be proportional to $\alpha$. The figure is a scalar teaching example, not a measured training trajectory or a prescribed multiplier.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the figure to scroll horizontally at narrow widths. The static previews show the completed mappings and forward/backward values.

### Padding masks: propagate valid lengths through the feature encoder

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-padding-mask-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-padding-mask-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-padding-mask-still.svg" alt="Nine valid samples in a padded sequence of fifteen become four valid of seven convolution positions, then two valid of three; the final padding mask is 0, 0, 1." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-padding-mask-still.svg)

The [Fairseq feature-length implementation](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) computes valid output lengths from the number of unpadded waveform samples. For a valid convolution with dilation one, the output length is $L'=\lfloor(L-k)/s\rfloor+1$ when the input is sufficiently long. Apply the formula at every layer rather than scaling a mask by the total stride. In the toy two-layer encoder, the batch tensor has length 15 but the utterance has only 9 valid samples, followed by right padding. With $(k,s)=(3,2)$ then $(2,2)$, the tensor lengths are $15\to7\to3$ and the valid lengths are $9\to4\to2$. The orange outline scans the windows and reveals their output positions; blue marks fully valid convolution windows, not activation magnitudes.

Fairseq marks the last valid feature position and uses a reverse cumulative sum to construct the boolean padding mask: for valid length 2 and feature length 3, the marker is $(0,1,0)$, the reverse cumulative sum in the original order is $(1,1,0)$, and the complement is $(0,0,1)$. Here true means padding, not a self-supervised time mask. The grey positions are still computed by the batched convolution; their values need not be zero. The illustration assumes contiguous right padding, positive output lengths, no internal holes and no later sequence cropping. It models length bookkeeping, not the effect of normalization on feature values or a measured waveform.[^wav2vec]

### Positional convolution: trim the extra position for even kernels

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-position-samepad-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-position-samepad-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-position-samepad-still.svg" alt="A sequence of four features is padded with two zeros on each side. A width-four convolution produces five positions; SamePad discards p4, retaining p0 to p3." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-position-samepad-still.svg)

The standard single-layer [Fairseq positional convolution](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) uses stride one, padding $\lfloor k/2\rfloor$, and grouped channel mixing. For an even kernel $k=2m$ the raw temporal length is $T+2m-k+1=T+1$. For an odd kernel $k=2m+1$ it is $T$. The [SamePad module](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/same_pad.py) in the noncausal path removes only the rightmost output for an even kernel. In the illustration $T=4$, $k=4$, and $m=2$: five windows produce $p_0,\ldots,p_4$, then the rightmost output is discarded. The remaining four positions pass through GELU and can be added elementwise to the original feature sequence. The scan depicts temporal indices, not a trained positional embedding or a causal convolution; the channel dimension, learned weights, GELU and addition are omitted.

Both figures are original CC BY-SA 4.0 artwork. The numbers are schematic, not measurements. Use Play/Pause on MkDocs; focus the figure to scroll horizontally on narrow screens. Static previews show the completed mask and trim result.

### Channel masking: broadcast one mask across time

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-channel-broadcast-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg" alt="A four-by-four feature matrix is masked using channel flags 0, 1, 0, 1. The same two columns become zero in all four rows." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-channel-broadcast-still.svg)

In the [Fairseq wav2vec 2.0 implementation](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py), a channel mask is sampled over the batch and channel axes, then expanded from $(B,C)$ through $(B,1,C)$ to $(B,T,C)$. For a fixed utterance, $x'_{tc}=0$ if channel flag $m_c=1$, and $x'_{tc}=x_{tc}$ otherwise. The toy mask $(0,1,0,1)$ zeros columns 1 and 3 (zero-based) for every time frame. The orange marker traces successive rows only to explain the broadcast; the implementation applies a tensor mask, not a time-dependent resampling loop. Unlike time masking, this operation zeros selected channels rather than replacing whole frames with a learned mask vector. The model can apply channel masking before or after time masking; the illustration isolates the channel-only operation.

### Feature penalty: square before averaging

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-feature-penalty-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-feature-penalty-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-feature-penalty-still.svg" alt="Four signed activations -2, -1, 1 and 2 are squared into 4, 1, 1 and 4; their mean is 2.5." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-feature-penalty-still.svg)

The same [Fairseq model](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) computes the feature penalty as the mean of squared float-converted convolutional activations, before the transpose and layer normalization: $L_f=N^{-1}\sum_i f_i^2$, with $N$ the number of elements of that tensor. In the artificial example $(-2,-1,1,2)$, the squared values are $(4,1,1,4)$ and the mean is $2.5$. Squaring first prevents signed activations from cancelling. The local gradient is $2f_i/N$, before any loss weighting or custom gradient scaling. This penalty is on activations, not parameter weight decay; the code returns it as an extra loss, whose training contribution depends on the criterion configuration. The animated reveal illustrates the reduction, not the execution order of a vectorized kernel.

Both figures are original CC BY-SA 4.0 artwork. All values are schematic, not model measurements. Use Play/Pause on MkDocs; focus the figure to scroll horizontally on narrow screens. Static previews show the completed zero mask and squared-feature reduction.

### Equal mask counts: keep the batch rectangular

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-equal-mask-count-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg" alt="Two six-frame utterances initially have four and two masked positions. A0 and A3 are removed; the selected features gather into rows A1, A4 and B1, B2." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-equal-mask-count-still.svg)

In the [Fairseq mask sampler](https://github.com/facebookresearch/fairseq/blob/main/fairseq/data/data_utils.py), `require_same_masks` reduces larger sets of unique mask positions to the minimum count across the batch, choosing without replacement. With raw sets $S_A=\{0,1,3,4\}$ and $S_B=\{1,2\}$, one possible retained set is $S'_A=\{1,4\}$ and $S'_B=S_B$. Both now have two masked frames. The orange outlines indicate removed mask positions, not deleted waveform samples. The lower rows show the selected context or target features; the feature dimension is omitted. On the non-XLA path, the [wav2vec 2.0 model](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) gathers masked context positions and reshapes to $(B,M,C)$. Equal per-example counts make that reshape preserve example boundaries; even a divisible total alone would not ensure this. The example assumes no additional mask dropout, external masks or padding. Mask positions need not be contiguous after subsampling. The sequential reveal is illustrative, not a prescribed sampling order.

### LayerDrop: bypass a whole encoder layer during training

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-layerdrop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-layerdrop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-layerdrop-still.svg" alt="With scalar toy layers add one, multiply by two, and add four, training skips the middle layer and produces 2, 3, 3, 7. Evaluation executes all layers and produces 2, 3, 6, 10." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-layerdrop-still.svg)

The [Fairseq wav2vec 2.0 encoder](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) draws a random number for each layer; during training it executes the layer when the draw exceeds the configured LayerDrop probability. Otherwise the entire layer is skipped and its input passes through unchanged. In ordinary full-depth evaluation all layers execute. For a toy scalar input 2 and layer functions $f_1(x)=x+1$, $f_2(x)=2x$, $f_3(x)=x+4$, a training pass skipping $f_2$ gives $2\to3\to3\to7$; evaluation gives $2\to3\to6\to10$. The layer decision is shared across the batch in this loop, not a per-token or per-channel activation mask. The example illustrates the forward control flow, not a Transformer block's actual function, inference latency, or an expectation-preserving rescaling rule.

Both animations are original CC BY-SA 4.0 artwork and use constructed examples, not model measurements. Use Play/Pause on MkDocs; focus the figure to scroll on narrow screens. Static previews preserve the completed gather and both layer paths.


### Aligned sequence cropping: preserve feature and mask correspondence

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-aligned-crop-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-aligned-crop-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-aligned-crop-still.svg" alt="Seven feature frames and their padding mask share a four-frame retained prefix; positions 4, 5 and 6 are cropped together." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-aligned-crop-still.svg)

The [Fairseq wav2vec 2.0 forward path](https://github.com/facebookresearch/fairseq/blob/main/fairseq/models/wav2vec/wav2vec2.py) optionally crops the feature length to a multiple $m>0$ before input projection and masking. It computes $r=T\bmod m$ and, only if $r>0$, removes the last $r$ positions from both the feature tensor and its unmasked clone, as well as the padding mask when present. The new length is $T'=T-r$. With a constructed $T=7$, $m=4$, and padding flags $(0,0,0,0,0,1,1)$, the retained positions are $(0,1,2,3)$ with mask $(0,0,0,0)$. The last valid frame at index 4 is also discarded: this operation aligns tensor lengths, not just padding removal. The moving marker reveals the retained prefix; the actual slice is a single tensor operation. When $r=0$ no crop occurs. Assume a positive retained length in this example.

### Cartesian codebook: enumerate joint negative candidates

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg" data-motion-src="../../../assets/concept-animations/wav2vec-codebook-cartesian-motion.svg" data-still-src="../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg" alt="Two groups with two entries each form four ordered tuples A0 B0, A0 B1, A1 B0 and A1 B1 with joint indices 0 through 3." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/wav2vec-codebook-cartesian-still.svg)

The [Fairseq Gumbel vector quantizer](https://github.com/facebookresearch/fairseq/blob/main/fairseq/modules/gumbel_vector_quantizer.py) enumerates the Cartesian product of $G$ groups with $V$ entries each when sampling optional codebook negatives. A joint tuple $(i_0,\dots,i_{G-1})$ has index $\sum_{g=0}^{G-1}i_g V^{G-1-g}$, so the candidate count is $V^G$, not $GV$. For two distinct groups with two entries each, the four ordered concatenations are $(A_0,B_0)$, $(A_0,B_1)$, $(A_1,B_0)$ and $(A_1,B_1)$, indexed 0 through 3. The orange outlines identify the selected entries before the corresponding tuple appears. For separate group tables, the implementation offsets group-local indices by $gV$ when gathering vectors; this is different from the joint index. The animation enumerates the available tuples, not the order of random draws. The optional codebook-negative path samples joint rows uniformly with replacement, projects them, and appends them to other negatives; exact positive collisions are subsequently masked. It is not the learned distribution of encoder assignments, and the number of stored group entries need not equal the number of joint tuples.

Both figures are original CC BY-SA 4.0 artwork with constructed examples, not model measurements. Use Play/Pause on MkDocs; focus the figure to scroll horizontally on narrow screens. Static previews retain the completed prefix and all four joint combinations.

## Whisper: timestamp-conditioned transcription

### Interleaving timestamps and text

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-interleave-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-interleave-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-interleave-still.svg" alt="Two captions occupy 0.80–4.20 and 6.00–9.60 seconds relative to the current audio window. The decoder emits each start timestamp, caption text and end timestamp in order." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-timestamp-interleave-still.svg)

Unlike CTC frame collapse, Whisper uses an encoder–decoder Transformer to generate output tokens autoregressively, conditioned on the encoded audio and preceding decoder tokens. In timestamp mode, the vocabulary includes time tokens on a 20 ms grid relative to the current audio window; each complete caption has a start token, text tokens, and an end token.[^whisper-timing] The orange cells represent timestamps, blue cells represent caption text (A and B stand for arbitrary token subsequences). For example, the 0.80 s and 4.20 s boundaries correspond to grid indices 40 and 210, not absolute vocabulary IDs. The moving markers show output order, not measured attention alignments or the time at which the model hears or emits speech. The language/task prefix and end-of-transcript token are omitted.

### Timestamp-guided window shift in long audio

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-window-seek-still.svg" data-motion-src="../../../assets/concept-animations/whisper-window-seek-motion.svg" data-still-src="../../../assets/concept-animations/whisper-window-seek-still.svg" alt="A 30-second window starting at 0 ends inside caption B, which spans recording seconds 24 to 34. The next window starts at 24 and ends at 54; B occupies relative seconds 0 to 10." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-window-seek-still.svg)

For long audio, the original method uses timestamp predictions to determine where to place the next 30-second window. Its training format represents a caption that extends beyond a window with its start timestamp alone (no partial caption text), in timestamp mode.[^whisper-timing] In the constructed example, caption A ends at recording time 24 s and B spans 24–34 s. The first window is [0,30), so B is incomplete. Shifting the window start by 24 s gives [24,54), overlapping the first window by 6 s. B is now complete: its relative times 0 and 10 s are converted to absolute times by adding the new window origin, 24 s. The moving outline illustrates repositioning, not continuous model inference. Real decoding can produce inaccurate timestamps and uses additional heuristics; the shift need not be 24 s or always overlap.

Both are constructed teaching examples, not recognizer measurements. Use Play/Pause on MkDocs and focus the diagram to scroll on narrow screens. Static fallbacks show the completed state. Original CC BY-SA 4.0 artwork.

[^whisper-timing]: Radford, A. et al. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. https://arxiv.org/abs/2212.04356 — Sections 2.2–2.3 and Appendix A of the published version.

### Timestamp constraints during decoding

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-rules-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-rules-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-rules-still.svg" alt="Three successive decoder prefixes show the structural timestamp mask. After the 0.80-second opening and text A, 0.80 is masked but 1.00 and 1.20 are not. After closing at 1.00, ordinary text is masked but a new opening at 1.00 is not. After two consecutive timestamps, all timestamps are masked." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-timestamp-rules-still.svg)

The reference implementation's `ApplyTimestampRules` logit filter imposes a structural mask before the group-probability rule.[^whisper-decoding-rules] In this constructed prefix, an opening timestamp of 0.80 s followed by text A cannot be closed at 0.80 s: any subsequent closing timestamp must be strictly greater than the previous opening. If 1.00 s is selected as the closing timestamp, ordinary text tokens are masked at the next step, but a new opening timestamp of 1.00 s (or later) is permitted. After these two consecutive timestamps, the next token cannot be a timestamp. The green check marks mean *not blocked by the illustrated structural rules*, not that a token is guaranteed to be selected or allowed by every other filter. EOT (end of transcript) is not masked by these structural rules; the group rule below can still suppress it. The initial timestamp constraint, other special tokens and the no-timestamps token are omitted.

### Group probability can force a timestamp

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-timestamp-mass-still.svg" data-motion-src="../../../assets/concept-animations/whisper-timestamp-mass-motion.svg" data-still-src="../../../assets/concept-animations/whisper-timestamp-mass-still.svg" alt="After earlier masks, three timestamp candidates have probabilities 19, 17 and 14 percent, and two other tokens have 30 and 20 percent. The timestamp group sums to 50 percent, greater than the best individual other token at 30 percent. After masking non-timestamps, the remaining probabilities are 38, 34 and 28 percent." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-timestamp-mass-still.svg)

The same filter computes the log-sum-exp over the remaining timestamp log-probabilities and compares it with the maximum log-probability over all non-timestamp tokens.[^whisper-decoding-rules] Equivalently, it forces a timestamp if the **sum** of timestamp probabilities is strictly greater than the **maximum individual** non-timestamp probability. Equality does not trigger this rule. In the five-candidate example, 0.19 + 0.17 + 0.14 = 0.50 > 0.30, even though the largest single timestamp probability is only 0.19. All non-timestamp logits are then masked; normalising the remaining timestamp masses gives 0.38, 0.34 and 0.28 (at unit temperature). Actual token selection depends on the decoding strategy and temperature. The accumulated bar updates only when each schematic contribution arrives; all bar lengths use a common scale. This is a decoding heuristic of the referenced implementation, not an extra training objective or measured confidence.

Both animations use constructed examples, not model outputs. Use Play/Pause on MkDocs and focus the figure to scroll horizontally on narrow screens. The static fallback shows the completed calculation. Original CC BY-SA 4.0 artwork.

[^whisper-decoding-rules]: OpenAI, *Whisper reference implementation*, `ApplyTimestampRules` in `whisper/decoding.py`. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/decoding.py#L441 — Timestamp masks and the group-mass comparison at the pinned revision.

### Temperature fallback: retry the same window

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-temperature-fallback-still.svg" data-motion-src="../../../assets/concept-animations/whisper-temperature-fallback-motion.svg" data-still-src="../../../assets/concept-animations/whisper-temperature-fallback-still.svg" alt="Three decoding attempts at temperatures 0, 0.2 and 0.4: compression ratios 3.0, 1.8, 1.5 and average log probabilities −0.5, −1.2, −0.6. The first two trigger retries and the third stops the fallback loop." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-temperature-fallback-still.svg)

The reference transcriber retries the **same** audio window with the next configured temperature if the gzip compression ratio exceeds 2.4 (a repetition heuristic) or the average token log probability is below −1.0, using the default thresholds. At temperature zero, best-of sampling is disabled; at positive temperatures, beam size and patience are removed from the decoding options. In this constructed example, no-speech probability remains 0.10, below its threshold. The first attempt (ratio 3.0, log probability −0.5) fails the compression test; the second (1.8, −1.2) fails the log-probability test; the third (1.5, −0.6) stops retrying. If all configured temperatures fail, the last result is returned, not guaranteed correct. The moving signal represents the evaluation of each attempted result, not inference speed or a modification of an already decoded token sequence.[^whisper-fallback]

### No-speech gating: a confidence override

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-silence-gate-still.svg" data-motion-src="../../../assets/concept-animations/whisper-silence-gate-motion.svg" data-still-src="../../../assets/concept-animations/whisper-silence-gate-still.svg" alt="With no-speech probability fixed at 0.8, a marker traverses average log probabilities −1.6, −1.0 and −0.4. The first two lie in the skip region and the last is kept. The solid vertical boundary belongs to skip; the dashed horizontal boundary belongs to keep." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-silence-gate-still.svg)

The fallback loop and the subsequent segment-skip decision are distinct. With both default thresholds enabled, high no-speech probability ($p_{ns}>0.6$) together with average log probability $\ell<-1.0$ cancels the retry, even if compression triggered it. After fallback, the transcriber skips a window when $p_{ns}>0.6$ unless $\ell>-1.0$ overrides that decision. Thus the post-fallback skip condition is $p_{ns}>0.6$ and $\ell\leq-1.0$. The solid vertical boundary is included in the skip region, but the dashed horizontal boundary at $p_{ns}=0.6$ is excluded. At fixed $p_{ns}=0.8$, the marker passes from −1.6 (skip), through −1.0 (still skip, but no strict low-log-probability retry veto), to −0.4 (keep). Skipping advances the audio seek by the current segment size. This is a heuristic, not a separate trained voice-activity detector or calibrated guarantee of silence. The thresholds can be disabled; the plotted decision regions assume both are enabled.[^whisper-fallback]

Both are artificial numerical examples, not measured recognizer outputs. The trajectory in the second figure sweeps hypothetical scores, not successive observations of real speech. Use Play/Pause on MkDocs; focus the diagram for horizontal scrolling on narrow screens. Static fallbacks show the completed comparison. Original CC BY-SA 4.0 artwork.

[^whisper-fallback]: OpenAI. *Whisper reference implementation*, `transcribe.py`, pinned revision. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/transcribe.py — Default thresholds, temperature fallback and segment skipping.

### Mel filterbank: weighted power aggregation

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-mel-projection-still.svg" data-motion-src="../../../assets/concept-animations/whisper-mel-projection-motion.svg" data-still-src="../../../assets/concept-animations/whisper-mel-projection-still.svg" alt="Three power bins 4, 2 and 6 feed two illustrative Mel filters. The shared middle bin has weight 0.5 in both. The two accumulators reach 5 and 7." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-mel-projection-still.svg)

The pinned Whisper audio frontend computes a Hann-windowed STFT (400 samples, 160-sample hop at 16 kHz), takes squared magnitudes, and projects frequency bins through a Mel filterbank before taking logarithms.[^whisper-frontend] In a small constructed example, power bins $(4,2,6)$ are multiplied by rows $(1,0.5,0)$ and $(0,0.5,1)$, giving Mel energies 5 and 7. The middle frequency contributes 1 to each band; overlapping filters need not partition energy into disjoint bins. Moving dots represent weighted contributions, and the output updates after each arrival. The order is illustrative, not serial execution of the matrix multiplication. These weights are not Whisper's actual Mel filter coefficients.

### Log-Mel: relative dynamic-range floor

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-log-mel-floor-still.svg" data-motion-src="../../../assets/concept-animations/whisper-log-mel-floor-motion.svg" data-still-src="../../../assets/concept-animations/whisper-log-mel-floor-still.svg" alt="Log10 Mel energies 0, minus 5 and minus 10 share a maximum of 0. The floor at minus 8 moves only the weakest entry to minus 8." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-log-mel-floor-still.svg)

The reference frontend first clamps Mel energies to at least $10^{-10}$ and computes $z=\log_{10}(\max(E,10^{-10}))$. It then clips $z$ from below at $\max(z)-8$ (a relative 80 dB power range), taking the maximum over the tensor in the referenced implementation, before applying $(z_{\mathrm{clipped}}+4)/4$.[^whisper-frontend] For illustrative energies $(1,10^{-5},10^{-10})$ with maximum 1, the log values $(0,-5,-10)$ become $(0,-5,-8)$ and the final scaled values are $(1,-0.25,-1)$. Only the third entry changes in the diagram. The animated marker shows clipping, not a gradual physical change in the signal. The relative floor is not the initial absolute energy clamp and is not independent per frequency bin.

Both are constructed examples, not measured model features. Use Play/Pause on MkDocs and focus the diagram to scroll horizontally on narrow screens. Static fallbacks show completed computations. Original CC BY-SA 4.0 artwork.

[^whisper-frontend]: OpenAI. *Whisper reference implementation*, `whisper/audio.py`, pinned revision. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/audio.py — STFT, Mel filterbank projection, logarithm, dynamic-range floor and scaling.

### Centered STFT: why one time frame is removed

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-stft-centered-frames-still.svg" data-motion-src="../../../assets/concept-animations/whisper-stft-centered-frames-motion.svg" data-still-src="../../../assets/concept-animations/whisper-stft-centered-frames-still.svg" alt="Eight input samples with two reflected samples at each edge. A four-sample window advances two samples at a time, forming five frames centered at indices 0, 2, 4, 6 and 8. The last frame is removed." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-stft-centered-frames-still.svg)

The reference frontend uses PyTorch's centered STFT with default reflection padding, followed by `stft[..., :-1]` before computing power.[^whisper-frontend][^whisper-stft] For an isolated 30-second input of 480,000 samples at 16 kHz, a 400-sample FFT and 160-sample hop produce 201 one-sided frequency bins and 3,001 time frames before slicing; removing the last **time** frame gives 3,000. In the illustrative example, eight samples are indexed 0–7, FFT length is 4, and hop is 2. The reflected source indices are 2, 1 on the left and 6, 5 on the right. The moving bar shows four consecutive padded sample positions at each of five centers (0, 2, 4, 6, 8). The fifth frame F4 is formed before it is crossed out; F0–F3 remain. The source indices in the cells are not amplitudes. Intermediate bar positions are visual interpolation, not additional STFT frames. The diagram shows framing rather than Hann weights or Fourier coefficients; the toy ratio is not the model's parameter ratio.

### Encoder temporal stride: two convolutions

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg" data-motion-src="../../../assets/concept-animations/whisper-encoder-temporal-stride-motion.svg" data-still-src="../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg" alt="Six Mel frames pass through two width-three convolutions of strides one and two. Moving markers trace valid input connections through intermediate frames to three output positions. The middle output depends geometrically on five input frames." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-encoder-temporal-stride-still.svg)

The reference audio encoder uses two temporal convolutions with kernel size 3 and zero padding 1; the first has stride 1 and the second stride 2, with GELU after each.[^whisper-encoder] With 3,000 Mel frames, their output lengths are 3,000 and 1,500, respectively. Thus the nominal position spacing changes from 10 ms to 20 ms. For a six-frame example the lengths are 6, 6, 3. Output $z_j$ uses valid intermediate positions $h_{2j-1},h_{2j},h_{2j+1}$ and zero padding for out-of-range positions. Each valid intermediate position in turn receives its three neighboring input positions (including itself), so the interior output $z_1$ has a five-frame geometric input support, $m_0$ through $m_4$. The first and last outputs in this example have smaller valid support due to padding. Blue dots show input-to-intermediate dependencies, then green dots show intermediate-to-output dependencies; edges to zero padding are omitted. This is not a claim about learned weight values, serial execution, the subsequent Transformer's receptive field, or streaming latency.

Both animations are constructed teaching examples, not measured model features. Use Play/Pause on MkDocs and focus the diagram for horizontal scrolling. The static fallback shows the completed frame count or interior convolution support. Original CC BY-SA 4.0 artwork.

[^whisper-stft]: PyTorch. *torch.stft*. https://docs.pytorch.org/docs/stable/generated/torch.stft.html — Centering, reflection padding, one-sided output and frame-count formula.
[^whisper-encoder]: OpenAI. *Whisper reference implementation*, `AudioEncoder` in `whisper/model.py`, pinned revision. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/model.py — Convolutional kernel sizes, strides and padding.

### Decoder KV cache: self-attention grows, cross-attention reuses audio

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-self-cross-cache-still.svg" data-motion-src="../../../assets/concept-animations/whisper-self-cross-cache-motion.svg" data-still-src="../../../assets/concept-animations/whisper-self-cross-cache-still.svg" alt="The first decoder call processes P and A, then calls process B and C one at a time. Self-attention cache length grows from two to three to four, while four cross-attention audio positions remain unchanged." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-self-cross-cache-still.svg)

For one fixed encoded audio window, the pinned implementation caches self-attention and cross-attention keys and values separately in each decoder layer.[^whisper-cache] The first call processes the entire initial token sequence, here P and A. Subsequent calls pass only the last token (B, then C); its projected self-attention K and V are appended to the cached history, growing the length from 2 to 3 to 4. Cross-attention projects the encoder features once, here four illustrative positions, and reuses their K and V in subsequent calls. Queries are still computed and attention still reads the relevant cached keys and values; caching does not eliminate attention computation. Each cell denotes a pair of vectors at one position, not a scalar or physical memory block. The moving marker represents the new self-attention contribution, not the inference latency.

### Beam search: gather cache rows before the next token

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-beam-cache-gather-still.svg" data-motion-src="../../../assets/concept-animations/whisper-beam-cache-gather-motion.svg" data-still-src="../../../assets/concept-animations/whisper-beam-cache-gather-still.svg" alt="Three old self-attention cache rows contain P A, P B and P C. Source indices 2, 0, 0 gather P C, P A and P A. Dashed cells Z, X and Y are selected next tokens not yet cached." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-beam-cache-gather-still.svg)

After scoring candidates and retaining non-EOT continuations, the reference beam decoder gathers each layer's self-attention K and V along the batch/beam axis using the selected source indices.[^whisper-cache] Suppose three old rows encode P A, P B and P C. Selecting continuations P C Z, P A X and P A Y gives source indices [2, 0, 0]. The gathered cached prefixes are P C, P A and P A: row B is dropped and row A is duplicated. The dashed next tokens are already selected but their K and V are not appended until the following decoder call. The animation traces this gather, not a physical copying schedule or a measured beam score. All rows in this example belong to the same audio window; the pinned implementation rearranges the self-attention projections only, not the cross-attention audio cache.

Both are constructed teaching examples, not measured model features or memory usage. Use Play/Pause on MkDocs and focus the figure to scroll horizontally on narrow screens. Static fallbacks show the completed comparison. Original CC BY-SA 4.0 artwork.

[^whisper-cache]: OpenAI. *Whisper reference implementation*, pinned revision: [MultiHeadAttention and cache hooks](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/model.py) and [PyTorchInference and BeamSearchDecoder](https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/decoding.py) — Incremental decoding and beam cache gathering.

### Beam search: route EOT candidates separately

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-beam-eot-routing-still.svg" data-motion-src="../../../assets/concept-animations/whisper-beam-eot-routing-motion.svg" data-still-src="../../../assets/concept-animations/whisper-beam-eot-routing-still.svg" alt="Five leading candidates with scores minus 2.0 through minus 2.8. A EOT and B EOT enter the finished list; B X and A Y fill the two active slots. A Z is not scanned." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-beam-eot-routing-still.svg)

The pinned beam decoder adds the next-token log probability to the cumulative prefix score, considers up to $B+1$ tokens from each of the $B$ active beams, then scans unique candidate sequences in descending cumulative score.[^whisper-cache] The example shows the five leading candidates for $B=2$. A EOT (−2.0) and B EOT (−2.4) enter the newly finished collection; B X (−2.2) and A Y (−2.6) fill the active slots. The scan stops when two non-EOT candidates have been saved, so A Z (−2.8) and a lower-ranked sixth candidate are not scanned. An EOT candidate does not consume an active slot. The decoder subsequently adds newly finished candidates to a persistent collection up to its capacity (rounded beam size times patience); global decoding completion is a separate condition requiring enough finished candidates for every audio item, or another loop termination condition. The animated dots show candidate routing rather than measured execution order or timing.

### Final ranking: length normalization can reverse the winner

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/whisper-final-length-rank-still.svg" data-motion-src="../../../assets/concept-animations/whisper-final-length-rank-motion.svg" data-still-src="../../../assets/concept-animations/whisper-final-length-rank-still.svg" alt="A B has cumulative log probability minus 2 and length 2; C D E F has minus 3 and length 4. Division yields minus 1 and minus 0.75, reversing the preferred candidate." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/whisper-final-length-rank-still.svg)

The beam update uses cumulative log probability, but the pinned default final ranker divides the cumulative score by the length of the sampled sequence after removing the initial prompt and EOT.[^whisper-cache] For two completed illustrative candidates of lengths 2 and 4, scores −2 and −3 yield normalized scores −1 and −0.75, respectively. Maximizing the raw score selects A B; maximizing the normalized score selects C D E F. The bars show absolute magnitudes on the same scale; the larger signed score (closer to zero) wins. With a supplied length-penalty exponent $\alpha$, the implementation instead divides by $((5+L)/6)^\alpha$. A normally scored EOT contributes to the cumulative numerator even though it is removed from the ranking length; if finalization appends an EOT to an unfinished beam, it does not add an EOT score. The reported average log probability uses a different denominator, $L+1$. This is a final ranking heuristic, not a guarantee of lower word error rate.

Both figures use constructed token sequences and scores, not measured model outputs. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally on narrow screens. Static fallbacks show the completed routing and ranking. Original CC BY-SA 4.0 artwork.

## Neural audio codec representations

### Residual vector quantization: refine the remaining error

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-residual-quantization-still.svg" data-motion-src="../../../assets/concept-animations/codec-residual-quantization-motion.svg" data-still-src="../../../assets/concept-animations/codec-residual-quantization-still.svg" alt="In a two-dimensional latent space the target (3.5, 2.5) is approximated first by (2, 2) and then by adding (1, 0). Dashed lines show the residuals (1.5, 0.5) and (0.5, 0.5)." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-residual-quantization-still.svg)

A neural audio codec can transmit discrete indices instead of continuous encoder features. In residual vector quantization (RVQ), let $r_0=z$ be one encoder vector. At stage $i$, choose a codebook entry $q_i=Q_i(r_{i-1})$ by nearest-neighbor search, subtract it to form $r_i=r_{i-1}-q_i$, and reconstruct the latent using $\hat z=\sum_{i=1}^{n_q}q_i=z-r_{n_q}$. SoundStream applies this recurrence with learned codebooks.[^codec-soundstream] Unlike the preceding wav2vec 2.0 product quantizer, the stages refine the residual in the same vector space rather than concatenating independently selected groups.

The synthetic target is $(3.5,2.5)$; selected entries $(2,2)$ and $(1,0)$ leave residuals $(1.5,0.5)$ and $(0.5,0.5)$ respectively. The final sum is $(3,2)$. Solid paths depict the additive reconstruction; dashed orange segments depict the error relative to the target. Only selected entries are shown, not the full codebooks or the nearest-neighbor search. The moving points show the additive contributions, not actual codec timing. A smaller latent residual in this example does not establish a particular perceptual audio-quality improvement.

### Codebook prefix: changing the bit budget

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-prefix-bitrate-still.svg" data-motion-src="../../../assets/concept-animations/codec-prefix-bitrate-motion.svg" data-still-src="../../../assets/concept-animations/codec-prefix-bitrate-still.svg" alt="Three rows progressively fill the first two, four and eight codebook index slots. At 75 frames per second and 10 bits per index, the completed rows use 1.5, 3 and 6 kilobits per second." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-prefix-bitrate-still.svg)

For a fixed-width representation with $n_q$ active stages, $V=1024$ entries in each codebook and latent frame rate $f$, the nominal index payload rate is $R=f n_q\log_2 V$. At 24 kHz with total encoder stride 320, $f=75$ frames per second. Thus 2, 4 and 8 stages require 20, 40 and 80 bits per frame, or 1.5, 3 and 6 kb/s. These are three supported settings of the 24 kHz EnCodec model, not its complete bandwidth list.[^codec-encodec] Colored outlines identify the chosen prefix; the cells fill in stage order and totals appear after all selected slots fill. The number 10 denotes bit width, not a codebook index value. The remaining stages are omitted, rather than replaced by transmitted zero indices.

The residual sum retains the latent dimension as the number of stages changes. SoundStream trains on different prefix lengths through structured quantizer dropout to support multiple rates with one model.[^codec-soundstream] The formula excludes headers, padding, packet overhead, and possible entropy coding. The diagram is a bit-budget calculation, not measured file size or network throughput, and the animation does not simulate an actual codec stream.

Both are original CC BY-SA 4.0 teaching visuals. The vector example is synthetic; the bitrate arithmetic uses documented model settings rather than measured outputs. On MkDocs use Play/Pause; focus the diagram to scroll on narrow screens. GitHub and reduced-motion users have a static fallback.

### Entropy coding: conditional interval refinement

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-entropy-interval-still.svg" data-motion-src="../../../assets/concept-animations/codec-entropy-interval-motion.svg" data-still-src="../../../assets/concept-animations/codec-entropy-interval-still.svg" alt="The first symbol A selects the interval from zero to 0.5. Conditional symbol B selects the middle half of that interval, from 0.125 to 0.375." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-entropy-interval-still.svg)

EnCodec optionally predicts codebook-index probabilities with a language model and uses an arithmetic coder rather than fixed-width index packing.[^codec-encodec] For an idealized real-valued arithmetic coder, a symbol with cumulative bounds $a,b$ in its conditional distribution maps the current interval $[l,u)$ to $[l+(u-l)a,l+(u-l)b)$. The illustrative alphabet A, B, C has initial probabilities (0.5, 0.25, 0.25); selecting A leaves $[0,0.5)$. Given A, the probabilities become (0.25, 0.5, 0.25); selecting B leaves $[0.125,0.375)$, of width 0.25. The orange rail continuously narrows to the selected interval; intermediate widths are visual interpolation, not additional coding operations. The ideal information content is $-\log_2(0.5\times0.5)=2$ bits, not the exact length of the serialized stream. Actual EnCodec uses a quantized CDF and finite-precision arithmetic coding; framing, termination and metadata affect the size. Entropy coding is lossless with respect to the already quantized indices and does not reverse the codec's lossy quantization.

### Overlap-add: normalize contributions at segment boundaries

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-overlap-add-still.svg" data-motion-src="../../../assets/concept-animations/codec-overlap-add-motion.svg" data-still-src="../../../assets/concept-animations/codec-overlap-add-still.svg" alt="Four overlapping samples of segments A and B, with constant values zero and one. The normalized weights of B increase from 20 to 80 percent, and the output samples increase from 0.2 to 0.8." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-overlap-add-still.svg)

The reference 48 kHz EnCodec model uses one-second segments with a default overlap of 1%, then combines the decoded segments with normalized triangular weights.[^codec-encodec] At sample $t$, the reconstructed value is $y_t=\sum_i w_{i,t}x_{i,t}/\sum_i w_{i,t}$, summing only segments covering that sample. For a synthetic four-sample overlap, take weights proportional to (4,3,2,1) for A and (1,2,3,4) for B, and sample values A=0 and B=1. The normalized weights of B are 0.2, 0.4, 0.6, 0.8; these are also the output values. Each colored column shows complementary normalized weights; the output point appears when the column fills. At positions covered by only one segment, normalization cancels its weight. The demonstration exaggerates the overlap and uses constant artificial samples, not model output, measured quality or execution order. This blending reduces abrupt boundary changes but does not guarantee artifact-free audio.

Both figures are original CC BY-SA 4.0 artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed calculation.

### Segment scale: normalize stereo without discarding channels

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-segment-scale-still.svg" data-motion-src="../../../assets/concept-animations/codec-segment-scale-motion.svg" data-still-src="../../../assets/concept-animations/codec-segment-scale-still.svg" alt="Four stereo sample pairs are averaged into mono values 2, minus 2, 2, minus 2. Their RMS is 2; dividing the original stereo pairs by approximately 2 preserves both channels." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-segment-scale-still.svg)

When normalization is enabled, the EnCodec reference implementation computes a mono signal $m_t=C^{-1}\sum_c x_{c,t}$, then a segment scale $a=10^{-8}+\sqrt{T^{-1}\sum_t m_t^2}$. It divides the **original** multichannel signal by this scalar, not by separate channel scales, and retains the scale with the encoded frame. After decoding, it multiplies the reconstructed waveform by the saved scale before overlap-add. See the [official model implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py). The toy stereo pairs (4,0), (0,−4), (4,0), (0,−4) have mono means 2, −2, 2, −2 and RMS 2. The normalized stereo values are rounded to integers in the figure. The rails indicate calculation progress, not a measured execution time. This does not remove the stereo channels, and restoring the scale does not undo quantization loss.

### Stride padding: preserve the original output length

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-stride-trim-still.svg" data-motion-src="../../../assets/concept-animations/codec-stride-trim-motion.svg" data-still-src="../../../assets/concept-animations/codec-stride-trim-still.svg" alt="Five input positions with two left padding cells and one right padding cell form three latent positions. Eight decoded positions are trimmed on the right to six and finally five." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-stride-trim-still.svg)

For a causal convolution with effective kernel size $k=4$, stride $s=2$ and length $L=5$, the EnCodec wrapper adds fixed left padding $k-s=2$ and extra right padding $\lceil L/s\rceil s-L=1$. The three full convolution windows produce $\lceil L/s\rceil=3$ output positions. With the matching transposed convolution (no internal padding or output padding), the raw length is $(3-1)2+4=8$. The default causal right trim removes $k-s=2$ positions, yielding six; the remaining extra position is removed by the final output-length crop. See the [official convolution wrappers](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/conv.py) and [model implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py). P denotes padding, not a particular sample value; the numbers are position indices, not waveform amplitudes or a guarantee of exact reconstruction. The single-layer schematic illustrates length accounting, not the full multi-layer codec or its actual streaming latency.

Both figures are original CC BY-SA 4.0 artwork and use synthetic examples, not model measurements. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed calculations.

### Temporal entropy model: shift the inputs, predict codebooks in parallel

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-lm-shift-still.svg" data-motion-src="../../../assets/concept-animations/codec-lm-shift-motion.svg" data-still-src="../../../assets/concept-animations/codec-lm-shift-still.svg" alt="At time zero the two input IDs are zero. Two codebook probability heads decode indices 0 and 2 from the bitstream. The next input IDs are 1 and 3; the two next decoded indices are 2 and 1." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-lm-shift-still.svg)

The optional EnCodec entropy model uses a separate embedding table for each codebook and sums the embeddings before a streaming Transformer. Each codebook has a separate output head with a softmax over its entries. The initial input ID is 0 (missing history); subsequent input IDs are one plus the previous frame's actual indices. Thus an actual index of 0 is not confused with the missing-history ID. The state carries earlier temporal context; the heads for the same frame are predicted together, not conditioned on the other newly decoded indices of that frame. See the [official LMModel and streaming compression implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/model.py) and [compression loop](https://github.com/facebookresearch/encodec/blob/main/encodec/compress.py). The arithmetic decoder consumes the stream using each predicted CDF in codebook order; it does not choose the argmax.

The synthetic two-codebook, three-entry example begins with input IDs (0,0). Both heads predict (0.5,0.25,0.25); the stream supplies indices (0,2). Only after decoding do the selected bars turn orange. The next input is (1,3); the two distributions are (0.5,0.25,0.25) and (0.25,0.5,0.25), with decoded indices (2,1). These are illustrative distributions and indices, not measured model outputs. The orange returning signal shows next-frame feedback, not a physical transmission delay; the probability heads do not perform a new RVQ search.

### Codebook training: exponential moving statistics before division

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-ema-centroid-still.svg" data-motion-src="../../../assets/concept-animations/codec-ema-centroid-motion.svg" data-still-src="../../../assets/concept-animations/codec-ema-centroid-still.svg" alt="An old count 4 and sum 8 are combined with a batch count 2 and sum 8 using decay 0.5. The updated count is 3 and sum is 8, so the centroid moves from 2 to about 2.67." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-ema-centroid-still.svg)

For a codebook entry, let $N$ be its running assignment count and $S$ its running sum of assigned latent vectors. For a new batch with count $n$ and sum $s$, an idealized EMA update is $N'=\gamma N+(1-\gamma)n$ and $S'=\gamma S+(1-\gamma)s$, followed by the centroid $S'/N'$ when $N'>0$. EnCodec's [EuclideanCodebook reference implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) maintains these separate statistics during training; it additionally applies Laplace smoothing to the counts and has a dead-code replacement mechanism. The visual omits those mechanisms, uses a one-dimensional centroid and exaggerates the update with $\gamma=0.5$, not the default decay.

Here $N=4,S=8,n=2,s=8$, so $N'=3,S'=8$ and the centroid moves from 2 to $8/3\approx2.67$. This differs from directly averaging the old centroid 2 and the batch centroid 4, which would give 3. The two paths converge before revealing the corresponding updated statistic; the point moves only after both statistics have been computed. This is a schematic training update, not an inference-time codebook change or measured learning dynamics.

Both are original CC BY-SA 4.0 teaching visuals. On MkDocs use Play/Pause; focus the diagram to scroll horizontally at narrow widths. The static fallbacks show the completed calculation.

### Straight-through quantization: different forward and backward rules

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-ste-gradient-still.svg" data-motion-src="../../../assets/concept-animations/codec-ste-gradient-motion.svg" data-still-src="../../../assets/concept-animations/codec-ste-gradient-still.svg" alt="Encoder value 3 is quantized to 2, giving squared loss 4. The backward gradient 4 is passed unchanged to the encoder through the straight-through estimator." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-ste-gradient-still.svg)

For an isolated scalar quantizer, let $q=Q(x)$ and define $y=x+\operatorname{stop}(q-x)$, where stop denotes stop-gradient. Its forward value is $q$, but its surrogate derivative with respect to $x$ is 1. EnCodec's [VectorQuantization training path](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) uses this construction. For synthetic values $x=3,q=2$ and loss $L=y^2$, the forward loss is 4; the upstream derivative $2y=4$ is passed to $x$ unchanged. The moving signals distinguish forward values from backward derivatives. The example assumes identity projections and excludes commitment loss, EMA updates and all other loss terms. It is a surrogate gradient, not the true derivative of nearest-neighbor lookup.

### RVQ: subtracting an STE output can cancel a residual gradient

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg" data-motion-src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-motion.svg" data-still-src="../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg" alt="The forward residual is 3 minus 2, or 1. Subtracting the straight-through output gives a local derivative of 1 minus 1, or zero. Detaching the subtracted value gives 1 minus 0, or one." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-rvq-gradient-cancellation-still.svg)

In the same scalar setup, the residual passed to the next quantizer is $r=x-y=1$. Because the straight-through output has surrogate derivative 1, the subtraction gives $dr/dx=1-1=0$. A contrasting expression $r=x-\operatorname{stop}(y)$ has the same forward value but derivative $1-0=1$. The lower two rows compare these **local** derivatives, not the complete gradient of a codec or the direction of physical data transmission. Thus a later-stage loss propagated only through the first residual cannot reach $x$ through that path in the first case.

The EnCodec [reference implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) warns about its historical RVQ training-gradient issue ([issue #25](https://github.com/facebookresearch/encodec/issues/25)); the example isolates the cancellation with identity projections. It does not claim all encoder or codebook gradients are zero, or that detaching one expression is a complete validated training fix: the reconstruction sum, other loss terms and projections must be considered separately. Inference values are unchanged in this toy comparison.

Both figures are original CC BY-SA 4.0 artwork. All values are synthetic, not measured model results. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed computations.

### Loss balancing: rescale waveform gradients before summing

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-loss-balancer-still.svg" data-motion-src="../../../assets/concept-animations/codec-loss-balancer-motion.svg" data-still-src="../../../assets/concept-animations/codec-loss-balancer-still.svg" alt="Orthogonal gradients (4,0) and (0,1) are rescaled to (1,0) and (0,3); the sum is (1,3), whose norm is the square root of ten." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-loss-balancer-still.svg)

The EnCodec [loss balancer](https://github.com/facebookresearch/encodec/blob/main/encodec/balancer.py) computes each selected loss gradient $g_i$ with respect to a shared input (e.g. the reconstructed waveform), and maintains an exponential moving estimate $\bar n_i$ of its norm. With nonnegative weights $w_i$ of positive total and reference norm $R$, the rescaled contribution is $\tilde g_i=R(w_i/\sum_j w_j)g_i/(\bar n_i+\epsilon)$. It backpropagates the vector sum of these contributions. The default per-item norm and averaging, numerical epsilon, and moving estimates mean that current contribution norms need not exactly match the target shares.

In a synthetic two-dimensional example with $R=4$, weights 1 and 3, instantaneous norms used in place of the moving estimates, and negligible epsilon, the raw gradients (4,0) and (0,1) become (1,0) and (0,3). Bar lengths share one norm scale and fill before their numeric labels appear. The contribution norms sum to 4, but the combined vector (1,3) has norm $\sqrt{10}$, not 4; conflicting gradients could cancel further. These are gradient contributions at the selected shared input, not scalar loss values, parameter-gradient shares, or measured training results.

### Complex STFT discriminator: preserve phase information

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-complex-stft-still.svg" data-motion-src="../../../assets/concept-animations/codec-complex-stft-motion.svg" data-still-src="../../../assets/concept-animations/codec-complex-stft-still.svg" alt="Two complex coefficients 3+4i and 3−4i have the same magnitude five but distinct imaginary components +4 and −4; the discriminator receives real and imaginary channels." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-complex-stft-still.svg)

The EnCodec [multi-scale STFT discriminator](https://github.com/facebookresearch/encodec/blob/main/encodec/msstftd.py) computes a complex spectrogram at each configured resolution, concatenates real and imaginary parts along the channel axis, and rearranges to a time-frequency grid for two-dimensional convolution. For a waveform with $C$ channels, each spectrogram therefore supplies $2C$ input channels. A magnitude-only representation would discard phase information.

The artificial single-bin coefficients $3+4i$ and $3-4i$ have equal magnitude 5 but distinct phase and imaginary components. The vectors extend from the origin before their magnitude and real/imaginary channels are revealed; the magnitude column is a comparison, not another discriminator input. These two coefficients need not be paired in any real waveform; the example does not simulate STFT windowing, discriminator logits, or measured audio quality.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed calculations.

### Adversarial hinge losses: opposite targets for reconstructed audio

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-hinge-margins-still.svg" data-motion-src="../../../assets/concept-animations/codec-hinge-margins-motion.svg" data-still-src="../../../assets/concept-animations/codec-hinge-margins-still.svg" alt="Three score-loss curves: the discriminator's real hinge vanishes at scores of at least 1 and its fake hinge vanishes at scores of at most minus 1; the generator's fake hinge vanishes at scores of at least 1." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-hinge-margins-still.svg)

In the EnCodec paper's training objective (Section 3.4),[^codec-encodec] a discriminator's scalar real score $s_r$ and reconstructed score $s_f$ contribute $\max(0,1-s_r)$ and $\max(0,1+s_f)$ to its hinge loss. In contrast, the generator uses $\max(0,1-s_f)$ for its adversarial term. The discriminator prefers higher real scores and lower reconstructed scores; the generator prefers higher reconstructed scores. These are unbounded scores, not probabilities. Each hinge is flat beyond its respective margin, so this term alone supplies zero score derivative in that region (the kink is nondifferentiable).

The moving points independently sweep the analytical curves, including the flat regions to show where the loss stops decreasing. They are not simulated optimizer updates, simultaneous scores from a shared training step, or measured model outputs. The example uses one scalar score per branch; the full objective aggregates scores across the multi-scale discriminators.

### Relative feature matching: normalize by the real activation scale

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-relative-feature-match-still.svg" data-motion-src="../../../assets/concept-animations/codec-relative-feature-match-motion.svg" data-still-src="../../../assets/concept-animations/codec-relative-feature-match-still.svg" alt="Two scalar layers have real and reconstructed activations 4 and 3, then 2 and 1. Both absolute gaps are one, but division by the corresponding real magnitude gives 0.25 and 0.50, averaging 0.375." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-relative-feature-match-still.svg)

The EnCodec paper's relative feature-matching loss compares intermediate discriminator activations on real and reconstructed audio and normalizes each layer's L1 difference by its mean real activation magnitude (Equation 2).[^codec-encodec] It aggregates the relative differences across discriminator layers and scales. In a one-discriminator, two-scalar-layer example with nonzero real activations $r_l$ and reconstructed activations $f_l$, this reduces to $\frac12\sum_{l=1}^2 |r_l-f_l|/|r_l|$.

The first layer has $(r_1,f_1)=(4,3)$ and the second $(r_2,f_2)=(2,1)$. Both absolute gaps are 1, but the relative gaps are $1/4=0.25$ and $1/2=0.5$, with mean $0.375$. The bars use a common activation scale, and each normalized value appears after its gap and denominator are known. This differs from comparing only final discriminator scores or weighting both absolute errors equally. During generator optimization, real features are targets and the reconstructed-feature path provides a learning signal through the discriminator to the reconstruction; this schematic does not simulate gradients, zero-denominator safeguards, or actual audio quality.

Both figures are original CC BY-SA 4.0 teaching artwork. All values are synthetic. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed examples.

### Commitment loss: move the latent toward a fixed target

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-commitment-step-still.svg" data-motion-src="../../../assets/concept-animations/codec-commitment-step-motion.svg" data-still-src="../../../assets/concept-animations/codec-commitment-step-still.svg" alt="A latent starts at 3, with codebook target 1. Its initial gradient is 4, and a step of size 0.25 moves it to 2, reducing the squared error from 4 to 1." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-commitment-step-still.svg)

In the [EnCodec vector quantizer](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py), the commitment term is a mean squared error between the latent and a detached quantized target, scaled by the commitment weight. With one scalar latent, identity projections and unit weight, $L=(x-\operatorname{stop}(q))^2$ has derivative $2(x-q)$ with respect to $x$; the target receives no gradient from this term.

For a synthetic example with $x_0=3$ and fixed selected code $q=1$, the initial loss is 4 and gradient is 4. One direct latent-space gradient step with $\eta=0.25$ gives $x_1=3-0.25(4)=2$ and loss 1. The moving point interpolates this single illustrative step; it is not a sequence of training iterations. The codebook value does not move in this example. Actual training updates encoder parameters through their Jacobian and may update the codebook separately through EMA; other losses and reassignment are omitted.

### Multi-scale STFT: window size and frame spacing

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-stft-scale-hop-still.svg" data-motion-src="../../../assets/concept-animations/codec-stft-scale-hop-motion.svg" data-still-src="../../../assets/concept-animations/codec-stft-scale-hop-still.svg" alt="On the same sample axis, a 512-sample window advances in 128-sample steps while a 2048-sample window advances in 512-sample steps. The longer FFT has one quarter of the shorter FFT's bin spacing." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-stft-scale-hop-still.svg)

The [EnCodec multi-scale discriminator](https://github.com/facebookresearch/encodec/blob/main/encodec/msstftd.py) uses separate complex STFTs; the reference defaults include FFT/window lengths 512, 1024 and 2048 and corresponding hops 128, 256 and 512, with Hann windows and no centering. At an illustrative sample rate of 24 kHz, compare the shortest and longest scales. For window length equal to FFT length $N$ and hop $H$, the window duration is $N/f_s$, the frame interval is $H/f_s$, and FFT bin spacing is $\Delta f=f_s/N$.

The short scale covers about 21.33 ms per window and advances every 5.33 ms; the long scale covers about 85.33 ms and advances every 21.33 ms. Their bin spacings are about 46.88 and 11.72 Hz. The animation marks starts from sample 0 through 512: five short-window starts (0, 128, 256, 384, 512) and two long-window starts (0, 512). Only those starts are shown, not all frames of the illustrated sample axis. Moving rectangles interpolate the hops for clarity, not continuous STFT evaluation. Both scales overlap by 75%; longer windows give denser frequency bins, not a guarantee of resolving arbitrary close tones. Neither the waveform nor discriminator output is measured.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the final states.

### Quantizer dropout: nested training coverage

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-prefix-training-still.svg" data-motion-src="../../../assets/concept-animations/codec-prefix-training-motion.svg" data-still-src="../../../assets/concept-animations/codec-prefix-training-still.svg" alt="Four examples use prefix depths 1, 3, 2 and 4, so the four stages are used by 4, 3, 2 and 1 examples respectively." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-prefix-training-still.svg)

SoundStream samples a prefix depth $n$ uniformly from $1,\ldots,N_q$ for each training example and executes only stages $1,\ldots,n$.[^codec-soundstream] Thus stage $i$ is active with probability $(N_q-i+1)/N_q$. This is a nested mask, not independent Bernoulli dropout of individual stages. For four synthetic examples with depths 1, 3, 2, 4, the filled cells show the active prefix; the column totals are 4, 3, 2, 1 out of 4. The illustrative draw sequence is deliberately balanced, not a sampled experiment. Early stages participate more often in expectation, but usage frequency is not a guarantee of gradient magnitude, code utilization or perceptual importance. Inference chooses the depth for the desired bitrate rather than drawing it randomly. The preceding bit-budget example concerns inference payload; this diagram concerns training coverage.

### Codebook initialization: assign, then recompute centroids

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-kmeans-init-still.svg" data-motion-src="../../../assets/concept-animations/codec-kmeans-init-motion.svg" data-still-src="../../../assets/concept-animations/codec-kmeans-init-still.svg" alt="Four scalar batch samples 0, 2, 6 and 8 are assigned to initial seeds 0 and 6. The two means move to 1 and 7, reducing total squared distance from 8 to 4." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-kmeans-init-still.svg)

SoundStream initializes quantizer codebooks by clustering the first training batch.[^codec-soundstream] The [EnCodec reference implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) optionally implements this with k-means: choose initial samples as seeds, assign each sample to its closest centroid by squared Euclidean distance, and replace each nonempty centroid with the mean of its assigned samples. An empty cluster retains its previous centroid in that implementation.

In one synthetic scalar iteration, samples 0, 2, 6, 8 and initial seeds 0, 6 produce groups (0,2) and (6,8), whose means are 1 and 7. The sum of squared distances within these groups decreases from 8 to 4. Dashed links refer to the original assignment; the filled squares interpolate the single centroid update and the outlined squares mark the old seeds. This is one iteration, not the full initialization loop, a subsequent EMA update, or a measured model result.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally on narrow screens. Static fallbacks show the completed examples.

### Entropy coding: integer CDF with a minimum width

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-cdf-min-range-still.svg" data-motion-src="../../../assets/concept-animations/codec-cdf-min-range-motion.svg" data-still-src="../../../assets/concept-animations/codec-cdf-min-range-still.svg" alt="Probabilities 0.75, 0.25 and zero become integer widths 9, 4 and 2 out of a range of 16; cumulative upper boundaries are 9, 13 and 15, leaving one unit unused." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-cdf-min-range-still.svg)

The [EnCodec reference arithmetic coder](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/ac.py) builds a stable quantized CDF from model probabilities. With range $M=2^b$, alphabet size $K$, and minimum width $m\ge 2$ such that $Km\le M$, the construction (ignoring the optional probability roundoff) allocates $w_i=m+\lfloor (M-Km)p_i\rfloor$. It then takes cumulative sums $F_j=\sum_{i\le j}w_i$. Reserving a positive minimum width makes even a symbol with estimated probability zero representable. The sum can be below $M$ after flooring; the reference implementation does not force the final boundary to equal $M$.

For the synthetic range 16, three symbols and minimum width 2, the remaining budget is 10. Probabilities (0.75, 0.25, 0) yield widths (9,4,2) and cumulative boundaries (9,13,15). One unit remains unused. The growing colored bars interpolate the completed widths, not actual intermediate CDFs. These parameters are chosen for illustration, not measured entropy-model probabilities or the default coder precision. Encoder and decoder must construct the same integer CDF.

### Arithmetic coding: emit the common binary prefix

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-arithmetic-prefix-still.svg" data-motion-src="../../../assets/concept-animations/codec-arithmetic-prefix-motion.svg" data-still-src="../../../assets/concept-animations/codec-arithmetic-prefix-still.svg" alt="The inclusive bounds 1000 and 1011 share the two most significant bits 10; the coder emits those bits and retains bounds 00 through 11." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-arithmetic-prefix-still.svg)

The reference arithmetic coder also emits matching most significant bits of its inclusive lower and upper bounds. When both bounds share a bit at position $k$, the coder emits it, subtracts its contribution $b_k2^k$ from both bounds, and decrements the bit position. It repeats until the next bits differ. This preserves the remaining interval width and removes bits that can no longer change under subsequent interval refinement.

For artificial bounds $[8,11]$ represented with four bits, the first shared bit is 1, leaving $[0,3]$ in three bits; the next shared bit is 0, leaving $[0,3]$ in two bits. The stream receives 10 in that order. The moving tiles show the emission order, not physical data transmission. This is an isolated prefix-flush operation, not a complete encoding of a symbol sequence; range expansion, CDF-based refinement and final flushing are separate steps. The two bits are not a measured bitrate.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally on narrow screens. Static fallbacks show the completed examples.

### Arithmetic coding: refill the integer range

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-range-refill-still.svg" data-motion-src="../../../assets/concept-animations/codec-range-refill-motion.svg" data-still-src="../../../assets/concept-animations/codec-range-refill-still.svg" alt="The inclusive interval expands from 2–4 to 4–9 and 8–19, doubling its width from 3 to 6 to 12. Reading bits 1 and 0 updates the decoder value from 3 to 7 to 14." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-range-refill-still.svg)

The [EnCodec reference arithmetic coder](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/ac.py) enlarges the inclusive integer interval before coding or decoding the next symbol while its width $H-L+1$ is below $M=2^b$. Each iteration maps $L\gets 2L$ and $H\gets 2H+1$; the decoder also reads a bit $a$ and updates its current code value $c\gets 2c+a$. The width doubles exactly, and $L\le c\le H$ remains true if it held before the update. This is a refill of precision, not a new symbol decision.

The toy threshold is $M=8$ (not the reference default). Starting with $[2,4]$ and $c=3$, the decoder consumes 1 to obtain $[4,9]$ and $c=7$, then 0 to obtain $[8,19]$ and $c=14$. The widths are 3, 6 and 12; the loop stops at 12, which need not equal $M$. Each bar uses a common integer axis with one cell per possible integer; the orange dot is the current decoder value. Bar growth is visual interpolation between discrete updates, not a physical transfer or a measured bitrate.

### Arithmetic decoding: binary search over symbol intervals

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-decoder-search-still.svg" data-motion-src="../../../assets/concept-animations/codec-decoder-search-motion.svg" data-still-src="../../../assets/concept-animations/codec-decoder-search-still.svg" alt="The current code value 10 lies above B's upper bound 7; binary search moves right to C, whose inclusive interval is 8–11, then returns C." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-decoder-search-still.svg)

After refilling, the reference decoder searches for the symbol whose integer subinterval contains the current code value. Encoder and decoder must use the same quantized CDF. For current width $D=H-L+1$ and cumulative boundaries $F_{i-1},F_i$ (with $F_{-1}=0$), the reference code uses inclusive bounds $L+\lceil F_{i-1}D/M\rceil$ and $L+\lfloor(F_i-1)D/M\rfloor$. It compares the current value with both bounds to choose the next search half or return the symbol.

For a separate synthetic example with $[L,H]=[0,15]$, $M=D=16$, CDF (4,8,12,16) and $c=10$, the first midpoint is B, whose interval is [4,7]. Since 10 exceeds 7, search moves right to C, interval [8,11], and returns C. The blue outline records the first candidate; the moving green rail traces the next probe. The selected interval becomes the new bounds before common-prefix removal. This is a simplified equal-width example, not a probability argmax or an actual model output. The two examples are independent and do not form one complete compressed stream.

Both figures are original CC BY-SA 4.0 teaching visuals. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed calculations.

### Fixed-width bit packing: indices cross byte boundaries

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-bit-pack-still.svg" data-motion-src="../../../assets/concept-animations/codec-bit-pack-motion.svg" data-still-src="../../../assets/concept-animations/codec-bit-pack-still.svg" alt="Three five-bit indices 21, 14, 19 contribute bits least significant first. The first eight bits form hexadecimal D5; the remaining seven bits and one zero padding bit form 4D." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-bit-pack-still.svg)

The [EnCodec binary implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/binary.py) packs fixed-width codebook indices when entropy coding is disabled. A new value is shifted by the number of pending bits, and the lowest eight bits are emitted whenever at least eight are available. In this synthetic five-bit example (not a model's measured codes), pushing 21 and 14 forms integer 469 with ten pending bits; writing its low byte 0xD5 leaves two bits with value 1. Pushing 19 gives seven pending bits with value 77; flushing emits 0x4D with one zero padding bit. The colored tiles preserve each index's identity across the byte boundary. Bits within each byte are drawn least significant first; hexadecimal byte labels use standard notation. The lower row retains written bits for comparison, rather than showing the physical contents of a shrinking accumulator.

### Fixed-width bit unpacking: reconstruct indices across bytes

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-bit-unpack-still.svg" data-motion-src="../../../assets/concept-animations/codec-bit-unpack-motion.svg" data-still-src="../../../assets/concept-animations/codec-bit-unpack-still.svg" alt="Two bytes D5 and 4D are grouped into three five-bit indices 21, 14 and 19, leaving the last padding bit unused." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-bit-unpack-still.svg)

The inverse unpacker reads a byte whenever fewer than five bits are pending, masks the lowest five bits, and shifts the remaining bits down. From 0xD5 it extracts 21, retaining three bits with value 6. Appending 0x4D above those bits gives 622 with eleven bits pending; extracting 14 leaves six bits with value 19. Extracting 19 leaves one padding bit. The source row shows both stored bytes; each moving group corresponds to one extracted index, not a separate byte read. A real decoder must know how many code indices to recover from its framing metadata; padding is not an extra model token. This toy example has only one remaining padding bit, whereas other widths and counts can leave enough padding to produce a spurious extra index if decoded until EOF. Fixed-width packing reorganizes bits without using probabilities, unlike arithmetic coding.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed mapping.

### Causal convolution: context at the output time

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-causal-context-still.svg" data-motion-src="../../../assets/concept-animations/codec-causal-context-motion.svg" data-still-src="../../../assets/concept-animations/codec-causal-context-still.svg" alt="At output times 2, 3 and 4, a three-tap causal window ends at the orange output-time marker, while the centered window includes one position to its right." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-causal-context-still.svg)

For a stride-one, dilation-one convolution with kernel size three, the [EnCodec convolution wrapper](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/conv.py) places the two fixed padding positions on the left in causal mode and splits them evenly in noncausal mode. At an interior output index $t$, the causal window reads $(x_{t-2},x_{t-1},x_t)$; the centered window reads $(x_{t-1},x_t,x_{t+1})$. Thus the latter needs one future sample for this layer, while the former does not at interior positions.

The diagram moves both windows together across output indices 2, 3 and 4; the orange dot marks the output index, and the rails mark the three input positions at each hold. Intermediate movement is visual interpolation, not a fractional convolution index. This schematic excludes boundary padding values, strided layers, normalization and full-model streaming latency. It describes interior dependencies, not a guarantee about the codec's startup behavior or a measured delay.

### Codebook training: Laplace-smoothed EMA counts

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-laplace-counts-still.svg" data-motion-src="../../../assets/concept-animations/codec-laplace-counts-motion.svg" data-still-src="../../../assets/concept-animations/codec-laplace-counts-still.svg" alt="Three EMA counts 0, 2 and 6 are smoothed to 8/11, 24/11 and 56/11 while their total remains eight." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-laplace-counts-still.svg)

The [EnCodec EuclideanCodebook implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) smooths the EMA assignment counts before dividing the EMA vector sums by them. With $K$ entries, counts $N_i$, positive total $S=\sum_i N_i$, and $\epsilon>0$, the smoothed count is $\widetilde N_i=S(N_i+\epsilon)/(S+K\epsilon)$. This preserves the total $S$ while giving every entry a positive denominator when $S>0$. It does not imply that an unused entry has actually received new assignments.

In a synthetic example, $K=3$, $N=(0,2,6)$ and $\epsilon=1$ give $\widetilde N=(8,24,56)/11$, still summing to 8. The deliberately large epsilon makes the redistribution visible; it is not the implementation's default or a measured training statistic. The lower bar interpolates from the original to the smoothed widths, not actual EMA steps. Dead-code replacement is a separate mechanism, and an all-zero total is outside this example.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally on narrow screens. Static fallbacks show the completed examples.

### Dilated convolution: trace a stacked receptive field

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-dilated-stack-still.svg" data-motion-src="../../../assets/concept-animations/codec-dilated-stack-motion.svg" data-still-src="../../../assets/concept-animations/codec-dilated-stack-still.svg" alt="Output y6 depends on h2, h4 and h6; tracing their three input positions each covers x0 through x6." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-dilated-stack-still.svg)

The [SEANet encoder implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/modules/seanet.py) sets the dilation of the first convolution in residual block $j$ to the dilation base raised to $j$; the second convolution is pointwise. Consider a synthetic stack of two causal stride-one three-tap layers with dilations 1 and 2, ignoring boundary padding and pointwise operations. The second layer reads $h_2,h_4,h_6$ at output index 6. Their input sets are respectively (0,1,2), (2,3,4), and (4,5,6); the union is every index from 0 to 6. The theoretical receptive-field span is $1+(3-1)(1+2)=7$.

The blue links reveal the second layer's dependencies, then the green links trace the three first-layer branches. Shared inputs 2 and 4 are counted once in the receptive-field set, though each participates in two paths. These are structural dependencies, not measured activations, gradients or end-to-end latency. Two blocks are chosen for illustration, not the default number of residual layers in the reference encoder.

### Codebook training: expired entries and replacement

<div class="concept-motion-scroll" style="overflow-x:auto;max-width:100%" tabindex="0">
<img data-source-asset-urls src="../../../assets/concept-animations/codec-dead-code-still.svg" data-motion-src="../../../assets/concept-animations/codec-dead-code-motion.svg" data-still-src="../../../assets/concept-animations/codec-dead-code-still.svg" alt="EMA counts 5, 1 and 3 are compared with threshold 2. Code B alone expires; a selected batch sample at 6 is copied into B before the following EMA update." style="width:640px;min-width:640px;max-width:none;height:auto" />
</div>

[GitHub-readable static preview](../../../assets/concept-animations/codec-dead-code-still.svg)

The [EnCodec EuclideanCodebook implementation](https://github.com/facebookresearch/encodec/blob/main/encodec/quantization/core_vq.py) marks entries whose stored EMA counts are strictly below the expiration threshold and substitutes sampled current-batch vectors for those embedding rows. For synthetic scalar embeddings (1,4,9), counts (5,1,3), threshold 2, and batch samples (2,5,6), only B is marked. If the sample at 6 is selected for B, the replacement operation yields (1,6,9). The green dot copies the selected sample; the dashed orange circle marks B's previous position. This is not a measured training result or an illustration of a centroid moving by gradient descent.

Importantly, the reference forward pass has already quantized the current batch when it calls expiration. Its replacement function writes only the embedding buffer, not the EMA counts or EMA vector sums; the subsequent EMA normalization writes the embedding buffer again in that same forward pass. The illustration therefore stops at the intermediate replacement operation, not a claim that the new vector persists after the full training update. It is also distinct from smoothing the denominator or initializing all codebook entries.

Both figures are original CC BY-SA 4.0 teaching artwork. Use Play/Pause on MkDocs; focus the diagram to scroll horizontally at narrow widths. Static fallbacks show the completed dependency trace and intermediate replacement.

[^codec-soundstream]: Zeghidour, N. et al. (2021). *SoundStream: An End-to-End Neural Audio Codec*, section III-C. https://arxiv.org/abs/2107.03312
[^codec-encodec]: Défossez, A. et al. (2022). *High Fidelity Neural Audio Compression*. https://arxiv.org/abs/2210.13438 — See also the official model bandwidth configurations at https://github.com/facebookresearch/encodec.

## Low-resource and code-switched speech

Most languages and dialects lack large transcribed corpora. Code-switching (mixing languages within a sentence) and regional languages (e.g. Taiwanese Hokkien, Hakka and Indigenous languages in Taiwan) are active research areas; Whisper-style models often need fine-tuning and post-processing for them.

## Auditory neuroscience

- The cochlea decomposes sound into frequencies (like a short-time Fourier transform); auditory cortex is **tonotopically** organised
- Deep networks trained on speech and music tasks predict human auditory-cortex responses and show a cortex-like hierarchy (Kell et al., 2018; Tuckute et al., 2023)
- Self-supervised speech models (wav2vec 2.0) align with the brain's speech-processing hierarchy (Millet et al., 2022)
- The **cocktail-party effect** — attending to one voice in a crowd — inspired source separation and attention research
- **Speech neuroprostheses** decode intended speech from motor cortex — see [Brain-Computer Interfaces](../../../brain-mind/bci/index.md)

## Ethical risks

Deepfake voice scams, cloning without consent, voice actors' rights. Countermeasures: audio watermarking, liveness detection, regulation (see [Law, Policy & Governance](../../../society/governance/index.md)).

## References

- Hannun, A. Y. et al. (2014). *First-Pass Large Vocabulary Continuous Speech Recognition using Bi-Directional Recurrent DNNs*. https://arxiv.org/abs/1408.2873 — Modified prefix-search decoding with separate blank and nonblank scores.
- Graves, A. et al. (2006). Connectionist temporal classification: labelling unsegmented sequence data with recurrent neural networks. *Proceedings of ICML 2006*. https://doi.org/10.1145/1143844.1143891 — Trains a recurrent network to align unsegmented audio with label sequences, the basis of many end-to-end recognisers.
- Hinton, G. et al. (2012). Deep neural networks for acoustic modeling in speech recognition: The shared views of four research groups. *IEEE Signal Processing Magazine*. https://doi.org/10.1109/MSP.2012.2205597 — Reviews how deep networks replaced Gaussian mixture models in acoustic modelling, with large error reductions.
- Chan, W. et al. (2015). *Listen, Attend and Spell*. arXiv:1508.01211. https://arxiv.org/abs/1508.01211 — End-to-end attention model that transcribes speech directly into characters.
- Baevski, A. et al. (2020). wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations. *NeurIPS 2020*. https://arxiv.org/abs/2006.11477 — Learns speech representations from unlabelled audio and then fine-tunes them with little labelled data, which matters for low-resource languages.
- Radford, A. et al. (2022). *Robust Speech Recognition via Large-Scale Weak Supervision*. arXiv:2212.04356. https://arxiv.org/abs/2212.04356 — Whisper: trains on large amounts of weakly labelled multilingual audio for robust transcription and translation.

- OpenAI. *Whisper reference implementation: ApplyTimestampRules*. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/decoding.py#L441 — The pinned decoder implementation of timestamp masking and group-probability comparison.

- OpenAI. *Whisper reference implementation: transcribe*. https://github.com/openai/whisper/blob/86098128c0b4f24f0e2aa2994de830614b474227/whisper/transcribe.py — Pinned temperature fallback and no-speech decision logic.

- Zeghidour, N. et al. (2021). *SoundStream: An End-to-End Neural Audio Codec*. https://arxiv.org/abs/2107.03312 — Residual vector quantization and structured quantizer dropout for scalable audio compression.
- Défossez, A. et al. (2022). *High Fidelity Neural Audio Compression*. https://arxiv.org/abs/2210.13438 — Neural codec architecture, variable bandwidth, and entropy coding.

- PyTorch. *CTCLoss API*. https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CTCLoss.html — Reduction semantics, input lengths and zeroing infinite losses.
- PyTorch. *CTC loss CPU reference implementation*. https://github.com/pytorch/pytorch/blob/main/aten/src/ATen/native/LossCTC.cpp — Log-space forward and backward computation for numerical stability.

- Hira, M. *Forced Alignment with Wav2Vec2*. TorchAudio 2.7 tutorial. https://docs.pytorch.org/audio/2.7.0/tutorials/forced_alignment_tutorial.html — Trellis construction and backtracking for a transcript-conditioned alignment.

## Further learning

- [SpeechBrain](https://speechbrain.github.io/), [ESPnet](https://github.com/espnet/espnet) and [NeMo](https://github.com/NVIDIA/NeMo) — open-source speech toolkits.
- [Hugging Face Audio Course](https://huggingface.co/learn/audio-course) — hands-on course on audio models.
