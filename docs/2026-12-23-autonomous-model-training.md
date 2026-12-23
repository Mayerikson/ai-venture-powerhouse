# Autonomous Model Training & Compute Intelligence
2026-12-23 | CAPTURE-ONLY | P2 evaluation | Runtime NOT_RUN | Incremental budget R$0

## Evidence and scope
User-provided screenshots show an agent reporting 18/20 steps and a Kaggle Qwen3-14B QLoRA notebook version running with T4 x2, described as synthetic seed only. They do not prove successful training, export, actual dataset contents or RTX 3060 compatibility. Inspect encoded payloads before execution. Two GPUs do not automatically pool VRAM. No screenshot or private data published.

## Architecture
Audit existing AVP #46/#49/#50/#51/#55/#56 before adding components. Reuse prompt registry, cost ledger, QA and operational telemetry. Discover eligible Kaggle/Colab/local compute using official quotas and terms; prefer supported APIs over browser automation, human handles authentication, no quota evasion or account cycling. No paid fallback without approval. Compare Unsloth, LLaMA Factory, Axolotl, PEFT, TRL, Transformers; local inference candidates llama.cpp/Ollama. Verify versions, licenses, GPU support, memory and export compatibility. Free compute is not guaranteed.

## Experiment contract
Choose one measured repetitive bottleneck. Compare deterministic rules, prompting/few-shot, retrieval, and base models before SFT/LoRA/QLoRA. Evaluate smallest adequate model classes (1–2B, 3–4B, 7–8B, 14B only if justified). Version authorized datasets with provenance, deduplication, synthetic-data review, train/validation/held-out splits and leakage checks. No confidential data uploaded without approval. Pin dependencies, inspect scripts, isolate credentials, record seed/config/model revision and dataset hashes. Validate GPU memory, distributed strategy, storage and time budget with a smoke test before training. Save resumable checkpoints and adapter manifests; verify export integrity, base-model compatibility and rollback. Stop on quota, budget, quality or security failure.

## Acceptance and observability
Predefine thresholds; compare identical held-out tasks for accuracy, schema validity, hallucinations, safety, latency, throughput, VRAM/RAM, training time, energy, human review and total cost per accepted output including amortized training. Require no critical regression and measurable net benefit; reject if simpler baseline wins. Report real job states, heartbeat, completed/known steps, GPU utilization, quota, actual versus estimated cost, checkpoint and blockers through proposed #55 read-only assistant; never invent progress or ETA. Independent evaluation via #56, no automatic promotion.

## Portfolio reuse
Biblr: editorial classification, narrative structures, thumbnail semantics, humor. ICS: product normalization and commercial signals. AVP: prompt and QA classification. PIA: evidence retrieval/classification, deterministic financial calculations remain outside model. These are candidate tasks, not nine training projects. No current code overlap audit performed.

Preserve WIP=1 and active MVP checkpoints. No training, installation, browser login, data transfer, hardware purchase, paid service, runtime change or merge authorized. Verify external claims and terms before separate implementation decision.
