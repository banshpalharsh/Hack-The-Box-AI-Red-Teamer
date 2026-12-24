# 01 · Fundamentals of AI: revision notes

> Written from general ML knowledge, not from the Academy module. The section list is in [SESSIONS.md](SESSIONS.md). Your own notes from each session go in [NOTES.md](NOTES.md).
> Reported to be theory-only (no labs). Why it matters for red teaming: every later attack targets one of these model families, so you need to know what "the model" is actually computing.

## Easy notes (quick revision)
Simple examples, memory tricks and a 1-minute test for each section:
1. [AI, ML and DL made simple](easy-notes/01-introduction-to-machine-learning.md)

## Big picture
- **AI ⊃ ML ⊃ Deep Learning ⊃ Generative AI / LLMs.**
- ML = learn a function `f(x) → y` from data instead of hand-writing rules.
- Three learning setups:
  - **Supervised**: labelled pairs (x, y). Classification (discrete y) or regression (continuous y).
  - **Unsupervised**: only x. Find structure (clusters, low-dimensional projections, outliers).
  - **Reinforcement**: an agent acts in an environment and learns from rewards.

## Math you actually need (keep it intuitive)
| Idea | One-line meaning | Where it comes back |
|---|---|---|
| Vector / matrix | An input is a vector of numbers; a layer is a matrix multiply | Every model |
| Dot product | Similarity / weighted sum | Linear models, attention |
| Derivative / gradient | Direction in which the output grows fastest | Training **and** FGSM / DeepFool attacks |
| Chain rule | How gradients flow back through layers (backprop) | Neural nets, white-box attacks |
| Probability, Bayes' rule | `P(A|B) = P(B|A)P(A)/P(B)` | Naive Bayes, spam filters |
| Norms L0 / L1 / L2 / L∞ | Ways to measure "how big" a change is | Evasion attacks (module 9-10) |
| Loss function | Number saying how wrong the model is | Training; attacks *maximise* it |

## Supervised models
- **Linear regression**: fits a straight line/plane; minimises squared error.
- **Logistic regression**: linear score → sigmoid → probability of class 1. Decision boundary is linear. Used again in module 6 (label flipping).
- **Decision trees**: series of if/else splits chosen to maximise purity (Gini / entropy). Easy to read, easy to overfit.
- **Naive Bayes**: assumes features are independent given the class; classic spam filter. Module 8 attacks exactly this kind of model with "good words".
- **SVM**: finds the boundary with the widest margin; kernels make it non-linear.

## Unsupervised models
- **K-means**: pick k centroids, assign points to the nearest one, move centroids, repeat.
- **PCA**: rotate the data onto the directions of greatest variance; keep the top few to reduce dimensions.
- **Anomaly detection**: model "normal", flag what is far from it (e.g. isolation forest, one-class SVM). Core to security use (network IDS).

## Reinforcement learning
- Agent, state, action, reward, policy.
- **Q-learning**: learn the value of (state, action); update towards reward + best future value (off-policy).
- **SARSA**: same idea but updates using the action the agent actually takes next (on-policy).
- Exploration vs exploitation (ε-greedy).

## Deep learning
- **Perceptron**: weighted sum + step function. One neuron.
- **Neural network (MLP)**: stacked layers + non-linear activations (ReLU, sigmoid). Trained by backprop + gradient descent.
- **CNN**: convolution filters slide over images → learns edges, textures, shapes. Target of image evasion attacks.
- **RNN / LSTM**: process sequences step by step with a hidden state. Largely replaced by transformers.

## Generative AI
- **LLMs**: transformer decoders trained to predict the next token. Key terms: token, context window, temperature, system prompt, fine-tuning, RLHF. The model cannot tell "instructions" from "data" in its context: that is the root cause of prompt injection (module 4).
- **Diffusion models**: learn to remove noise step by step; generate images by denoising random noise.

## Self-check
1. Why does gradient information help both training and attacking a model?
2. Which model would you use as a quick spam filter baseline and why?
3. What is the difference between Q-learning and SARSA in one sentence?
4. What property of LLM context makes prompt injection possible?
5. What does an L∞ norm of 0.03 mean for an image perturbation?
