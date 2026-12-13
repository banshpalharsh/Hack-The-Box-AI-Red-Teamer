# 02 · Applications of AI in InfoSec: revision notes

> Written from general knowledge, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Reported to be lab-heavy: you build three classifiers (spam, network anomaly, malware images). Tip from a public review: follow every lab step, because later flags depend on them, and prefer a local environment over Pwnbox.

## Your lab environment (do this once, keep it)
- Python 3 + a virtual env or conda env, JupyterLab.
- Libraries: `numpy`, `pandas`, `scikit-learn`, `matplotlib`/`seaborn`, `torch`/`torchvision`, `nltk` (text).
- Keep each lab in `labs/` **locally**; the repo's `.gitignore` excludes datasets and model files. Commit only your own small scripts/notebooks with outputs cleared.

## The ML workflow (memorise this order)
1. **Get data** → inspect shape, class balance, missing values.
2. **Preprocess** → clean, deduplicate, handle missing values, encode categoricals (one-hot / label), scale numbers (standard / min-max).
3. **Feature extraction** → for text: tokenise, lowercase, stop-word removal, stemming; bag-of-words or **TF-IDF**. For images: resize, normalise.
4. **Split** → train / (validation) / test. Use stratification for imbalanced labels.
5. **Train** → fit the model.
6. **Evaluate** → metrics below, confusion matrix.
7. **Iterate** → tune hyperparameters, avoid leaking test data into training.

## Metrics
| Metric | Formula | When it matters |
|---|---|---|
| Accuracy | (TP+TN)/all | Misleading with imbalanced data |
| Precision | TP/(TP+FP) | Cost of false alarms (spam wrongly blocked) |
| Recall | TP/(TP+FN) | Cost of misses (malware not caught) |
| F1 | 2PR/(P+R) | Balance of both |
| ROC-AUC | Area under TPR vs FPR curve | Threshold-independent ranking |

## The three use cases
- **Spam detection**: text → TF-IDF → Naive Bayes / logistic regression. Becomes the *target* in module 8.
- **Network anomaly detection**: tabular flow features (e.g. NSL-KDD-style data) → random forest or similar. Watch for class imbalance and categorical protocol fields.
- **Malware classification**: convert binaries to grayscale images → CNN (often a pretrained network fine-tuned). Becomes a target for evasion in modules 9-10. (Guess: the module uses transfer learning; confirm while studying.)

## Red-team takeaways
- Every preprocessing step is an attack surface (what does the tokenizer drop? what does scaling hide?).
- A model is only as good as its data: sets up module 6 (data poisoning).
- Learn to read and edit a training script fast: later modules assume it.

## Self-check
1. Why is accuracy a bad metric for an IDS dataset with 1% attacks?
2. What is TF-IDF and why is it better than raw counts?
3. Name two ways test-set leakage can happen.
4. Why turn malware into images at all?
