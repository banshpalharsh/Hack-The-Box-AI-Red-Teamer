# One-page cheatsheet (grow this every Sunday)

**Layers**: model · data · application · system.  **Frameworks**: OWASP LLM Top 10 (2025), OWASP ML Top 10, MITRE ATLAS, Google SAIF, NIST AI RMF.

**Prompt injection**: system/user/data share one context → direct, indirect (via documents, web, tools), jailbreaks (role-play, hypotheticals, encoding, many-shot, multi-turn, adversarial suffix). Fix: least privilege + approval, guard models, no secrets in prompts.

**Output handling**: LLM output = untrusted input. XSS, SQLi, command/code injection, tool-call abuse, markdown-image exfiltration, hallucinated packages.

**Data attacks**: label flipping (random/targeted) · clean-label (correct labels, perturbed features) · backdoor (trigger → class; measure clean acc + ASR) · pickle RCE · weight steganography. Fix: provenance, safetensors, `weights_only=True`, scanning.

**App/system**: extraction, DoS/cost, insecure plugins, excessive agency, insecure storage, deployment tampering, framework CVEs. **MCP**: tool poisoning, rug pull, shadowing, classic injection in tool args.

**Evasion**: GoodWords (add ham words; white-box via weights, black-box via queries) · FGSM `x+ε·sign(∇x L)` · I-FGSM (steps + clip) · DeepFool (min L2, linearise, step to nearest boundary) · EAD (L1+L2, FISTA, shrinkage, binary search c) · JSMA (Jacobian saliency, change few pixels).

**Privacy**: membership inference via shadow models (overfitting leaks) · DP-SGD = clip per-example grads + Gaussian noise, ε budget (Opacus) · PATE = teachers on disjoint data, noisy vote, release student only.

**Defence**: guardrails (char → content → AI-based → libraries/services) · adversarial training (PGD; robust vs clean accuracy) · safety fine-tuning (attack success rate vs over-refusal).
