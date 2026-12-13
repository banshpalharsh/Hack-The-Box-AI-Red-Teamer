# 10 · AI Evasion: Sparsity Attacks: revision notes

> Written from the original papers, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Reported as the most math-heavy module. Budget extra Sundays here.

## Why sparsity?
Change **as few features as possible** (few pixels, few bytes). Sparse changes are realistic for some domains (a few bytes in a file, a sticker on a sign) and hard to see.

## ElasticNet attack, EAD (Chen et al., 2018)
- Optimise: `c · attack_loss(x+δ) + β‖δ‖₁ + ‖δ‖₂²`
  - attack_loss: Carlini-Wagner style margin loss, pushes the target class above the others by a confidence κ.
  - L1 term encourages sparsity; L2 keeps changes small.
- L1 is not differentiable at 0, so use a **proximal operator** (shrinkage-thresholding: small values snap to exactly 0) inside **ISTA/FISTA** (FISTA adds momentum for speed).
- **Binary search over c** to find the smallest weight that still succeeds.
- Report: success rate, L0 (pixels changed), L1, L2, L∞.

## JSMA, Jacobian-based Saliency Map Attack (Papernot et al., 2016)
- Compute the **Jacobian** (gradient of each class output w.r.t. each input feature).
- **Saliency map**: a feature is useful if increasing it raises the target class AND lowers the others.
- Greedily modify the most salient feature (single-pixel version) or the best **pair** of features (pairwise version is the original), set it to max/min, repeat until the target class wins or a max distortion budget is hit.
- Search space shrinks as features are used up.

## Comparing the families
| Attack | Norm focus | Strength | Cost |
|---|---|---|---|
| FGSM | L∞ | Fast | Large visible noise |
| DeepFool | L2 | Minimal | Iterative |
| EAD | L1 (+L2) | Sparse, strong | Optimisation + binary search |
| JSMA | L0 | Very few pixels | Jacobian per step, slow on big images |

## Self-check
1. What does the proximal (shrinkage) step do to small perturbation values?
2. Why binary-search the constant c?
3. What two conditions make a pixel "salient" in JSMA?
4. When would you prefer an L0 attack over L∞?
