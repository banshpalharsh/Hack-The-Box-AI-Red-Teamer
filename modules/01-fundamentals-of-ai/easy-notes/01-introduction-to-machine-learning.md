# Easy notes 1: AI, ML and DL made simple

> Section 1 of [Fundamentals of AI](../README.md), day D1. Simplified in my own words for quick revision.

**If you remember only one line:** AI is the big family, ML is the child who learns from data, and DL is the grandchild who learns with many-layered neural networks.

## 1. AI > ML > DL (think thali 🍛)
- **AI = the full thali.** Any machine doing work that needs human-like intelligence.
- **ML = the sabzi in the thali.** It learns from data, so nobody writes every rule by hand.
- **DL = the paneer in the sabzi.** It is ML using neural networks with many layers.

So all DL is ML, and all ML is AI, but **not the reverse**. An expert system built on fixed rules is AI, but not ML.

**4 areas of AI: "NCRE"**
- **N**LP: language (Google Translate)
- **C**omputer Vision: images (face unlock)
- **R**obotics: machines that act
- **E**xpert Systems: copy a human expert's decisions

## 2. Three types of ML (three ways to learn 🏏)

| Type | Desi example | Clue | Used for |
|---|---|---|---|
| **Supervised** | Tuition teacher with an answer key | Data **has labels** | Spam, fraud, cat vs dog |
| **Unsupervised** | Sorting wedding guests into groups without knowing anyone | **No labels**, finds patterns | Customer groups, odd-one-out (anomaly) |
| **Reinforcement** | Learning gully cricket: a six gets claps, getting out gets scolding | **Reward or penalty** | Games, robots, self-driving |

**Trick:** Answer key = Supervised. No answer key = Unsupervised. Claps and scolding = Reinforcement.

## 3. What makes DL special: "HES"
- **H**ierarchical: learns step by step. Edges → shapes → full face, like learning अ, then words, then sentences.
- **E**nd-to-end: raw data in, answer out. Nobody picks the features by hand.
- **S**calable: works well with huge data and more computing power.

## 4. Three neural networks
- **CNN = eyes 👀** Images and video. Looks at small patches first.
- **RNN = memory 🧠** Sequences like text and speech. Like following a serial: today's episode needs yesterday's story.
- **Transformer = topper 📖** Sees the whole sentence and focuses on the important words (**self-attention**), even when they are far apart. ChatGPT-type models use this.

**Trick:** **C**NN = **C**amera, **R**NN = **R**emembers, **T**ransformer = **T**ext.

## 5. Don't get confused
- Fraud detection **with** past "fraud / not fraud" labels is supervised. Finding strange activity **without** labels is unsupervised.
- Reinforcement learning is a **type of ML**. DL is a **technique** that can be used with any of the three types.

## ⏱ 1-minute test (don't scroll up!)
1. Is every AI system ML?
2. You have 10,000 emails marked spam or not spam. Which type of ML?
3. Which network suits images?
4. What is the special power of Transformers?
5. A robot gets +1 for each correct step. Which type of ML?

<details>
<summary>Show answers (try first!)</summary>

1. **No.** An expert system with fixed rules is AI but does not learn from data. The thali has more than sabzi.
2. **Supervised.** "Spam / not spam" is the label, so there is an answer key.
3. **CNN.** C for Camera.
4. **Self-attention.** It focuses on the important words, even when they are far apart.
5. **Reinforcement learning.** The +1 is the reward, like claps for a six.

</details>
