# Free outside resources

## Frameworks
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- OWASP Machine Learning Security Top 10: https://owasp.org/www-project-machine-learning-security-top-10/
- MITRE ATLAS (adversarial ML tactics and techniques): https://atlas.mitre.org/
- Google Secure AI Framework (SAIF): https://saif.google/
- NIST AI Risk Management Framework and NIST AI 100-2 (adversarial ML taxonomy): https://www.nist.gov/itl/ai-risk-management-framework

## Papers behind the modules (read the abstract + figures, skip proofs)
- Goodfellow et al. 2014, *Explaining and Harnessing Adversarial Examples* (FGSM)
- Kurakin et al. 2016, *Adversarial Examples in the Physical World* (I-FGSM/BIM)
- Moosavi-Dezfooli et al. 2016, *DeepFool*
- Papernot et al. 2016, *The Limitations of Deep Learning in Adversarial Settings* (JSMA)
- Chen et al. 2018, *EAD: Elastic-Net Attacks to Deep Neural Networks*
- Madry et al. 2018, *Towards Deep Learning Models Resistant to Adversarial Attacks* (PGD, adversarial training)
- Gu et al. 2017, *BadNets* (backdoors) · Shafahi et al. 2018, *Poison Frogs!* (clean-label)
- Lowd & Meek 2005, *Good Word Attacks on Statistical Spam Filters*
- Shokri et al. 2017, *Membership Inference Attacks Against ML Models*
- Abadi et al. 2016, *Deep Learning with Differential Privacy* (DP-SGD) · Papernot et al. 2017, *PATE*
- Greshake et al. 2023, *Not what you've signed up for* (indirect prompt injection)
- Zou et al. 2023, *Universal and Transferable Adversarial Attacks on Aligned LLMs* (GCG suffixes)

## Tools
- garak (LLM scanner): https://github.com/NVIDIA/garak
- PyRIT: https://github.com/Azure/PyRIT
- promptfoo: https://github.com/promptfoo/promptfoo
- Adversarial Robustness Toolbox (ART): https://github.com/Trusted-AI/adversarial-robustness-toolbox
- Opacus (DP-SGD in PyTorch): https://opacus.ai/
- Model Context Protocol docs: https://modelcontextprotocol.io/

## Practice (legal targets)
- Gandalf by Lakera (prompt-injection levels), HTB AI challenges/Prolabs, PortSwigger Web Security Academy "Web LLM attacks" labs.

## Public write-ups of the path (reviews, no solutions)
- https://ch3ngo.github.io/posts/ai_red_teaming_htb/
- https://felixbillieres.github.io/posts/htb-coae-offensive-ai-expert-retex/
