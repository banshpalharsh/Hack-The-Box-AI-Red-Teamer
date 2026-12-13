# 06 · AI Data Attacks: revision notes

> Written from public research, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Reported as one of the hardest / longest modules (about 3 full days of work). Plan the full 20 sessions; use an LLM to explain code you do not follow.

## Threat model
Attacker can influence **training data** (scraped web data, user feedback, crowd-sourced labels, third-party datasets) or **model artifacts** (downloaded weights). Goals: degrade the model overall (availability), make specific inputs misclassify (integrity, targeted), or plant a hidden trigger (backdoor), or run code on whoever loads the model.

## Label flipping
- Flip the labels of a fraction of training points (e.g. spam ↔ ham).
- **Random flipping** lowers accuracy generally. **Targeted flipping** picks points near the decision boundary or of one class to move the boundary where the attacker wants.
- Measure: accuracy vs % poisoned; per-class confusion matrix; how the logistic-regression boundary moves.

## Clean-label attacks
- Labels stay **correct**, so a human reviewer sees nothing wrong. The attacker perturbs the *features* of training points so the model learns to put a chosen target input in the wrong class (idea from the "Poison Frogs" paper, Shafahi et al. 2018).
- Steps (concept): pick a target, pick base points from the class you want the target to fall into, nudge them toward the target in feature space, keep their correct label.

## Trojan / backdoor attacks
- Train the model so that inputs with a **trigger** (e.g. a small patch in an image) go to the attacker's class, while clean accuracy stays high (BadNets, Gu et al. 2017).
- Metrics: **clean accuracy** (should stay normal) and **attack success rate** on triggered inputs (should be high).
- Defences: data provenance, inspecting for outliers, Neural Cleanse / activation clustering, fine-pruning.

## Model files as an attack vector
- Python **pickle** (used by `torch.save` by default) can execute code during `load`. A malicious model file = RCE on whoever loads it.
- **Tensor steganography**: hide a payload in the low-order bits of the weights; the model still works, and a small loader extracts and runs it.
- Defences: load untrusted models with `torch.load(..., weights_only=True)`, prefer **safetensors**, scan with tools like picklescan / ModelScan, verify hashes and signatures, pull only from trusted sources.

## Self-check
1. Why is a clean-label attack harder to detect than label flipping?
2. What two metrics prove a backdoor works?
3. Why is downloading a `.pt`/`.pkl` model from an unknown source dangerous?
4. One practical defence for each attack in this module.
