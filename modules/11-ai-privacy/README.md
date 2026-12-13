# 11 · AI Privacy: revision notes

> Written from the original papers, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Public review tip: training loops here are slow; run labs locally if you can, not on Pwnbox.

## Privacy threats to ML
- **Membership inference**: was record X in the training set? (Leaks e.g. "this patient was in the cancer study".)
- **Model inversion**: reconstruct representative training inputs from the model.
- **Attribute inference**: infer a hidden attribute of a known record.
- **Training data extraction**: make generative models regurgitate memorised text (emails, keys).
- Root cause: **overfitting**. Models are more confident on data they trained on.

## Shadow-model membership inference (Shokri et al., 2017)
1. Get data similar to the target's training data.
2. Train several **shadow models** that imitate the target; you know which records were in each one's training set.
3. Collect shadow outputs (confidence vectors) for "in" and "out" records, labelled in/out.
4. Train an **attack classifier** on those vectors.
5. Query the real target with a candidate record → attack classifier says in/out.
- Evaluate with precision/recall/AUC; 0.5 AUC = no leakage.

## Differential privacy (DP)
- Definition (intuition): output barely changes whether or not any single person is in the data. Measured by **ε** (smaller = more private) and **δ** (small failure probability).
- **DP-SGD** (Abadi et al., 2016): per-example gradient **clipping** (bound each person's influence) + **Gaussian noise** added to the summed gradient; a privacy accountant tracks total ε.
- **Opacus**: PyTorch library that wraps model/optimizer/dataloader to do DP-SGD and report ε.
- **Privacy-utility trade-off**: more noise / lower ε → lower accuracy. Plot accuracy vs ε, and membership-attack AUC vs ε.

## PATE (Papernot et al., 2017)
1. Split private data into disjoint partitions; train one **teacher** per partition.
2. For a public unlabelled input, teachers vote; add **noise** to vote counts; take the noisy argmax as the label.
3. Train a **student** on public data labelled this way; only the student is deployed.
- Confident-GNMax: only answer when teachers strongly agree, which spends less privacy budget.

## Self-check
1. Why does overfitting enable membership inference?
2. What two operations make SGD differentially private?
3. In PATE, why is only the student released?
4. What does a lower ε cost you?
