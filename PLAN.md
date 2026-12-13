# Study plan: 1 hour a day

Start **Mon 14 Dec 2026**, finish **Mon 21 Jun 2027** (163 study sessions + 27 Sunday reviews).

Rhythm: **Mon-Sat** one new session (see [DAILY-ROUTINE.md](DAILY-ROUTINE.md)), **Sunday** = review + catch-up. Behind schedule? Use Sunday. More than a week behind? Re-run `python3 scripts/generate_plan.py --start YYYY-MM-DD` (your ticks are kept).

Sessions per module are my estimate from the section count and how lab-heavy / math-heavy each module is reported to be. Adjust freely.

| # | Module | Difficulty | Sections | Sessions | Dates |
|---|---|---|---|---|---|
| 1 | [Fundamentals of AI](modules/01-fundamentals-of-ai/) | Fundamental | 24 | 10 | 14 Dec 2026 to 24 Dec 2026 |
| 2 | [Applications of AI in InfoSec](modules/02-applications-of-ai-in-infosec/) | Medium | 25 | 14 | 25 Dec 2026 to 09 Jan 2027 |
| 3 | [Introduction to Red Teaming AI](modules/03-introduction-to-red-teaming-ai/) | Medium | 11 | 5 | 11 Jan 2027 to 15 Jan 2027 |
| 4 | [Prompt Injection Attacks](modules/04-prompt-injection-attacks/) | Medium | 12 | 9 | 16 Jan 2027 to 26 Jan 2027 |
| 5 | [LLM Output Attacks](modules/05-llm-output-attacks/) | Medium | 14 | 9 | 27 Jan 2027 to 05 Feb 2027 |
| 6 | [AI Data Attacks](modules/06-ai-data-attacks/) | Hard | 25 | 20 | 06 Feb 2027 to 01 Mar 2027 |
| 7 | [Attacking AI - Application and System](modules/07-attacking-ai-application-and-system/) | Medium | 14 | 10 | 02 Mar 2027 to 12 Mar 2027 |
| 8 | [AI Evasion - Foundations](modules/08-ai-evasion-foundations/) | Medium | 12 | 9 | 13 Mar 2027 to 23 Mar 2027 |
| 9 | [AI Evasion - First-Order Attacks](modules/09-ai-evasion-first-order-attacks/) | Hard | 23 | 16 | 24 Mar 2027 to 10 Apr 2027 |
| 10 | [AI Evasion - Sparsity Attacks](modules/10-ai-evasion-sparsity-attacks/) | Hard | 28 | 20 | 12 Apr 2027 to 04 May 2027 |
| 11 | [AI Privacy](modules/11-ai-privacy/) | Medium | 21 | 14 | 05 May 2027 to 20 May 2027 |
| 12 | [AI Defense](modules/12-ai-defense/) | Medium | 21 | 13 | 21 May 2027 to 04 Jun 2027 |
| - | [Exam preparation](exam-prep/) | - | - | 14 | 05 Jun 2027 to 21 Jun 2027 |

## Phases

1. **Foundations** (modules 1-3): ML vocabulary, a working Python/Jupyter lab, the OWASP ML/LLM Top 10 map.
2. **LLM offence** (modules 4-5, 7): prompt injection, jailbreaks, insecure output handling, agents and MCP.
3. **Model and data offence** (modules 6, 8-10): poisoning, backdoors, evasion (GoodWords, FGSM, DeepFool, EAD, JSMA).
4. **Privacy and defence** (modules 11-12): membership inference, DP-SGD, PATE, guardrails, adversarial training.
5. **Exam preparation**: methodology, report writing, re-implementing attacks from scratch, mocks.

## Session-by-session


