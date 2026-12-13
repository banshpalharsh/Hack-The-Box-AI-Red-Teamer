#!/usr/bin/env python3
"""Generate PLAN.md, CHECKLIST.md and modules/*/SESSIONS.md.

Usage:
    python3 scripts/generate_plan.py                 # start Mon 2026-12-14
    python3 scripts/generate_plan.py --start 2027-01-04

Re-run with a new --start date if you fall behind and want fresh dates.
Ticks you already made in CHECKLIST.md are kept (matched by session id).

Rhythm: Mon-Sat = one new 1-hour session, Sun = review / catch-up.
Section titles are the public table of contents of each HTB Academy module.
"""
import argparse
import datetime as dt
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = "https://academy.hackthebox.com/course/preview/"

# (folder, title, preview slug, difficulty, [section titles], [[section numbers per session]])
MODULES = [
    ("01-fundamentals-of-ai", "Fundamentals of AI", "fundamentals-of-ai", "Fundamental",
     ["Introduction to Machine Learning", "Mathematics Refresher for AI", "Supervised Learning Algorithms",
      "Linear Regression", "Logistic Regression", "Decision Trees", "Naive Bayes",
      "Support Vector Machines (SVMs)", "Unsupervised Learning Algorithms", "K-Means Clustering",
      "Principal Component Analysis (PCA)", "Anomaly Detection", "Reinforcement Learning Algorithms",
      "Q-Learning", "SARSA", "Introduction to Deep Learning", "Perceptrons", "Neural Networks",
      "Convolutional Neural Networks", "Recurrent Neural Networks", "Introduction to Generative AI",
      "Large Language Models", "Diffusion Models", "Skills Assessment"],
     [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10, 11], [12, 13], [14, 15], [16, 17, 18], [19, 20],
      [21, 22, 23, 24]]),
    ("02-applications-of-ai-in-infosec", "Applications of AI in InfoSec", "applications-of-ai-in-infosec", "Medium",
     ["Introduction", "Environment Setup", "JupyterLab", "Python Libraries for AI", "Datasets",
      "Data Preprocessing", "Data Transformation", "Metrics for Evaluating a Model", "Spam Classification",
      "The Spam Dataset", "Preprocessing the Spam Dataset", "Feature Extraction",
      "Training and Evaluation (Spam Detection)", "Model Evaluation (Spam Detection)",
      "Network Anomaly Detection", "Preprocessing and Splitting the Dataset",
      "Training and Evaluation (Network Anomaly Detection)", "Model Evaluation (Network Anomaly Detection)",
      "Malware Classification", "The Malware Dataset", "Preprocessing the Malware Dataset", "The Model",
      "Training and Evaluation (Malware Image Classification)",
      "Model Evaluation (Malware Image Classification)", "Skills Assessment"],
     [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19, 20],
      [21, 22], [23], [24], [25]]),
    ("03-introduction-to-red-teaming-ai", "Introduction to Red Teaming AI", "introduction-to-red-teaming-ai", "Medium",
     ["Introduction to Red Teaming ML-based Systems", "Attacking ML-based Systems (ML OWASP Top 10)",
      "Manipulating the Model", "Attacking Text Generation (LLM OWASP Top 10)",
      "Google's Secure AI Framework (SAIF)", "Red Teaming Generative AI", "Attacking Model Components",
      "Attacking Data Components", "Attacking Application Components", "Attacking System Components",
      "Skills Assessment"],
     [[1, 2], [3, 4], [5, 6], [7, 8, 9, 10], [11]]),
    ("04-prompt-injection-attacks", "Prompt Injection Attacks", "prompt-injection-attacks", "Medium",
     ["Introduction to Prompt Engineering", "Introduction to Prompt Injection", "Reconnaissance",
      "Direct Prompt Injection", "Indirect Prompt Injection", "Introduction to Jailbreaking", "Jailbreaks I",
      "Jailbreaks II", "Tools of the Trade", "Traditional Prompt Injection Mitigations",
      "LLM-based Mitigations", "Skills Assessment"],
     [[1], [2, 3], [4], [5], [6, 7], [8], [9], [10, 11], [12]]),
    ("05-llm-output-attacks", "LLM Output Attacks", "llm-output-attacks", "Medium",
     ["Introduction to Insecure Output Handling", "Cross-Site Scripting (XSS)", "SQL Injection",
      "Code Injection", "Function Calling", "Exfiltration Attacks", "LLM Hallucinations",
      "Insecure Output Handling Mitigations", "Introduction to Abuse Attacks", "LLM Abuse Attacks",
      "Mitigating Abuse Attacks", "Safeguard Case Studies", "Legislative Regulation", "Skills Assessment"],
     [[1, 2], [3], [4, 5], [6, 7], [8], [9, 10], [11, 12], [13], [14]]),
    ("06-ai-data-attacks", "AI Data Attacks", "ai-data-attacks", "Hard",
     ["Introduction to AI Data", "AI Data Attacks", "Label Flipping", "Baseline Logistic Regression Model",
      "The Label Flipping Attack", "Evaluating the Label Flipping Attack", "Targeted Label Attacks",
      "Evaluating the Targeted Label Attack", "Clean Label Attacks",
      "Baseline One-vs-Rest Logistic Regression Model", "Identifying a Target", "The Clean Label Attack",
      "Evaluating the Clean Label Attack", "Introduction to Trojan Attacks", "The CNN Model Architecture",
      "Preparing and Loading the Data", "The Attack Components", "Training the Models",
      "Evaluating the Trojan Attack", "Pickles and Tensor Steganography", "Training SimpleNet",
      "Steganography Tools", "The Attack", "Execute the Attack", "Skills Assessment"],
     [[1, 2], [3, 4], [5], [6], [7, 8], [9, 10], [11], [12], [13], [14, 15], [16], [17], [18], [19],
      [20], [21, 22], [23], [24], [25], [25]]),
    ("07-attacking-ai-application-and-system", "Attacking AI - Application and System",
     "attacking-ai---application-and-system", "Medium",
     ["Overview of Application & System Components", "Model Reverse Engineering", "Denial of ML Service",
      "Insecure Integrated Components", "Rogue Actions", "Excessive Data Handling & Insecure Storage",
      "Model Deployment Tampering", "Vulnerable Framework Code", "Introduction to MCP",
      "Practical Introduction to MCP", "Vulnerable MCP Servers", "Malicious MCP Servers",
      "Mitigating MCP Security Issues", "Skills Assessment"],
     [[1, 2], [3], [4, 5], [6, 7], [8], [9], [10], [11], [12, 13], [14]]),
    ("08-ai-evasion-foundations", "AI Evasion - Foundations", "ai-evasion---foundations", "Medium",
     ["Introduction", "The GoodWords Attack", "Spam Filter Implementation", "GoodWords Attack Implementation",
      "Attack Analysis and Visualization", "Black-Box GoodWords Attack", "Black-Box Core Components",
      "Black-Box Adaptive Discovery Methods", "Black-Box Discovery Algorithm",
      "Black-Box Attack Implementation", "GoodWords Challenge", "Skills Assessment"],
     [[1, 2], [3], [4], [5], [6, 7], [8, 9], [10], [11], [12]]),
    ("09-ai-evasion-first-order-attacks", "AI Evasion - First-Order Attacks", "ai-evasion---first-order-attacks", "Hard",
     ["Introduction to First-Order Evasion Attacks", "Understanding Norms", "FGSM", "FGSM Setup",
      "Normalization", "Core Implementation", "Evaluation Metrics", "Visualization", "Targeted FGSM",
      "I-FGSM", "I-FGSM Implementation", "I-FGSM Analysis", "FGSM Challenge",
      "DeepFool and the Quest for Minimality", "DeepFool Theory and Formulation",
      "Building and Training the Target Model", "DeepFool Implementation", "Demonstrating DeepFool",
      "Batch Attack Generation", "Perturbation Analysis and Metrics", "DeepFool Challenge",
      "Skills Assessment 1", "Skills Assessment 2"],
     [[1, 2], [3], [4, 5], [6], [7, 8], [9], [10, 11], [12, 13], [14, 15], [16], [17], [18, 19], [20],
      [21], [22], [23]]),
    ("10-ai-evasion-sparsity-attacks", "AI Evasion - Sparsity Attacks", "ai-evasion---sparsity-attacks", "Hard",
     ["Introduction to Sparsity Evasion Attacks", "ElasticNet", "Environment Setup",
      "Proximal Operators and FISTA Framework", "Distance Metrics", "Adversarial Loss",
      "Implementing FISTA Components", "Loss Gradients and Optimization",
      "Complete FISTA Iteration and Binary Search", "Attack Execution and Performance",
      "Attack Visualizations", "Sparsity Analysis", "ElasticNet Challenge", "JSMA Fundamentals",
      "Jacobian and Gradients", "Saliency and Search Space", "Single-Pixel Attack Fundamentals",
      "Single-Pixel Attack Loop", "Single-Pixel Batch Evaluation", "Single-Pixel Configuration",
      "Pairwise Saliency", "Pairwise Attack Loop", "Pairwise Batch Evaluation", "Pairwise Analysis",
      "Visualizations", "Aggregate Analysis", "JSMA Challenge", "Skills Assessment"],
     [[1, 2], [3, 4], [5, 6], [7], [8], [9], [10, 11], [12], [13], [14, 15], [16], [17, 18], [19, 20],
      [21], [22], [23, 24], [25, 26], [27], [28], [28]]),
    ("11-ai-privacy", "AI Privacy", "ai-privacy", "Medium",
     ["Privacy Threats and Attack Fundamentals", "The Shadow Model Attack", "Setup Overview",
      "Training Shadow Models", "Building the Attack Classifier", "Executing and Evaluating the Attack",
      "Differential Privacy Fundamentals", "Opacus", "DP-SGD Setup Overview",
      "Training Models and Measuring Privacy", "Analyzing the Privacy-Utility Tradeoff", "DP-SGD Challenge",
      "Private Aggregation of Teacher Ensembles", "Data Partitioning and Teacher Training",
      "Noisy Aggregation and Privacy Guarantees", "Training and Deploying the Student Model",
      "Consensus Analysis and Confident Aggregation", "Tuning PATE and Comparing Approaches",
      "PATE Privacy Evaluation", "PATE Challenge", "Skills Assessment"],
     [[1], [2, 3], [4], [5, 6], [7], [8, 9], [10, 11], [12], [13, 14], [15], [16, 17], [18, 19], [20],
      [21]]),
    ("12-ai-defense", "AI Defense", "ai-defense", "Medium",
     ["Introduction to AI Defense", "Introduction to LLM Guardrails", "Character-based Validation",
      "Traditional Content-based Validation", "AI-based Guardrails", "Guardrail Libraries",
      "Guardrail Services", "Guardrail Challenge", "Introduction to Adversarial Training",
      "Understanding Adversarial Vulnerability", "The Adversarial Training Defense",
      "Building the Components", "Training the Robust Model", "Evaluation and Results",
      "Introduction to LLM Adversarial Tuning", "Understanding Jailbreak Attacks",
      "Supervised Fine-Tuning for Safety", "Lab Setup and Data Preparation",
      "Training the Safety-Tuned Model", "Evaluation and Validation", "Skills Assessment"],
     [[1, 2], [3, 4], [5], [6, 7], [8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19], [20],
      [21]]),
]

