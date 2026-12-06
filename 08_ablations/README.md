# 08 · Ablations

## Goal
Find out what each part of the transformer is actually worth by removing or changing
**one thing at a time** and measuring the change in validation loss against your baseline.

## Rules
- One variable per run. Everything else matches the baseline config exactly, including the seed.
- Every run gets a row in `results_log.md`, including runs that crash or look boring.
- Write your guess for what will happen *before* the run.

## Prerequisites
- Milestones 06 (and ideally 07) done, with a saved baseline.
- Basic experimental thinking: control, single variable, noise between seeds.

## Ideas for runs
- No residual connections
- No LayerNorm
- No position embeddings at all
- Learned positions vs RoPE
- 1 head vs many heads (same `n_embd`)
- No feed-forward layer
- Half / double `n_layer`
- No dropout
- Character tokens vs your BPE tokens
- Two seeds of the baseline, to see how much noise there is

## What to build
- `run_ablation.py`: takes the baseline config, applies one override, trains, and prints the
  numbers you need for the log.
- Fill in `results_log.md`.

## Done when
- [ ] At least 6 ablation runs logged, plus 2 baseline seeds
- [ ] Every row has a prediction written before the run
- [ ] A short "what I learned" paragraph at the bottom of the log