### Fundamentals of AI

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D1 | Mon 14 Dec 2026 | Study | 1. Introduction to Machine Learning<br>2. Mathematics Refresher for AI |
| D2 | Tue 15 Dec 2026 | Study | 3. Supervised Learning Algorithms<br>4. Linear Regression |
| D3 | Wed 16 Dec 2026 | Study | 5. Logistic Regression<br>6. Decision Trees |
| D4 | Thu 17 Dec 2026 | Study | 7. Naive Bayes<br>8. Support Vector Machines (SVMs) |
| D5 | Fri 18 Dec 2026 | Study | 9. Unsupervised Learning Algorithms<br>10. K-Means Clustering<br>11. Principal Component Analysis (PCA) |
| D6 | Sat 19 Dec 2026 | Study | 12. Anomaly Detection<br>13. Reinforcement Learning Algorithms |
| | Sun 20 Dec 2026 | Review | Sunday review + catch-up |
| D7 | Mon 21 Dec 2026 | Study | 14. Q-Learning<br>15. SARSA |
| D8 | Tue 22 Dec 2026 | Study | 16. Introduction to Deep Learning<br>17. Perceptrons<br>18. Neural Networks |
| D9 | Wed 23 Dec 2026 | Study | 19. Convolutional Neural Networks<br>20. Recurrent Neural Networks |
| D10 | Thu 24 Dec 2026 | Study | 21. Introduction to Generative AI<br>22. Large Language Models<br>23. Diffusion Models<br>24. Skills Assessment |

### Applications of AI in InfoSec

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D11 | Fri 25 Dec 2026 | Study | 1. Introduction<br>2. Environment Setup |
| D12 | Sat 26 Dec 2026 | Study | 3. JupyterLab<br>4. Python Libraries for AI |
| | Sun 27 Dec 2026 | Review | Sunday review + catch-up |
| D13 | Mon 28 Dec 2026 | Study | 5. Datasets<br>6. Data Preprocessing |
| D14 | Tue 29 Dec 2026 | Study | 7. Data Transformation<br>8. Metrics for Evaluating a Model |
| D15 | Wed 30 Dec 2026 | Study | 9. Spam Classification<br>10. The Spam Dataset |
| D16 | Thu 31 Dec 2026 | Study | 11. Preprocessing the Spam Dataset<br>12. Feature Extraction |
| D17 | Fri 01 Jan 2027 | Study | 13. Training and Evaluation (Spam Detection)<br>14. Model Evaluation (Spam Detection) |
| D18 | Sat 02 Jan 2027 | Study | 15. Network Anomaly Detection<br>16. Preprocessing and Splitting the Dataset |
| | Sun 03 Jan 2027 | Review | Sunday review + catch-up |
| D19 | Mon 04 Jan 2027 | Study | 17. Training and Evaluation (Network Anomaly Detection)<br>18. Model Evaluation (Network Anomaly Detection) |
| D20 | Tue 05 Jan 2027 | Study | 19. Malware Classification<br>20. The Malware Dataset |
| D21 | Wed 06 Jan 2027 | Study | 21. Preprocessing the Malware Dataset<br>22. The Model |
| D22 | Thu 07 Jan 2027 | Study | 23. Training and Evaluation (Malware Image Classification) |
| D23 | Fri 08 Jan 2027 | Study | 24. Model Evaluation (Malware Image Classification) |
| D24 | Sat 09 Jan 2027 | Study | 25. Skills Assessment |
| | Sun 10 Jan 2027 | Review | Sunday review + catch-up |

### Introduction to Red Teaming AI

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D25 | Mon 11 Jan 2027 | Study | 1. Introduction to Red Teaming ML-based Systems<br>2. Attacking ML-based Systems (ML OWASP Top 10) |
| D26 | Tue 12 Jan 2027 | Study | 3. Manipulating the Model<br>4. Attacking Text Generation (LLM OWASP Top 10) |
| D27 | Wed 13 Jan 2027 | Study | 5. Google's Secure AI Framework (SAIF)<br>6. Red Teaming Generative AI |
| D28 | Thu 14 Jan 2027 | Study | 7. Attacking Model Components<br>8. Attacking Data Components<br>9. Attacking Application Components<br>10. Attacking System Components |
| D29 | Fri 15 Jan 2027 | Study | 11. Skills Assessment |

