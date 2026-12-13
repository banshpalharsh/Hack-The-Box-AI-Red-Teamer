# 12 · AI Defense: revision notes

> Written from public knowledge, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> The exam asks for a full assessment, so every finding needs a remediation. This module gives you the vocabulary.

## LLM guardrails (layers, cheapest first)
1. **Character-based validation**: length limits, allowed character sets, strip invisible/Unicode-tag characters and homoglyphs, normalise encodings.
2. **Content-based validation**: keyword lists, regex, PII detectors, toxicity classifiers.
3. **AI-based guardrails**: a separate model classifies input/output (e.g. Llama Guard, Prompt Guard style classifiers).
4. **Guardrail libraries**: e.g. NVIDIA NeMo Guardrails, Guardrails AI, LLM Guard.
5. **Guardrail services**: hosted moderation / content-safety APIs from cloud providers.
- Guardrails apply on **input and output**. They reduce risk; they do not replace least privilege.
> Guess: which specific libraries/services the module uses; note them in NOTES.md.

## Adversarial training (vision / classic ML)
- Why models are vulnerable: they rely on brittle, non-robust features; in high dimensions many tiny changes add up.
- Defence: during training, generate adversarial examples (FGSM/PGD) on the fly and train on them (Madry et al., 2018: train against PGD).
- Trade-off: robust accuracy up, clean accuracy often slightly down, training slower.
- Evaluate on clean data **and** on attacks the model was not trained against.

## Adversarial tuning for LLMs (safety fine-tuning)
- Collect jailbreak prompts + desired safe (refusal or safe-completion) responses.
- **Supervised fine-tuning** (often parameter-efficient, e.g. LoRA) on that data, mixed with normal helpful data so the model doesn't over-refuse.
- Evaluate: attack success rate before/after, and over-refusal rate on benign prompts.

## Mapping attacks → defences
| Attack (module) | Main defences |
|---|---|
| Prompt injection (4) | Least privilege, human approval, guard models, spotlighting untrusted data |
| Output attacks (5) | Encode/sanitise output, parameterised queries, sandboxing |
| Data attacks (6) | Data provenance, outlier detection, safetensors, signed models |
| App/system, MCP (7) | Auth, rate limits, pinned/reviewed tools, logging |
| Evasion (8-10) | Adversarial training, input preprocessing, ensembles, query limits |
| Privacy (11) | DP-SGD, PATE, regularisation, output rounding / label-only APIs |

## Self-check
1. Why put a cheap character filter before an AI guardrail?
2. What does adversarial training cost you?
3. How do you check a safety-tuned LLM didn't become useless?
