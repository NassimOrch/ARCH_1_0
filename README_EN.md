# ARCH 1.0 / 2.0 — executable research prototype

## Deliverables

This repository contains a trained ARCH research prototype, a local chat interface, training/evaluation scripts, model checkpoints, source-derived datasets and all prompt/response records from the locked generation review. It implements the central executable mechanisms described in `Arch_1_0.tex` and `Arch_2_0.tex`; it does **not** implement every speculative variant or every claim in those documents.

## Windows quick start

1. Extract the ZIP archive to a local folder.
2. Double-click `setup_windows.bat` once.
3. Double-click `start_chat.bat`.

The UI opens at `http://127.0.0.1:7860`. It listens on localhost only.

Useful launchers:
- `start_chat.bat`: start the local chat UI.
- `setup_windows.bat`: create `.venv`, install CPU PyTorch and dependencies.
- `train_model.bat`: restart training from scratch (overwrites current checkpoints).
- `run_tests.bat`: execute unit tests.
- `evaluate_holdout.bat`: rerun the internal holdout evaluation and overwrite generation reports.

## Training data and protocol

- Source training corpus: 147 documents.
- Fit partition: 125 documents.
- Internal document holdout: 22 documents, withheld before training.
- Source validation corpus: 33 documents.
- An external OOD set of 76 documents is mentioned by the corpus audit but is absent from the supplied archives; no OOD score is claimed.
- Training device: CPU (PyTorch 2.10.0+cpu), no GPU.
- Three-stage curriculum: phase 1 char/st, phase 2 full hierarchy, phase 3 full-model continuation with CCM/CRC terms active. Phase 3 reuses the same composite loss and is not a separate CRC-only calibration objective.
- 600 optimizer updates total (200 per stage), batch 16, sequence length 64, hidden width 64.
- Parameter count: 151,182.
- Best validation cross-entropy: 2.55775.
- Independent final validation cross-entropy (24 batches): 2.61939.
- Locked internal holdout cross-entropy: 2.66896; perplexity: 14.425.
- Preserved generation review: 66 prompts (3 per holdout document), 128 generated characters requested per case.

These metrics do not show superiority over Transformers or an acceleration advantage. The measured 566.8 characters/s is a batched generation rate on the execution CPU, not a controlled benchmark against a baseline model.

## Implemented architecture

1. **Dynamic DToken**: Unicode character sequence without BPE, with five causal levels: char, st (three-character micro-segment), emb (current-word prefix), HME (local causal context), and meta features.
2. **dTokSpace**: learnable per-level prototype banks, sparse top-k selection and commitment/alignment losses.
3. **HMCTC / HLCTC-S**: context-dependent level selection and weighting. Phase 1 activates only char/st.
4. **Super Attention (Arch 1.0)**: independent causal Q/K/V branches for char, st, emb and HME, fused using HLCTC weights.
5. **DperD**: latent dimension blocks with top-2 gating.
6. **Attention-Revers / CordeDLia (Arch 2.0)**: local causal force-field interactions over position, orientation, tension, colour and heat; force falls with squared cord distance.
7. **CCM / CRC**: attraction, recursive resonance, tension, competition across levels, pre-alignment and contextual resonance field.
8. **MPS-ADN**: multi-projection quantization and latent reconstruction.
9. **HME refinement**: nonlinear representation refinement.
10. **NUCLEUS-6 (local prototype)**: TSN input inspection, conservative sandbox normalization, finite-value checks, bounded COF cache, ADN fingerprinting and hash-chained MetaSpace audit log.

## Generation quality: read the result honestly

The model learns measurable patterns from the supplied corpus and generation executes end-to-end. However, the 66 held-out generations are frequently incoherent and do not yet demonstrate useful dialogue. The interface is for experimental inspection, not production use. All prompts, reference continuations and generated outputs are preserved in `reports/generation_review.txt` and `.jsonl`.

## Scope limits

- This is a small character-level model, not a multi-billion-parameter language model.
- Super Attention uses Q/K/V and has quadratic cost in sequence length; it must not be described as a free speedup.
- Attention-Revers is a local causal implementation of the cord-force idea, not validation of all theoretical geometric properties.
- Full topological cord fusion, KAN/RAG/LoRA variants, multi-model distillation, a specialized hardware VPU, a fully adaptive online keyboard, production-grade online plasticity, distributed PKI/quorum, and mobile multi-agent systems are not fully implemented.
- AGI claims, superiority claims, latency/memory reductions in the source documents remain hypotheses; this experiment does not validate them.
- The supplied source archive did not include the 76-document OOD test file cited in its audit; it is explicitly absent from this deliverable.

## Reproducibility and integrity

- Training configuration: `artifacts/config.json`.
- Validation-selected checkpoint: `artifacts/arch_model.pt`.
- End-of-stage checkpoints: `artifacts/phase_1.pt` through `phase_3.pt`.
- Tokenizer: `artifacts/tokenizer.json`.
- Training history: `reports/train_history.json`.
- Holdout metrics: `reports/holdout_metrics.json`.
- Complete prompts/responses: `reports/generation_review.jsonl` and `.txt`.
- Data splits: `data/`.
- Theory and methodology sources: `docs/sources/`.
- Unit tests: `tests/`.

SHA-256 checksums and inventory are in `MANIFEST.sha256` and `release_manifest.json`. Run `python scripts/verify_release.py` after extraction.

## Research protocol

The supplied `docs/sources/prompt.txt` is retained as the controlling methodology. It requires no test leakage, retention of negative results, and no conversion of estimates into measured speed or quality gains.