### Prompt Injection Attacks

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D30 | Sat 16 Jan 2027 | Study | 1. Introduction to Prompt Engineering |
| | Sun 17 Jan 2027 | Review | Sunday review + catch-up |
| D31 | Mon 18 Jan 2027 | Study | 2. Introduction to Prompt Injection<br>3. Reconnaissance |
| D32 | Tue 19 Jan 2027 | Study | 4. Direct Prompt Injection |
| D33 | Wed 20 Jan 2027 | Study | 5. Indirect Prompt Injection |
| D34 | Thu 21 Jan 2027 | Study | 6. Introduction to Jailbreaking<br>7. Jailbreaks I |
| D35 | Fri 22 Jan 2027 | Study | 8. Jailbreaks II |
| D36 | Sat 23 Jan 2027 | Study | 9. Tools of the Trade |
| | Sun 24 Jan 2027 | Review | Sunday review + catch-up |
| D37 | Mon 25 Jan 2027 | Study | 10. Traditional Prompt Injection Mitigations<br>11. LLM-based Mitigations |
| D38 | Tue 26 Jan 2027 | Study | 12. Skills Assessment |

### LLM Output Attacks

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D39 | Wed 27 Jan 2027 | Study | 1. Introduction to Insecure Output Handling<br>2. Cross-Site Scripting (XSS) |
| D40 | Thu 28 Jan 2027 | Study | 3. SQL Injection |
| D41 | Fri 29 Jan 2027 | Study | 4. Code Injection<br>5. Function Calling |
| D42 | Sat 30 Jan 2027 | Study | 6. Exfiltration Attacks<br>7. LLM Hallucinations |
| | Sun 31 Jan 2027 | Review | Sunday review + catch-up |
| D43 | Mon 01 Feb 2027 | Study | 8. Insecure Output Handling Mitigations |
| D44 | Tue 02 Feb 2027 | Study | 9. Introduction to Abuse Attacks<br>10. LLM Abuse Attacks |
| D45 | Wed 03 Feb 2027 | Study | 11. Mitigating Abuse Attacks<br>12. Safeguard Case Studies |
| D46 | Thu 04 Feb 2027 | Study | 13. Legislative Regulation |
| D47 | Fri 05 Feb 2027 | Study | 14. Skills Assessment |

### AI Data Attacks

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D48 | Sat 06 Feb 2027 | Study | 1. Introduction to AI Data<br>2. AI Data Attacks |
| | Sun 07 Feb 2027 | Review | Sunday review + catch-up |
| D49 | Mon 08 Feb 2027 | Study | 3. Label Flipping<br>4. Baseline Logistic Regression Model |
| D50 | Tue 09 Feb 2027 | Study | 5. The Label Flipping Attack |
| D51 | Wed 10 Feb 2027 | Study | 6. Evaluating the Label Flipping Attack |
| D52 | Thu 11 Feb 2027 | Study | 7. Targeted Label Attacks<br>8. Evaluating the Targeted Label Attack |
| D53 | Fri 12 Feb 2027 | Study | 9. Clean Label Attacks<br>10. Baseline One-vs-Rest Logistic Regression Model |
| D54 | Sat 13 Feb 2027 | Study | 11. Identifying a Target |
| | Sun 14 Feb 2027 | Review | Sunday review + catch-up |
| D55 | Mon 15 Feb 2027 | Study | 12. The Clean Label Attack |
| D56 | Tue 16 Feb 2027 | Study | 13. Evaluating the Clean Label Attack |
| D57 | Wed 17 Feb 2027 | Study | 14. Introduction to Trojan Attacks<br>15. The CNN Model Architecture |
| D58 | Thu 18 Feb 2027 | Study | 16. Preparing and Loading the Data |
| D59 | Fri 19 Feb 2027 | Study | 17. The Attack Components |
| D60 | Sat 20 Feb 2027 | Study | 18. Training the Models |
| | Sun 21 Feb 2027 | Review | Sunday review + catch-up |
| D61 | Mon 22 Feb 2027 | Study | 19. Evaluating the Trojan Attack |
| D62 | Tue 23 Feb 2027 | Study | 20. Pickles and Tensor Steganography |
| D63 | Wed 24 Feb 2027 | Study | 21. Training SimpleNet<br>22. Steganography Tools |
| D64 | Thu 25 Feb 2027 | Study | 23. The Attack |
| D65 | Fri 26 Feb 2027 | Study | 24. Execute the Attack |
| D66 | Sat 27 Feb 2027 | Study | 25. Skills Assessment |
| | Sun 28 Feb 2027 | Review | Sunday review + catch-up |
| D67 | Mon 01 Mar 2027 | Study | 25. Skills Assessment (continued: finish + write-up) |

