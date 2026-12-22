


# ARCH_1_0
# ARCH 1.0 — Research Model

**An experimental research implementation of the ARCH architecture.**

ARCH is an experimental AI architecture project exploring alternative ways to represent, process and generate sequences of information.

The project investigates hierarchical representations, dynamic token structures, context-dependent attention, latent spaces, recursive resonance and geometric interactions between contextual elements.

This repository documents and provides access to the ARCH 1.0 software reference implementation. References to ARCH 2.0 identify source-derived architecture documentation included for context; this repository does not distribute a separate ARCH 2.0 model.

> **Project status:** Experimental research prototype. Not production-ready.

---

## 1. What is ARCH?

ARCH is an architectural research project that explores a different organization of information processing in neural systems.

Rather than relying exclusively on a conventional token representation and a single attention mechanism, ARCH investigates a collection of interacting mechanisms designed to represent information at multiple levels of abstraction.

The central idea is to organize information into contextual, hierarchical and potentially dynamic structures.

ARCH explores how these structures could interact, adapt and exchange information during processing.

The project aims to investigate whether combining these mechanisms can provide a useful alternative framework for sequence modeling and, eventually, more general information-processing systems.

ARCH is not presented as a proven replacement for existing architectures. Its hypotheses require further implementation, experimentation and independent validation.

---

## 2. What is the model trying to achieve?

The ARCH research program explores several objectives:

- **Multi-level information representation:** process information at different contextual and structural levels rather than relying on a single representation.
- **Dynamic tokenization:** investigate character-level and context-dependent representations without relying on conventional BPE tokenization.
- **Hierarchical attention:** allow different representation levels to contribute according to the current context.
- **Structured latent spaces:** explore learned prototype spaces and sparse selection mechanisms.
- **Contextual interactions:** model relationships between information elements through attraction, tension, resonance and competition.
- **Geometric information processing:** investigate local interactions inspired by the CordeDLia and Attention-Revers concepts.
- **Latent reconstruction:** explore quantized projections and reconstruction through MPS-ADN.
- **Experimental safeguards:** provide local input inspection, numerical checks and integrity auditing through the NUCLEUS-6 prototype.

The long-term research objective is to determine whether these mechanisms can form a coherent and useful architecture for sequence processing.

These objectives are research directions, not claims that all intended capabilities have already been achieved.

---

## 3. Main architectural mechanisms

The current reference implementation includes operational versions or approximations of several ARCH mechanisms.

### Dynamic DToken

Dynamic DToken builds five causal representation levels:

- `char`: character-level representation.
- `st`: three-character local representation.
- `emb`: current-word prefix representation.
- `HME`: bounded local contextual representation.
- `meta`: orthographic and character-related features.

The implementation uses Unicode characters and does not use BPE tokenization.

### dTokSpace

dTokSpace provides learnable prototype dictionaries for the different representation levels.

It uses projected representations, sparse top-k selection and alignment/commitment losses.

Its current implementation is trainable during model training. It is not yet a persistent, dynamically editable production memory.

### HMCTC / HLCTC-S

These mechanisms investigate context-dependent selection and weighting of representation levels.

The current implementation provides a simplified hierarchical selection mechanism.

### Super Attention

Super Attention uses separate causal query, key and value projections for the `char`, `st`, `emb` and `HME` levels.

The outputs are combined using hierarchical level weights.

### DperD

DperD divides the latent representation into blocks and selects a subset of them through learned top-k gating.

### Attention-Revers / CordeDLia

This branch implements local causal interactions inspired by the cord-based geometric concepts described in ARCH 2.0.

It computes local fields involving:

- Position
- Orientation
- Tension
- Colour
- Heat

The current implementation is a computational approximation of these ideas. It does not implement the complete theoretical geometry or topology described in the architecture documents.

### CCM / CRC

The implementation includes contextual attraction, recursive resonance, tension, competition between levels and contextual resonance aggregation.

### MPS-ADN

MPS-ADN uses multiple quantized projections and latent reconstruction.

### NUCLEUS-6

The current local prototype includes input inspection, conservative normalization, numerical integrity checks, a bounded cache, SHA-256 fingerprinting and a hash-chained audit log.

It is an experimental local safeguard layer, not a security certification or distributed consensus system.

---

## 4. Model implementation

The supplied model is a small character-level neural network designed to make selected ARCH mechanisms executable and experimentally inspectable.

