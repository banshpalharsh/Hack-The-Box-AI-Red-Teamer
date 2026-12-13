# 08 · AI Evasion: Foundations: revision notes

> Written from public research, not from the Academy module. Sections: [SESSIONS.md](SESSIONS.md). Your notes: [NOTES.md](NOTES.md).

## Evasion = inference-time attack
Change the **input** (not the training data) so a trained model gets it wrong, while the input still does its job for a human/the attacker (the spam still reads as spam to a person).

## Key vocabulary
- **White-box**: attacker knows model internals (weights, features, gradients).
- **Black-box**: attacker only sees outputs (label, maybe a score) from queries.
- **Transferability**: an adversarial input made against model A often fools model B too, so a black-box attacker can train a substitute model and attack that.
- **Targeted vs untargeted**: force a specific wrong class vs any wrong class.
- **Query budget**: how many questions a black-box attacker may ask.

## GoodWords attack (spam filter)
- A Naive Bayes / linear spam filter sums evidence from each word. Some words strongly indicate "ham".
- Add enough of those **good words** to a spam message and the total score flips to ham (Lowd & Meek 2005 studied this).
- **White-box**: read the model's per-word log-probabilities, pick the most ham-indicating words, add the fewest needed.
- **Black-box**: discover good words by querying: start from a message near the boundary, add candidate words, keep those that push the score toward ham; adaptively narrow down; respect a query budget.
- Measure: how many words needed, evasion rate, number of queries.

## Defences (preview of module 12)
Retrain with adversarial examples, cap the influence of any single feature, use ensembles, detect suspicious inputs (lots of unrelated benign words), rate-limit queries.

## Self-check
1. Why does adding benign words work against Naive Bayes?
2. How can a black-box attacker find good words without the model?
3. What makes transferability useful to an attacker?