### Attacking AI - Application and System

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D68 | Tue 02 Mar 2027 | Study | 1. Overview of Application & System Components<br>2. Model Reverse Engineering |
| D69 | Wed 03 Mar 2027 | Study | 3. Denial of ML Service |
| D70 | Thu 04 Mar 2027 | Study | 4. Insecure Integrated Components<br>5. Rogue Actions |
| D71 | Fri 05 Mar 2027 | Study | 6. Excessive Data Handling & Insecure Storage<br>7. Model Deployment Tampering |
| D72 | Sat 06 Mar 2027 | Study | 8. Vulnerable Framework Code |
| | Sun 07 Mar 2027 | Review | Sunday review + catch-up |
| D73 | Mon 08 Mar 2027 | Study | 9. Introduction to MCP |
| D74 | Tue 09 Mar 2027 | Study | 10. Practical Introduction to MCP |
| D75 | Wed 10 Mar 2027 | Study | 11. Vulnerable MCP Servers |
| D76 | Thu 11 Mar 2027 | Study | 12. Malicious MCP Servers<br>13. Mitigating MCP Security Issues |
| D77 | Fri 12 Mar 2027 | Study | 14. Skills Assessment |

### AI Evasion - Foundations

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D78 | Sat 13 Mar 2027 | Study | 1. Introduction<br>2. The GoodWords Attack |
| | Sun 14 Mar 2027 | Review | Sunday review + catch-up |
| D79 | Mon 15 Mar 2027 | Study | 3. Spam Filter Implementation |
| D80 | Tue 16 Mar 2027 | Study | 4. GoodWords Attack Implementation |
| D81 | Wed 17 Mar 2027 | Study | 5. Attack Analysis and Visualization |
| D82 | Thu 18 Mar 2027 | Study | 6. Black-Box GoodWords Attack<br>7. Black-Box Core Components |
| D83 | Fri 19 Mar 2027 | Study | 8. Black-Box Adaptive Discovery Methods<br>9. Black-Box Discovery Algorithm |
| D84 | Sat 20 Mar 2027 | Study | 10. Black-Box Attack Implementation |
| | Sun 21 Mar 2027 | Review | Sunday review + catch-up |
| D85 | Mon 22 Mar 2027 | Study | 11. GoodWords Challenge |
| D86 | Tue 23 Mar 2027 | Study | 12. Skills Assessment |

### AI Evasion - First-Order Attacks

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D87 | Wed 24 Mar 2027 | Study | 1. Introduction to First-Order Evasion Attacks<br>2. Understanding Norms |
| D88 | Thu 25 Mar 2027 | Study | 3. FGSM |
| D89 | Fri 26 Mar 2027 | Study | 4. FGSM Setup<br>5. Normalization |
| D90 | Sat 27 Mar 2027 | Study | 6. Core Implementation |
| | Sun 28 Mar 2027 | Review | Sunday review + catch-up |
| D91 | Mon 29 Mar 2027 | Study | 7. Evaluation Metrics<br>8. Visualization |
| D92 | Tue 30 Mar 2027 | Study | 9. Targeted FGSM |
| D93 | Wed 31 Mar 2027 | Study | 10. I-FGSM<br>11. I-FGSM Implementation |
| D94 | Thu 01 Apr 2027 | Study | 12. I-FGSM Analysis<br>13. FGSM Challenge |
| D95 | Fri 02 Apr 2027 | Study | 14. DeepFool and the Quest for Minimality<br>15. DeepFool Theory and Formulation |
| D96 | Sat 03 Apr 2027 | Study | 16. Building and Training the Target Model |
| | Sun 04 Apr 2027 | Review | Sunday review + catch-up |
| D97 | Mon 05 Apr 2027 | Study | 17. DeepFool Implementation |
| D98 | Tue 06 Apr 2027 | Study | 18. Demonstrating DeepFool<br>19. Batch Attack Generation |
| D99 | Wed 07 Apr 2027 | Study | 20. Perturbation Analysis and Metrics |
| D100 | Thu 08 Apr 2027 | Study | 21. DeepFool Challenge |
| D101 | Fri 09 Apr 2027 | Study | 22. Skills Assessment 1 |
| D102 | Sat 10 Apr 2027 | Study | 23. Skills Assessment 2 |
| | Sun 11 Apr 2027 | Review | Sunday review + catch-up |