| Property | Current implementation |
|---|---|
| Architecture | ARCH 1.0 / 2.0 research hybrid |
| Tokenization | Unicode character-level |
| BPE | Not used |
| Hidden dimension | 64 |
| Context window | 64 characters |
| Trainable parameters | 151,182 |
| Training device | CPU |
| Training framework | PyTorch |
| Training stages | 3 |
| Total optimizer updates | 600 |
| Training corpus | 125 documents |
| Validation corpus | 33 documents |
| Internal holdout | 22 documents |

The model is intentionally small. It is a research reference implementation, not a large-scale pretrained language model.

---

## 5. Experimental results

The supplied experiment was executed on CPU using PyTorch.

Reported measurements include:

| Metric | Result |
|---|---:|
| Best validation cross-entropy | 2.55775 |
| Final validation cross-entropy | 2.61939 |
| Internal holdout cross-entropy | 2.66896 |
| Internal holdout perplexity | 14.425 |
| Saved generation cases | 66 |
| Batched generation rate | 566.83 characters/s |

These results show that the model can be trained and that its forward and generation pipelines execute.

However, the generated text remains frequently incoherent and does not yet demonstrate reliable conversational ability.

The measured generation rate is a CPU batch measurement. It is not evidence of a speed advantage over Transformers or other architectures.

No controlled Transformer baseline comparison was performed.

The results must therefore be interpreted as preliminary experimental measurements, not proof of architectural superiority.

Detailed reports and generation records are included in the model archive.

---

## 6. What is not implemented yet?

The current model does not implement every mechanism or theoretical extension described in the ARCH documents.

Some elements are partial, simplified or not implemented.

In particular:

- Full topological cord fusion.
- Complete SHMEF implementation as an independent module.
- Full online plasticity and persistent dynamic memory.
- Dedicated VPU hardware.
- KAN, RAG and LoRA extensions.
- Multi-model distillation.
- Distributed PKI, quorum and sandbox infrastructure.
- Complete multi-agent and mobile systems.
- Full theoretical geometric and topological properties.

The current implementation does not establish AGI capabilities, general reasoning superiority, guaranteed latency reductions or memory improvements.

These remain open research questions.

For a more detailed implementation status, consult:

`docs/IMPLEMENTATION_MATRIX_EN.md`

---

## 7. Repository contents

The model archive contains:

- Trained model checkpoints.
- Model configuration and tokenizer.
- Training and evaluation scripts.
- Training and validation datasets.
- Internal holdout data.
- Generation review records.
- Architecture documentation.
- Experiment reports.
- Implementation status documentation.
- Integrity manifests and verification scripts.
- A local experimental chat interface.

The archive is intended to make the current implementation inspectable and reproducible.

---

## 8. Getting started

The supplied archive includes Windows launch scripts.

1. Download the model archive from the GitHub Releases section.
2. Extract the ZIP archive.
3. Run `setup_windows.bat` once.
4. Run `start_chat.bat`.

The local interface is available at:

`http://127.0.0.1:7860`

The interface listens on localhost only.

Other available scripts include:

- `train_model.bat` — restart model training.
- `run_tests.bat` — execute unit tests.
- `evaluate_holdout.bat` — run the internal holdout evaluation.
- `verify_release.bat` — verify release integrity.

**Warning:** Training and evaluation scripts can overwrite existing checkpoints or evaluation reports. Preserve a copy of the original release before running them.

The supplied Windows scripts were not tested on a physical Windows machine during the original build.

---

## 9. Releases and model distribution

The complete ARCH 1.0 standalone model is distributed
through the official **GitHub Releases** of this repository.

The complete model archive is not necessarily included
in the source-code repository itself.

Users should consult the Releases section to find
the downloadable model archive, including the trained
model checkpoints, configuration files and associated
research materials.

Each official release should identify:

- The release version.
- The archive filename.
- The publication date.
- The corresponding SHA-256 checksum.
- The applicable license.

The initial archive is:

`ARCH_1_0_MODEL_2026-12-18.zip`

Its SHA-256 checksum is:

`c02c36cd32aa911ed7cb1a26293effc3d286b442382f15001c536347837b7e6e`

This checksum identifies the exact ZIP archive.
Any modification to the archive changes its checksum.

After extracting the archive, users can also run:

`python scripts/verify_release.py`

This checks the integrity of the delivered files
against the included manifests.

### Repository distinction

This repository distributes the standalone ARCH 1.0
architecture.

It is separate from the `ARCH_1_0_ACCE` repository,
which distributes the combined ARCH 1.0 + ACCE package.

