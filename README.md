# HTB AI Red Teamer: 1-hour-a-day prep and revision notes

Personal study repo for the [Hack The Box Academy **AI Red Teamer** job-role path](https://academy.hackthebox.com/path/preview/ai-red-teamer) (12 modules, 230 sections) and its exam, **HTB Certified Offensive AI Expert (HTB COAE)**.

> Notes here are written in my own words from public sources (OWASP, papers, public module tables of contents). No Academy content, lab answers or flags are copied, per HTB's terms. Keep it that way when you add notes.

## Start here
| File | What it is |
|---|---|
| [PLAN.md](PLAN.md) | Full schedule: 163 one-hour sessions + Sunday reviews, **Mon 14 Dec 2026 → Mon 21 Jun 2027** |
| [CHECKLIST.md](CHECKLIST.md) | Tick-box list of every day. Tick one box per day |
| [DAILY-ROUTINE.md](DAILY-ROUTINE.md) | How to spend each 60 minutes |
| [modules/](modules/) | One folder per module: `README.md` (revision notes), `SESSIONS.md` (which sections each day), `NOTES.md` (your own notes) |
| [exam-prep/](exam-prep/) | Exam facts, methodology, report template, one-page cheatsheet |
| [RESOURCES.md](RESOURCES.md) | Free outside references (OWASP, MITRE ATLAS, papers, tools) |

## Modules
| # | Module | Difficulty | Sections | Sessions |
|---|---|---|---|---|
| 1 | [Fundamentals of AI](modules/01-fundamentals-of-ai/) | Fundamental | 24 | 10 |
| 2 | [Applications of AI in InfoSec](modules/02-applications-of-ai-in-infosec/) | Medium | 25 | 14 |
| 3 | [Introduction to Red Teaming AI](modules/03-introduction-to-red-teaming-ai/) | Medium | 11 | 5 |
| 4 | [Prompt Injection Attacks](modules/04-prompt-injection-attacks/) | Medium | 12 | 9 |
| 5 | [LLM Output Attacks](modules/05-llm-output-attacks/) | Medium | 14 | 9 |
| 6 | [AI Data Attacks](modules/06-ai-data-attacks/) | Hard | 25 | 20 |
| 7 | [Attacking AI - Application and System](modules/07-attacking-ai-application-and-system/) | Medium | 14 | 10 |
| 8 | [AI Evasion - Foundations](modules/08-ai-evasion-foundations/) | Medium | 12 | 9 |
| 9 | [AI Evasion - First-Order Attacks](modules/09-ai-evasion-first-order-attacks/) | Hard | 23 | 16 |
| 10 | [AI Evasion - Sparsity Attacks](modules/10-ai-evasion-sparsity-attacks/) | Hard | 28 | 20 |
| 11 | [AI Privacy](modules/11-ai-privacy/) | Medium | 21 | 14 |
| 12 | [AI Defense](modules/12-ai-defense/) | Medium | 21 | 13 |
| - | [Exam preparation](exam-prep/) | - | - | 14 |

## Behind schedule?
Use Sunday to catch up. If you slip more than a week, re-date the whole plan (your ticks are kept):
```bash
python3 scripts/generate_plan.py --start 2027-01-04
```

## Repo hygiene
- Never commit credentials, VPN `.ovpn` files, flags, or Academy material. `.gitignore` blocks the common ones.
- Datasets, model weights and notebooks' outputs stay local (`labs/` is ignored).
- Consider making this repo **private** (Settings → General → Danger Zone → Change visibility) if you start adding lab-specific notes.