### AI Evasion - Sparsity Attacks

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D103 | Mon 12 Apr 2027 | Study | 1. Introduction to Sparsity Evasion Attacks<br>2. ElasticNet |
| D104 | Tue 13 Apr 2027 | Study | 3. Environment Setup<br>4. Proximal Operators and FISTA Framework |
| D105 | Wed 14 Apr 2027 | Study | 5. Distance Metrics<br>6. Adversarial Loss |
| D106 | Thu 15 Apr 2027 | Study | 7. Implementing FISTA Components |
| D107 | Fri 16 Apr 2027 | Study | 8. Loss Gradients and Optimization |
| D108 | Sat 17 Apr 2027 | Study | 9. Complete FISTA Iteration and Binary Search |
| | Sun 18 Apr 2027 | Review | Sunday review + catch-up |
| D109 | Mon 19 Apr 2027 | Study | 10. Attack Execution and Performance<br>11. Attack Visualizations |
| D110 | Tue 20 Apr 2027 | Study | 12. Sparsity Analysis |
| D111 | Wed 21 Apr 2027 | Study | 13. ElasticNet Challenge |
| D112 | Thu 22 Apr 2027 | Study | 14. JSMA Fundamentals<br>15. Jacobian and Gradients |
| D113 | Fri 23 Apr 2027 | Study | 16. Saliency and Search Space |
| D114 | Sat 24 Apr 2027 | Study | 17. Single-Pixel Attack Fundamentals<br>18. Single-Pixel Attack Loop |
| | Sun 25 Apr 2027 | Review | Sunday review + catch-up |
| D115 | Mon 26 Apr 2027 | Study | 19. Single-Pixel Batch Evaluation<br>20. Single-Pixel Configuration |
| D116 | Tue 27 Apr 2027 | Study | 21. Pairwise Saliency |
| D117 | Wed 28 Apr 2027 | Study | 22. Pairwise Attack Loop |
| D118 | Thu 29 Apr 2027 | Study | 23. Pairwise Batch Evaluation<br>24. Pairwise Analysis |
| D119 | Fri 30 Apr 2027 | Study | 25. Visualizations<br>26. Aggregate Analysis |
| D120 | Sat 01 May 2027 | Study | 27. JSMA Challenge |
| | Sun 02 May 2027 | Review | Sunday review + catch-up |
| D121 | Mon 03 May 2027 | Study | 28. Skills Assessment |
| D122 | Tue 04 May 2027 | Study | 28. Skills Assessment (continued: finish + write-up) |

### AI Privacy

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D123 | Wed 05 May 2027 | Study | 1. Privacy Threats and Attack Fundamentals |
| D124 | Thu 06 May 2027 | Study | 2. The Shadow Model Attack<br>3. Setup Overview |
| D125 | Fri 07 May 2027 | Study | 4. Training Shadow Models |
| D126 | Sat 08 May 2027 | Study | 5. Building the Attack Classifier<br>6. Executing and Evaluating the Attack |
| | Sun 09 May 2027 | Review | Sunday review + catch-up |
| D127 | Mon 10 May 2027 | Study | 7. Differential Privacy Fundamentals |
| D128 | Tue 11 May 2027 | Study | 8. Opacus<br>9. DP-SGD Setup Overview |
| D129 | Wed 12 May 2027 | Study | 10. Training Models and Measuring Privacy<br>11. Analyzing the Privacy-Utility Tradeoff |
| D130 | Thu 13 May 2027 | Study | 12. DP-SGD Challenge |
| D131 | Fri 14 May 2027 | Study | 13. Private Aggregation of Teacher Ensembles<br>14. Data Partitioning and Teacher Training |
| D132 | Sat 15 May 2027 | Study | 15. Noisy Aggregation and Privacy Guarantees |
| | Sun 16 May 2027 | Review | Sunday review + catch-up |
| D133 | Mon 17 May 2027 | Study | 16. Training and Deploying the Student Model<br>17. Consensus Analysis and Confident Aggregation |
| D134 | Tue 18 May 2027 | Study | 18. Tuning PATE and Comparing Approaches<br>19. PATE Privacy Evaluation |
| D135 | Wed 19 May 2027 | Study | 20. PATE Challenge |
| D136 | Thu 20 May 2027 | Study | 21. Skills Assessment |