The two repositories have separate release archives
and separate applicable licenses.

For the combined ARCH 1.0 + ACCE model, consult
the official GitHub Releases of the `ARCH_1_0_ACCE`
repository.

---

## 10. License and commercial use

The standalone ARCH 1.0 materials distributed through
this repository are governed by:

`ARCH-CCL-1.1`

The complete license text is provided in this repository as:

`LICENCE_ARCH_1.0.md`

The filename is the repository filename. The legal
license identifier remains `ARCH-CCL-1.1`, Version 1.1;
it is not renamed to `ARCH-1.0`.

This is a public source-available license.
It is not an OSI-approved Open Source License.

The license establishes the conditions under which
the covered ARCH materials may be accessed, studied,
modified, redistributed and commercially exploited.

Free commercial exploitation is permitted only while
the Beneficiary Group's worldwide Global Group Revenue,
including commercial activities unrelated to ARCH,
remains strictly below USD 1,000,000 during every
rolling twelve-month period.

At or above this threshold, free commercial authorization
is suspended and a separate written commercial agreement
is required.

### Relationship with ARCH 1.0 + ACCE

The combined ARCH 1.0 + ACCE package is distributed
separately through the `ARCH_1_0_ACCE` repository.

That repository is governed by its own license:

`ARCH-ACCE-01`

The complete public standard terms are provided
in that separate repository as:

`LICENCE_ARCH_1_0_ACCE.md`

That document is unsigned standard terms, not a
self-executing public license. An individualized
agreement signed by both parties is required before
any use requiring permission of the integrated package
or ACCE materials, including non-commercial research.

ARCH-CCL-1.1 governs standalone use of the covered
ARCH 1.0 materials, including original ARCH-only
materials extracted from the combined release and
then exercised independently without ACCE.

ARCH-ACCE-01 governs use of the integrated ARCH 1.0
+ ACCE package and ACCE materials only after an
individualized written agreement incorporating its
public standard terms has been signed by both parties.
The unsigned public document is not itself a public
license grant; this requirement also applies to
non-commercial and research use requiring permission.

Ordinary operation, modification or deployment of the
authorized combined package is governed by ARCH-ACCE-01
alone. The CCL does not apply a second time merely
because ARCH is integrated in that package. Extracted
ARCH-only material independently used without ACCE is
governed by ARCH-CCL-1.1. ACCE code, the ACCE kit and
ACCE-dependent derivatives remain governed by
ARCH-ACCE-01 and require the signed agreement.

The two commercial thresholds are independent:
ARCH-CCL-1.1 measures the CCL Beneficiary Group's
worldwide Global Group Revenue from all business
activities, including unrelated revenue; ARCH-ACCE-01
measures Covered Revenue attributable to its Licensed
Technology. If the same group separately exercises
rights under both licenses, a receipt from the combined
package may be included once in each distinct test
because the CCL test is group-wide. It is not counted
twice within either test. This does not make the
integrated package CCL-licensed or permit double
licensing or charging for the same integrated act.

Third-party software, libraries, datasets, pretrained
models and other materials remain subject to their
respective licenses and rights.

Read the complete applicable license before using,
modifying, redistributing or commercially exploiting
any covered material.

---

## 11. Research principles

The ARCH project aims to maintain a clear distinction between:

- Theoretical proposals.
- Implemented mechanisms.
- Experimental observations.
- Independently validated results.
- Future research objectives.

An implemented mechanism does not automatically validate the theory behind it.

A measured result does not establish superiority without an appropriate comparison.

Unimplemented capabilities must not be presented as delivered features.

Negative results and limitations are part of the research record and should remain visible.

---

## 12. Project vision

ARCH is an ongoing attempt to explore a different way of organizing information processing.

Its central research question is whether hierarchical, dynamic, contextual and structured interactions can provide a useful foundation for future neural architectures.

The current model is an initial executable reference for investigating that question.

It is a starting point for experimentation, evaluation and further development — not the final realization of the ARCH architecture.

---

**Project: ARCH** 

**Reference documents: ARCH 1.0 and selected ARCH 2.0 source material (documentation only; no ARCH 2.0 model release)** 

**Repository: ARCH_1_0** 

**Model archive: `ARCH_1_0_MODEL_2026-12-18.zip`** 

**License ID: ARCH-CCL-1.1 (Version 1.1)** 

**License file: `LICENCE_ARCH_1.0.md`** 

**Rights holder: M. Bensalem Nassim** 

**Licensing contact: nassimbensalem42@gmail.com** 

