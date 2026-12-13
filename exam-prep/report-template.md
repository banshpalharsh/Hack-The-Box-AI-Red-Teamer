# <Client> AI Security Assessment: Report template

1. **Cover page**: title, client, dates, version, your name.
2. **Executive summary** (1 page, non-technical): scope, overall risk, top 3 findings, top 3 recommendations.
3. **Scope and methodology**: systems tested, approach (layers: model / data / application / system), frameworks used (OWASP LLM Top 10, OWASP ML Top 10, MITRE ATLAS).
4. **Findings summary table**: ID · title · severity · affected component · OWASP/ATLAS mapping · status.
5. **Detailed findings** (one per finding):

```
### F-01 <Short, specific title>
Severity: Critical / High / Medium / Low (with justification: impact x likelihood)
Affected component:
Mapping: OWASP LLM01 / ML02 / ATLAS AML.T00xx
Description: what is wrong and why it matters (2-4 sentences)
Steps to reproduce: numbered, exact inputs, model settings, success rate over N tries
Evidence: screenshots / output snippets / metrics (e.g. accuracy before vs after)
Impact: what an attacker gains
Remediation: concrete fix first, defence-in-depth second
References:
```

6. **Appendix**: tooling, code listings, raw logs.

Tip: write findings as you go during the exam; leave only the summary and polishing for the last two days.