### AI Defense

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D137 | Fri 21 May 2027 | Study | 1. Introduction to AI Defense<br>2. Introduction to LLM Guardrails |
| D138 | Sat 22 May 2027 | Study | 3. Character-based Validation<br>4. Traditional Content-based Validation |
| | Sun 23 May 2027 | Review | Sunday review + catch-up |
| D139 | Mon 24 May 2027 | Study | 5. AI-based Guardrails |
| D140 | Tue 25 May 2027 | Study | 6. Guardrail Libraries<br>7. Guardrail Services |
| D141 | Wed 26 May 2027 | Study | 8. Guardrail Challenge |
| D142 | Thu 27 May 2027 | Study | 9. Introduction to Adversarial Training<br>10. Understanding Adversarial Vulnerability |
| D143 | Fri 28 May 2027 | Study | 11. The Adversarial Training Defense<br>12. Building the Components |
| D144 | Sat 29 May 2027 | Study | 13. Training the Robust Model<br>14. Evaluation and Results |
| | Sun 30 May 2027 | Review | Sunday review + catch-up |
| D145 | Mon 31 May 2027 | Study | 15. Introduction to LLM Adversarial Tuning<br>16. Understanding Jailbreak Attacks |
| D146 | Tue 01 Jun 2027 | Study | 17. Supervised Fine-Tuning for Safety<br>18. Lab Setup and Data Preparation |
| D147 | Wed 02 Jun 2027 | Study | 19. Training the Safety-Tuned Model |
| D148 | Thu 03 Jun 2027 | Study | 20. Evaluation and Validation |
| D149 | Fri 04 Jun 2027 | Study | 21. Skills Assessment |

### Exam preparation

| Day | Date | Type | Sections / task |
|---|---|---|---|
| D150 | Sat 05 Jun 2027 | Study | Write your own exam methodology from exam-prep/methodology.md (fill the blanks in your words) |
| | Sun 06 Jun 2027 | Review | Sunday review + catch-up |
| D151 | Mon 07 Jun 2027 | Study | Build your report template (exam-prep/report-template.md) in your editor of choice |
| D152 | Tue 08 Jun 2027 | Study | Redo Prompt Injection skills assessment from memory; write it up as a practice finding |
| D153 | Wed 09 Jun 2027 | Study | Redo LLM Output Attacks skills assessment; write it up as a practice finding |
| D154 | Thu 10 Jun 2027 | Study | Redo Attacking AI - Application and System skills assessment (MCP focus); write up |
| D155 | Fri 11 Jun 2027 | Study | Re-implement FGSM + I-FGSM from a blank notebook (no copy-paste) |
| D156 | Sat 12 Jun 2027 | Study | Re-implement a label-flipping + trojan attack outline from a blank notebook |
| | Sun 13 Jun 2027 | Review | Sunday review + catch-up |
| D157 | Mon 14 Jun 2027 | Study | Re-implement a shadow-model membership inference from a blank notebook |
| D158 | Tue 15 Jun 2027 | Study | Revise cheatsheet.md end to end; fill every gap you find |
| D159 | Wed 16 Jun 2027 | Study | Mock assessment day 1: pick 2 skills assessments, time-box 1 h, take notes as if in the exam |
| D160 | Thu 17 Jun 2027 | Study | Mock assessment day 2: turn yesterday's notes into a full report section |
| D161 | Fri 18 Jun 2027 | Study | Weak-topic day: re-read notes for your lowest-confidence module |
| D162 | Sat 19 Jun 2027 | Study | Weak-topic day 2: second-lowest module |
| | Sun 20 Jun 2027 | Review | Sunday review + catch-up |
| D163 | Mon 21 Jun 2027 | Study | Final readiness check: exam logistics, VPN, environment, schedule the 7-day window |
