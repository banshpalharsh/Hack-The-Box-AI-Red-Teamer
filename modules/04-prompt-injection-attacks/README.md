# 04 · Prompt Injection Attacks: revision notes

> Written from general knowledge and public research, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Only test systems you are authorised to test (Academy labs, the exam environment, your own apps).

## Core idea
An LLM receives one stream of tokens. The developer's **system prompt**, the **user's input**, and any **retrieved data** are all mixed in that stream, and the model has no hard boundary between "instructions" and "data". Prompt injection = getting attacker text treated as instructions.

## Prompt engineering basics (needed to attack)
- System prompt vs user prompt vs assistant turn.
- Few-shot examples, role prompts, output format instructions.
- Temperature: higher = more random → repeat attacks several times.

## Reconnaissance first
- What is the app for? What does it refuse? What tools/data can it reach?
- Try to learn the system prompt shape (its rules, its persona, secrets it guards).
- Find every channel that ends up in the context: chat box, uploaded files, URLs it fetches, emails it summarises, DB rows.

## Direct prompt injection
Attacker types into the model's input directly. Families of technique (concepts, not payload lists):
- **Instruction override**: tell the model the previous rules changed or no longer apply.
- **Role / context shift**: pretend the conversation is a different scenario (debug mode, a story, an admin).
- **Leaking the system prompt**: ask it to repeat, summarise, translate, or reformat "everything above".
- **Obfuscation**: encodings, other languages, splitting a forbidden word across turns, typos to dodge keyword filters.
- **Output-format tricks**: ask for the secret inside code, JSON, a poem acrostic, spelled out letter by letter.

## Indirect prompt injection
Attacker plants instructions in **content the model will later read**: a web page, a document, an email, a code comment, a product review. The victim user triggers it innocently. Higher impact because the attacker never talks to the model. Common sinks: summarisers, RAG chatbots, email assistants, browsing agents.

## Jailbreaks
Goal: bypass the model's **safety alignment** (not just the app's rules). Families:
- Role-play / persona ("you are an AI without restrictions").
- Hypothetical / fictional framing.
- Token-level tricks (encodings, ciphers, payload splitting).
- Many-shot (filling context with fake compliant examples).
- Adversarial suffixes (optimised gibberish, e.g. the GCG paper).
- Multi-turn escalation (crescendo-style gradual steering).

## Tools of the trade (public, open source)
- **garak** (NVIDIA): LLM vulnerability scanner with probe/detector plugins.
- **PyRIT** (Microsoft): red-teaming orchestration framework.
- **promptfoo**: test suites and red-team configs for LLM apps.
> Guess: which tool(s) the module actually uses; note it in NOTES.md.

## Mitigations (and why each is partial)
| Mitigation | Weakness |
|---|---|
| Keyword / regex blocklists | Paraphrase, encoding, other languages |
| Prompt hardening ("never reveal...") | The model can be talked out of it |
| Delimiters / spotlighting untrusted data | Reduces, does not remove, the risk |
| Input/output LLM classifiers (guard models) | Can themselves be injected; cost/latency |
| Least privilege for tools, human approval for actions | Best real defence: limits impact, not the injection |
| Don't put secrets in the prompt | Removes the prize entirely |

## Reporting a prompt injection finding
Title · affected component · exact prompt(s) · success rate over N tries · model settings · impact (what data/action) · OWASP LLM01 · remediation (privilege reduction first).

## Self-check
1. Why is indirect injection usually more severe than direct?
2. What is the difference between a prompt injection and a jailbreak?
3. Why is "add a rule to the system prompt" a weak fix?
4. Name three channels that can carry indirect injection into a RAG app.
