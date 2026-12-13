# 03 · Introduction to Red Teaming AI: revision notes

> Written from public frameworks (OWASP, Google SAIF), not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> This module is the **map** for the whole path. Know the categories cold; the exam is a full assessment and you will need to say *which* risk each finding is.

## What is AI red teaming?
Testing an AI-powered system the way an attacker would, across **four component layers**:
| Layer | Examples of what can go wrong | Path module |
|---|---|---|
| Model | Evasion, model extraction, membership inference | 8-11 |
| Data | Poisoning, label flipping, backdoors, leaked training data | 6, 11 |
| Application | Prompt injection, insecure output handling, excessive agency | 4, 5, 7 |
| System | Insecure model files (pickle), deployment tampering, vulnerable frameworks, MCP | 7 |

## OWASP Machine Learning Security Top 10 (2023)
ML01 Input manipulation (evasion) · ML02 Data poisoning · ML03 Model inversion · ML04 Membership inference · ML05 Model theft · ML06 AI supply chain · ML07 Transfer learning attack · ML08 Model skewing · ML09 Output integrity · ML10 Model poisoning.

## OWASP Top 10 for LLM Applications (2025 edition)
LLM01 Prompt injection · LLM02 Sensitive information disclosure · LLM03 Supply chain · LLM04 Data and model poisoning · LLM05 Improper output handling · LLM06 Excessive agency · LLM07 System prompt leakage · LLM08 Vector and embedding weaknesses · LLM09 Misinformation · LLM10 Unbounded consumption.
> Guess: the module may use the older 2023 list (LLM01 Prompt Injection, LLM02 Insecure Output Handling, ...). Learn both numbering schemes; check which one the module uses and note it in NOTES.md.

## Google Secure AI Framework (SAIF)
Six core elements: strong security foundations for AI; extend detection and response to AI; automate defences; harmonise platform controls; adapt controls with fast feedback (incl. red teaming); contextualise AI risk in business processes. SAIF also maps risks to the model / data / application / infrastructure components, which lines up with the four layers above.

## Red teaming generative AI: how it differs
- Output is **non-deterministic**: repeat each test several times and record the success rate.
- Harms are broader than security: toxicity, misinformation, bias, privacy.
- Inputs are natural language, so "payloads" are creative text, not fixed strings.
- Report reproducibility details: model/version, temperature, full prompt, number of tries.

## Reusable assessment checklist
- [ ] Identify the model type, provider, and where it sits in the app.
- [ ] Find all inputs that reach the model (direct user text, documents, web pages, tool results).
- [ ] Find all outputs and where they go (browser, DB, shell, other tools).
- [ ] Identify training/fine-tuning data sources and who can influence them.
- [ ] Check model artifacts and serving stack (file formats, frameworks, versions).
- [ ] Map each finding to an OWASP ID and to a layer.

## Self-check
1. Give one example finding per layer.
2. What is the difference between LLM01 and LLM05?
3. Why should a gen-AI finding include a success rate?