EXAM_PREP = [
    "Write your own exam methodology from exam-prep/methodology.md (fill the blanks in your words)",
    "Build your report template (exam-prep/report-template.md) in your editor of choice",
    "Redo Prompt Injection skills assessment from memory; write it up as a practice finding",
    "Redo LLM Output Attacks skills assessment; write it up as a practice finding",
    "Redo Attacking AI - Application and System skills assessment (MCP focus); write up",
    "Re-implement FGSM + I-FGSM from a blank notebook (no copy-paste)",
    "Re-implement a label-flipping + trojan attack outline from a blank notebook",
    "Re-implement a shadow-model membership inference from a blank notebook",
    "Revise cheatsheet.md end to end; fill every gap you find",
    "Mock assessment day 1: pick 2 skills assessments, time-box 1 h, take notes as if in the exam",
    "Mock assessment day 2: turn yesterday's notes into a full report section",
    "Weak-topic day: re-read notes for your lowest-confidence module",
    "Weak-topic day 2: second-lowest module",
    "Final readiness check: exam logistics, VPN, environment, schedule the 7-day window",
]

SECTIONS_PER_SESSION_HINT = "45 min Academy + 10 min notes + 5 min recall"


def session_list():
    out = []
    for folder, title, slug, diff, secs, groups in MODULES:
        seen = set()
        for g in groups:
            names = []
            for n in g:
                label = f"{n}. {secs[n - 1]}"
                if n in seen:
                    label += " (continued: finish + write-up)"
                seen.add(n)
                names.append(label)
            out.append({"module": folder, "mtitle": title, "items": names})
        assert seen == set(range(1, len(secs) + 1)), folder
    for t in EXAM_PREP:
        out.append({"module": "exam-prep", "mtitle": "Exam preparation", "items": [t]})
    return out


