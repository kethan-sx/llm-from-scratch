# 06 · A small GPT

## Goal
Put it all together: a decoder-only transformer trained on a real text dataset
(Tiny Shakespeare is a good first choice) that generates new text.

## Prerequisites
- Milestones 03, 04 and 05 done.
- Residual connections and why they help gradients flow.
- Layer normalisation.
- Learned position embeddings (plain GPT uses these; RoPE comes in 07).
- Train/validation split, overfitting, AdamW, learning rate.

## What to build
- `model.py`: `FeedForward`, `Block` (pre-LayerNorm attention + feed-forward, with residuals), `GPT`
  (token + position embeddings, N blocks, final LayerNorm, LM head, `generate()`).
  Reuse your attention from 05.
- `train.py`: data loading, batching, training loop, validation loss, saving a checkpoint,
  sampling text at the end.
- `config.py`: one place for hyperparameters, so ablations later only change one line.

Start with the character-level vocab, then try your BPE tokenizer from 04.

## Done when
- [ ] Training and validation loss both go down; you save a loss curve
- [ ] Generated text is clearly in the style of the dataset
- [ ] You can state the parameter count and where most of the parameters are
- [ ] You saved a baseline run (config, final val loss, sample text) for 08 to compare against
- [ ] Only now: you may start 07_rope
