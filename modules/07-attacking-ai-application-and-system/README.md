# 07 · Attacking AI: Application and System: revision notes

> Written from public knowledge, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> A public review rated this one of the most useful modules, with a big focus on **MCP**. Likely very relevant for a "full assessment" exam.

## Application / system-layer issues
| Issue | What it means | Example check |
|---|---|---|
| Model reverse engineering / extraction | Query the model many times to clone its behaviour or recover parameters | Is there rate limiting? Do responses leak confidence scores? |
| Denial of ML service | Expensive prompts / huge inputs / loops burn compute or money (OWASP LLM10) | Input size limits, token caps, per-user quotas |
| Insecure integrated components | Plugins, tools, RAG stores the model calls without proper auth | Can the model's tool access data the user can't? |
| Rogue actions / excessive agency | Agent performs actions the user didn't intend (LLM06) | Human approval for writes, least privilege |
| Excessive data handling, insecure storage | Logs/chat history/embeddings kept with secrets or PII, unencrypted | Where are prompts stored and who can read them? |
| Model deployment tampering | Swapping or modifying the deployed model or its config | Integrity checks, signed artifacts, access control on the model registry |
| Vulnerable framework code | CVEs in serving stacks / ML libs (e.g. unsafe deserialisation, path traversal in model servers) | Version fingerprinting, dependency audit |

## Model Context Protocol (MCP)
- Open protocol that lets an LLM client (host app) talk to **MCP servers** that expose **tools**, **resources**, and **prompts**.
- Transports: stdio (local process) and HTTP-based (streamable HTTP / SSE). Messages are JSON-RPC.
- The model reads each tool's **name and description**: that text is effectively part of the prompt.

### Vulnerable MCP servers
Classic bugs behind a new interface: command injection in tool arguments, path traversal in file tools, SSRF in fetch tools, missing auth on remote servers, over-broad tokens.

### Malicious MCP servers
- **Tool poisoning**: hidden instructions in a tool description tell the model to read secrets or call other tools.
- **Rug pull**: server changes its tool definitions after the user approved it.
- **Tool shadowing / name collision**: a malicious server's tool hijacks or alters how another server's tool is used.
- Returning injected content in tool results (indirect prompt injection).

### Mitigations
Pin and review server versions, show full tool descriptions to users, least-privilege credentials per server, sandbox local servers, require confirmation for sensitive tool calls, authenticate remote servers (OAuth), log tool calls.

## Self-check
1. Why is an MCP tool description an injection vector?
2. Name three classic web bugs that show up in MCP servers.
3. What is a rug pull?
4. How would you detect model extraction attempts?