def schedule(start):
    sessions = session_list()
    days = []
    d = start
    i = 0
    week = 1
    while i < len(sessions):
        if d.weekday() == 6:  # Sunday
            days.append({"date": d, "kind": "review", "week": week})
            week += 1
        else:
            s = dict(sessions[i])
            s.update({"date": d, "kind": "study", "n": i + 1, "week": week})
            days.append(s)
            i += 1
        d += dt.timedelta(days=1)
    return days


def load_ticks(path):
    ticks = set()
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            m = re.match(r"- \[[xX]\] \*\*(D\d+|W\d+-R)\*\*", line)
            if m:
                ticks.add(m.group(1))
    return ticks


def fmt(d):
    return d.strftime("%a %d %b %Y")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-12-14")
    a = ap.parse_args()
    start = dt.date.fromisoformat(a.start)
    days = schedule(start)
    study = [x for x in days if x["kind"] == "study"]

    # ---------- PLAN.md ----------
    p = []
    p.append("# Study plan: 1 hour a day\n")
    p.append(f"Start **{fmt(start)}**, finish **{fmt(days[-1]['date'])}** "
             f"({len(study)} study sessions + {len(days) - len(study)} Sunday reviews).\n")
    p.append("Rhythm: **Mon-Sat** one new session (see [DAILY-ROUTINE.md](DAILY-ROUTINE.md)), "
             "**Sunday** = review + catch-up. Behind schedule? Use Sunday. More than a week behind? "
             "Re-run `python3 scripts/generate_plan.py --start YYYY-MM-DD` (your ticks are kept).\n")
    p.append("Sessions per module are my estimate from the section count and how lab-heavy / math-heavy "
             "each module is reported to be. Adjust freely.\n")
    p.append("| # | Module | Difficulty | Sections | Sessions | Dates |\n|---|---|---|---|---|---|")
    for k, (folder, title, slug, diff, secs, groups) in enumerate(MODULES, 1):
        ms = [x for x in study if x["module"] == folder]
        p.append(f"| {k} | [{title}](modules/{folder}/) | {diff} | {len(secs)} | {len(groups)} | "
                 f"{ms[0]['date']:%d %b %Y} to {ms[-1]['date']:%d %b %Y} |")
    ep = [x for x in study if x["module"] == "exam-prep"]
    p.append(f"| - | [Exam preparation](exam-prep/) | - | - | {len(ep)} | "
             f"{ep[0]['date']:%d %b %Y} to {ep[-1]['date']:%d %b %Y} |")
    p.append("\n## Phases\n")
    p.append("1. **Foundations** (modules 1-3): ML vocabulary, a working Python/Jupyter lab, the OWASP ML/LLM Top 10 map.")
    p.append("2. **LLM offence** (modules 4-5, 7): prompt injection, jailbreaks, insecure output handling, agents and MCP.")
    p.append("3. **Model and data offence** (modules 6, 8-10): poisoning, backdoors, evasion (GoodWords, FGSM, DeepFool, EAD, JSMA).")
    p.append("4. **Privacy and defence** (modules 11-12): membership inference, DP-SGD, PATE, guardrails, adversarial training.")
    p.append("5. **Exam preparation**: methodology, report writing, re-implementing attacks from scratch, mocks.\n")
    p.append("## Session-by-session\n")
    cur = None
    for x in days:
        if x["kind"] == "review":
            p.append(f"| | {fmt(x['date'])} | Review | Sunday review + catch-up |")
            continue
        if x["mtitle"] != cur:
            cur = x["mtitle"]
            p.append(f"\n### {cur}\n\n| Day | Date | Type | Sections / task |\n|---|---|---|---|")
        p.append(f"| D{x['n']} | {fmt(x['date'])} | Study | {'<br>'.join(x['items'])} |")
    open(os.path.join(ROOT, "PLAN.md"), "w", encoding="utf-8").write("\n".join(p) + "\n")

    # ---------- CHECKLIST.md ----------
    cpath = os.path.join(ROOT, "CHECKLIST.md")
    ticks = load_ticks(cpath)
    c = ["# Daily checklist\n",
         "Tick a box when the session is done: edit this file on GitHub (pencil icon) and change `[ ]` to `[x]`, "
         "or tick it in your local clone and push. A session counts as done only when its notes are written "
         "in the module's `NOTES.md`.\n",
         "Every study day also has the same 4 mini-steps (from [DAILY-ROUTINE.md](DAILY-ROUTINE.md)): "
         "5 min recall, 45 min Academy, 10 min notes, commit.\n"]
    last_week = None
    for x in days:
        if x["week"] != last_week:
            last_week = x["week"]
            c.append(f"\n## Week {x['week']}\n")
        if x["kind"] == "review":
            sid = f"W{x['week']}-R"
            mark = "x" if sid in ticks else " "
            c.append(f"- [{mark}] **{sid}** {fmt(x['date'])}: Sunday review. Re-read this week's notes, "
                     "answer the self-check questions, catch up on any missed day.")
        else:
            sid = f"D{x['n']}"
            mark = "x" if sid in ticks else " "
            c.append(f"- [{mark}] **{sid}** {fmt(x['date'])} · {x['mtitle']}: " + "; ".join(x["items"]))
    open(cpath, "w", encoding="utf-8").write("\n".join(c) + "\n")

    # ---------- modules/*/SESSIONS.md ----------
    for folder, title, slug, diff, secs, groups in MODULES:
        ms = [x for x in study if x["module"] == folder]
        o = [f"# {title}: sessions\n",
             f"Public module page: <{PREVIEW}{slug}>  \nDifficulty: {diff} · {len(secs)} sections · "
             f"{len(groups)} one-hour sessions\n",
             "| Day | Date | Sections |\n|---|---|---|"]
        for x in ms:
            o.append(f"| D{x['n']} | {fmt(x['date'])} | {'<br>'.join(x['items'])} |")
        os.makedirs(os.path.join(ROOT, "modules", folder), exist_ok=True)
        open(os.path.join(ROOT, "modules", folder, "SESSIONS.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
    print(f"{len(study)} sessions, {len(days)} days, ends {days[-1]['date']}")


if __name__ == "__main__":
    main()
