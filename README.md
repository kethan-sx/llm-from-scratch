# llm-from-scratch

Building a small GPT-style language model from scratch in PyTorch, one milestone at a time.
Every folder is a step. Each one has a README (goal, prerequisites, what to build, done-when checklist)
and stub files with `TODO`s. The stubs are empty on purpose: the point is to write the code yourself.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Rules

1. **Backprop by hand before PyTorch autograd.** Milestones 01 and 02 use only plain Python
   (no PyTorch, no NumPy). You only get `loss.backward()` once you have written your own.
2. **RoPE only after the plain GPT trains.** Do not start 07_rope until 06_gpt trains end to end
   and produces a loss curve and sample text you have saved.
3. **Ablations change one variable per run, and every run is logged.** Use the template in
   `08_ablations/results_log.md`. If a run changes two things, it does not count.
4. Go in order. Tick a milestone only when every box in its README's "Done when" list is ticked.

## Milestones

| #  | Folder | What you build | Status |
|----|--------|----------------|--------|
| 01 | [01_backprop](01_backprop/) | Tiny scalar autograd engine in plain Python | ⬜ |
| 02 | [02_mlp](02_mlp/) | Small neural net trained with your own engine | ⬜ |
| 03 | [03_bigram](03_bigram/) | Simplest language model, now in PyTorch | ⬜ |
| 04 | [04_tokenizer](04_tokenizer/) | Byte Pair Encoding (BPE) tokenizer from scratch | ⬜ |
| 05 | [05_attention](05_attention/) | One self-attention head, then multi-head | ⬜ |
| 06 | [06_gpt](06_gpt/) | Full small transformer trained on a text dataset | ⬜ |
| 07 | [07_rope](07_rope/) | Rotary position embeddings swapped into your GPT | ⬜ |
| 08 | [08_ablations](08_ablations/) | Remove one part at a time and measure the damage | ⬜ |

Status key: ⬜ not started · 🟨 in progress · ✅ done

## Math to brush up on along the way

- **Calculus:** chain rule, partial derivatives (needed from 01).
- **Linear algebra:** vectors, dot products, matrix multiplication and shapes (needed from 02, critical by 05).
- **Probability:** probability distributions, softmax, log-likelihood, cross-entropy (needed from 03).
