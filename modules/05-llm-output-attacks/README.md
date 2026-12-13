# 05 · LLM Output Attacks: revision notes

> Written from general web-security and LLM knowledge, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> One rule covers the whole first half: **treat LLM output as untrusted user input.**

## Insecure output handling
The LLM's text is passed to a sink without validation/encoding. Attacker controls the LLM's output (via prompt injection, direct or indirect), so they control what reaches the sink.

| Sink | Classic bug it becomes | Fix |
|---|---|---|
| Browser (rendered HTML/Markdown) | **XSS** (stored if the reply is saved and shown to others) | Context-aware output encoding, sanitiser, CSP |
| SQL query built from output | **SQL injection** | Parameterised queries, least-privilege DB user, never let the model write raw SQL to prod |
| Shell / `eval` / code runner | **Command / code injection** → RCE | Sandboxing, allow-lists, no `eval` |
| Function / tool calling | Model picks tool + arguments; attacker steers it into dangerous calls | Validate arguments server-side, confirm sensitive actions, least privilege |

## Data exfiltration through output
- **Markdown image trick (concept)**: if the chat UI renders images, a reply containing an image URL with data in the query string makes the victim's browser send that data to an attacker server. Mitigation: don't auto-render external images, or allow-list domains.
- Links the user is tricked into clicking.
- Tool calls that send email / HTTP requests.

## Hallucinations
- Model states false things confidently. Security angles: invented package names (**"slopsquatting"**: attacker registers the hallucinated package), fake citations, wrong security advice.
- Mitigation: grounding (RAG), verification, telling users the output can be wrong.

## Abuse attacks
Using the model to produce harmful content at scale: misinformation, phishing text, hate speech, fraud scripts. Not a "bug" in the app, but a risk the provider must control.
- Mitigations: usage policies, content classifiers on input and output, rate limits, monitoring, watermarking/provenance.
- Safeguard case studies: look at how providers publish model cards / system cards and red-team results.

## Regulation (high level, check dates when you study)
- **EU AI Act**: risk-based tiers (unacceptable, high, limited, minimal) plus obligations for general-purpose AI models.
- **US**: executive orders and NIST AI RMF (voluntary framework). Policy changes often: note what the module says.
> Guess: exact laws covered; record them in NOTES.md.

## Self-check
1. An LLM chatbot stores replies and shows them in an admin panel. What bug class and how bad?
2. Why is parameterising the query better than asking the model to "write safe SQL"?
3. Explain the markdown-image exfiltration idea in two sentences.
4. What is slopsquatting?
