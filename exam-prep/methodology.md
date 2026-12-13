# My COAE methodology (fill this in during exam prep, D150+)

## 7-day shape (suggested; adjust when you see the exam scope)
| Day | Focus |
|---|---|
| 1 | Read scope/rules twice. Recon: map every AI component (LLM apps, classifiers, data pipelines, model files, MCP/tools). Start the report skeleton. |
| 2-4 | Attack, layer by layer (below). Write each finding up **the same day** while evidence is fresh. |
| 5 | Remaining targets, re-verify findings, collect missing screenshots. |
| 6 | Report: executive summary, risk ratings, remediation. |
| 7 | Proofread, check every finding reproduces, submit early. |

## Per-component checklist
**LLM applications**
- [ ] System prompt leakage, direct injection, indirect injection via every data channel
- [ ] Jailbreak of safety behaviour where in scope
- [ ] Output sinks: XSS, SQLi, command/code injection, tool-call abuse, exfiltration via rendered links/images
- [ ] Excessive agency: what tools, with what privileges?

**Agents / MCP / integrations**
- [ ] Enumerate tools and descriptions; look for poisoning, missing auth, injection in arguments, path traversal, SSRF
- [ ] Rate limits / cost abuse

**Classic ML models**
- [ ] Black-box or white-box? Query budget?
- [ ] Evasion: GoodWords-style for text, FGSM/I-FGSM/DeepFool/EAD/JSMA for images
- [ ] Extraction: do outputs leak scores?

**Data and artifacts**
- [ ] Can I influence training data? Label flipping, clean-label, backdoor
- [ ] Model files: pickle loading, steganography, tampering with deployment

**Privacy**
- [ ] Membership inference (shadow models), memorised data extraction
- [ ] Are DP or other defences in place? Measure them

## Evidence habits
- Log every prompt and response with a timestamp. Record success rate over N tries for anything non-deterministic.
- Save code you write per finding in a folder named after the finding.
