# 09 · AI Evasion: First-Order Attacks: revision notes

> Written from the original papers, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).
> Reported to be math-heavy. Aim for intuition first, then be able to re-implement each attack from a blank notebook (exam-prep task).

## "First-order" means using the gradient
The gradient of the loss with respect to the **input** tells you which direction to change each pixel to make the model more wrong.

## Norms (how big is the perturbation δ?)
- **L∞**: biggest change to any single pixel. FGSM limits this (e.g. ε = 8/255).
- **L2**: Euclidean length of the whole change. DeepFool minimises this.
- **L1 / L0**: total absolute change / number of pixels changed (module 10).

## FGSM (Goodfellow et al., 2014)
`x_adv = clip(x + ε · sign(∇x L(θ, x, y)))`
- One step, fast. `sign` makes every pixel move by exactly ε (L∞ budget).
- **Targeted FGSM**: step *against* the gradient of the loss for the target class: `x − ε · sign(∇x L(x, y_target))`.
- Watch **normalisation**: if the model normalises inputs (mean/std), apply ε in the right space and clip to the valid pixel range.

## I-FGSM / BIM (Kurakin et al., 2016)
Repeat small FGSM steps of size α, clipping back into the ε-ball around x each time. Stronger than one step. (PGD = I-FGSM with a random start.)

## DeepFool (Moosavi-Dezfooli et al., 2016)
- Goal: the **smallest** (L2) perturbation that crosses the decision boundary.
- Idea: linearise the classifier around x; the distance to each other class's boundary is `|f_k − f_orig| / ‖∇f_k − ∇f_orig‖`; step to the closest boundary; repeat until the label flips; add a small overshoot.
- Result: much smaller perturbations than FGSM, good for measuring robustness.

## Metrics
Attack success rate, average L2 / L∞ of δ, confidence drop, number of iterations, visual comparison (original | perturbation ×k | adversarial).

## Self-check
1. Why does FGSM use `sign()`?
2. What changes between untargeted and targeted FGSM?
3. Why does I-FGSM need a clip step each iteration?
4. In one sentence, what does DeepFool minimise and how?
